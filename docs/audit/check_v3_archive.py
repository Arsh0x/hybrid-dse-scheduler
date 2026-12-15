"""Replay the fixed archived flag analysis offline. Only Python's standard library is required."""
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
from itertools import permutations
from math import exp, sqrt, isfinite
from pathlib import Path
from statistics import mean, pstdev
from sys import argv

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "baseline/runs/6c-v3/processed_mainonly.csv"
HASH = "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967"
FAMILIES = {
    "baseline": "path_length branch_hit_count",
    "history_freq": "branch_hit_count",
    "structural": "path_length",
    "symbolic": "constraint_count symbolized_bytes",
    "opt_insn_mix": "rtn_simd_count rtn_mem_ops",
    "history_outcome": "prev_sat prev_unsat prev_timeout",
    "opt_cfg": "insn_pos_in_rtn rtn_insn_count rtn_branch_count rtn_indirect_count",
    "opt_geometry": "rtn_offset rtn_size rtn_cmov",
}
REPS = range(1, 6)
PROGRAMS = ("libpng", "zlib")
HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def load_runs():
    require(sha256(CSV.read_bytes()).hexdigest() == HASH, "Different CSV. Expected SHA-256 " + HASH)
    runs = defaultdict(list)
    with CSV.open(newline="", encoding="utf-8-sig") as stream:
        for row in DictReader(stream):
            key = row["program"], int(row["repetition"])
            require(row["is_interesting"] in {"0", "1"}, "Invalid recorded flag")
            require(bool(row["solver_result"].strip()) == bool(row["solver_time_us"].strip()),
                    "Unexpected partially blank solver fields")
            runs[key].append(row)
    require(set(runs) == {(p, i) for p in PROGRAMS for i in REPS}, "Unexpected set of runs")
    for program, expected in zip(PROGRAMS, ((9469, 3215, 109), (2156, 525, 77))):
        counts = Counter()
        for rep in REPS:
            rows = runs[program, rep]
            flagged = [r for r in rows if r["is_interesting"] == "1"]
            require(0 < len(flagged) < len(rows), "Single-class run")
            counts.update(rows=len(rows), flagged=len(flagged),
                          missing=sum(not r["solver_result"].strip() for r in flagged))
        result = counts["rows"], counts["flagged"], counts["missing"]
        require(result == expected, "Pilot totals differ")
        print(program, "rows, flagged, both blank among flagged", result, flush=True)
    return runs


def group(rows, fields):
    # Repeated predictor vectors are collapsed only to evaluate the same full-batch sum.
    counts = defaultdict(lambda: [0, 0])
    for row in rows:
        x = tuple(float(row[k]) for k in fields)
        require(all(map(isfinite, x)), "Nonfinite predictor")
        counts[x][0] += 1
        counts[x][1] += int(row["is_interesting"])
    return [(x, n, y) for x, (n, y) in counts.items()]


def sigmoid(z):
    return 0.0 if z < -500 else 1.0 if z > 500 else 1 / (1 + exp(-z))


def fit(train):
    n = sum(k for _, k, _ in train)
    ix = range(len(train[0][0]))
    mu = [sum(x[j]*k for x, k, _ in train)/n for j in ix]
    sd = [sqrt(sum((x[j]-mu[j])**2*k for x, k, _ in train)/n) for j in ix]
    require(any(s*s > 1e-9 for s in sd), "No predictor variation")
    sd = [s if s > 1e-9 else 1.0 for s in sd]

    def scale(x):
        return tuple((x[j]-mu[j])/sd[j] for j in ix)

    z = [(scale(x), k, y) for x, k, y in train]
    w = [0.0 for _ in ix]
    b = 0.0
    for _ in range(2000):
        gw = [0.0 for _ in ix]
        gb = 0.0
        for x, k, y in z:
            v = b
            for j in ix:
                v += w[j]*x[j]
            residual = k*sigmoid(v) - y
            gb += residual
            for j in ix:
                gw[j] += x[j]*residual
        for j in ix:
            w[j] -= 0.05*gw[j]/n
        b -= 0.05*gb/n
    return lambda x: b + sum(a*t for a, t in zip(w, scale(x)))


def auc(score, test):
    # Twice the number of correctly ordered positive-negative pairs, with ties worth one.
    bins = defaultdict(lambda: [0, 0])
    for x, k, y in test:
        bucket = bins[score(x)]
        bucket[0] += k-y
        bucket[1] += y
    lower = positives = twice = 0
    for _, (neg, pos) in sorted(bins.items()):
        twice += pos*(2*lower + neg)
        lower += neg
        positives += pos
    return twice/(2*positives*lower)


def replay(runs):
    output = ["family\ttrain\ttest\ttrain_rep\ttest_rep\tauroc"]
    logits = ["train\ttest\trep\tprobability_auc\tlinear_score_auc"]
    summary = ["family\ttrain\ttest\tmatched_mean\tmatched_population_sd\tall_pairs_mean\tmin_assignment_mean\tmax_assignment_mean"]
    for name, fields in FAMILIES.items():
        data = {key: group(rows, fields.split()) for key, rows in runs.items()}
        for source, target in permutations(PROGRAMS):
            scores = {}
            for i in REPS:
                linear = fit(data[source, i])
                def score(x):
                    return sigmoid(linear(x))
                for j in REPS:
                    value = auc(score, data[target, j])
                    scores[i, j] = value
                    if name == "baseline" and i == j:
                        raw = auc(linear, data[target, j])
                        logits.append(f"{source}\t{target}\t{i}\t{value:.10f}\t{raw:.10f}")
                    output.append(f"{name}\t{source}\t{target}\t{i}\t{j}\t{value:.10f}")
            matched = [scores[i, i] for i in REPS]
            means = [mean(scores[i, j] for i, j in zip(REPS, order)) for order in permutations(REPS)]
            stats = mean(matched), pstdev(matched), mean(scores.values()), min(means), max(means)
            summary.append("\t".join([name, source, target] + [f"{s:.8f}" for s in stats]))
            print(summary[-1], flush=True)
    return {"F5_V3_PRECISION.tsv": logits, "F5_V3_PAIRS.tsv": output, "F5_V3_SUMMARY.tsv": summary}


if __name__ == "__main__":
    require(argv[1:] in ([], ["--print-only"]), "Optional argument is --print-only")
    tables = replay(load_runs())
    for file, lines in tables.items():
        if argv[1:]:
            print(file, *lines, sep="\n")
        else:
            expected = (HERE / file).read_text(encoding="utf-8").splitlines()
            require(expected == lines, f"Mismatch in {file}. Inspect with --print-only.")
    print("Completed 80 fits and 400 archived flag scores. These fits share runs.")
