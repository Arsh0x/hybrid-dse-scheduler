"""Reproduce Phase H on the archived table only. Standard library, Python 3.10+."""
import csv
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_phase_g as g
f = g.f5
check = f.require
L, Z = f.PROGRAMS
R = f.REPS
METRICS = ("all_rows", "repeats", "same_id_pairs", "same_id_equal_ids")
METHODS = ("counter_replay", "hit_logit", "path_logit", "earlier_visit", "larger_id", "tree3")


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def reconstruct(rows):
    order = sorted(rows, key=lambda r: int(r["timestamp_us"]))
    check(len(set(int(r["timestamp_us"]) for r in rows)) == len(rows), "Tied timestamps")
    seen = Counter()
    vectors = defaultdict(Counter)
    ids = []
    obs = {}
    mismatches = first_neg = fp = fn = 0
    for r in order:
        b = r["branch_id"]
        x = int(r["candidate_id"]), seen[b]
        y = int(r["is_interesting"])
        mismatches += x != (int(r["path_length"]), int(r["branch_hit_count"]))
        first_neg += x[1] == 0 and not y
        seen[b] += 1
        ids.append(x[0])
        vectors[x][y] += 1
        obs[r["timestamp_us"]] = (x, y, b)
        c = int(r["constraint_count"]) > 0
        fp += c and not y
        fn += not c and y
    check(mismatches == first_neg == 0, "Counter or first-record mismatch")
    mixed = [v for v in vectors.values() if len(v) == 2]
    counts = [len(rows), len(set(ids)), sum(a>b for a,b in zip(ids,ids[1:])),
              mismatches, len(seen), first_neg, len(vectors), len(mixed),
              sum(sum(v.values()) for v in mixed), sum(min(v.values()) for v in mixed), fp, fn]
    # Restore the original CSV order for floating point summation in F.5.
    return [obs[r["timestamp_us"]] for r in rows], counts


def tree(rows, depth=3):
    """Greedy Gini tree, minimum 20 per leaf. Exact rational split comparisons."""
    n = len(rows)
    total = sum(y for x,y,b in rows)
    leaf = Fraction(total, n)
    if depth == 0 or n < 40 or total in (0, n):
        return lambda x: leaf
    best = Fraction(total**2, n)
    split = None
    for j in (0, 1):
        bins = defaultdict(Counter)
        for x,y,b in rows:
            bins[x[j]][y] += 1
        m = u = 0
        for t, counts in sorted(bins.items()):
            m += sum(counts.values())
            u += counts[1]
            if min(m, n-m) < 20:
                continue
            merit = Fraction(u*u, m) + Fraction((total-u)**2, n-m)
            if merit > best:
                best, split = merit, (j,t)
    if split is None:
        return lambda x: leaf
    j,t = split
    left = tree([r for r in rows if r[0][j] <= t], depth-1)
    right = tree([r for r in rows if r[0][j] > t], depth-1)
    return lambda x: left(x) if x[j] <= t else right(x)


def logistic(rows, columns):
    # Fit the original F.5 estimator using only the two reconstructed values.
    data = [{"c":x[0], "h":x[1], "is_interesting":y} for x,y,b in rows]
    fit = f.fit(f.group(data, columns))
    return lambda x: f.sigmoid(fit(tuple(x["ch".index(j)] for j in columns)))


def generate():
    runs = f.load_runs()
    counts = [("program","run","rows","distinct_candidate_ids","id_decreases",
               "mismatched_vectors","first_visits","unflagged_first","distinct_vectors",
               "mixed_vectors","mixed_rows","min_errors","constraint_fp","constraint_fn")]
    data = {}
    for key, rows in sorted(runs.items()):
        data[key], values = reconstruct(rows)
        counts.append([*key, *values])
    ref = {(r["train"],int(r["train_run"]),r["test"],int(r["test_run"])):r
           for r in read("G_SCORES.tsv") if r["train"] != r["test"]}
    prev = {(r["family"],r["train"],int(r["train_rep"]),r["test"],int(r["test_rep"])):float(r["auroc"])
            for r in read("F5_V3_PAIRS.tsv")}
    check(len(ref) == 50 and len(prev) == 400, "Incomplete reference tables")
    scores = {}
    raw = [["method","source_or_reference","source_run","test","test_run",*METRICS]]
    for (p,i), train in sorted(data.items()):
        q = Z if p == L else L
        models = (logistic(train, "ch"), logistic(train, "h"), logistic(train, "c"),
                  lambda x:-x[1], lambda x:x[0], tree(train))
        for j in R:
            k = p,i,q,j
            for method, model in zip(METHODS, models):
                if method in ("earlier_visit", "larger_id") and j != i:
                    continue  # Untrained controls need only one score per test run.
                result,_ = g.analyze([(model(x),y,b,x[1]) for x,y,b in data[q,j]])
                if method == "counter_replay":
                    check(all(abs(result[a]-float(ref[k][a])) <= 5.01e-9 for a in g.MEASURES),
                          "Mismatch against Phase G")
                family = dict(counter_replay="baseline",hit_logit="history_freq",
                              path_logit="structural").get(method)
                if family:
                    check(abs(result["all_rows"]-prev[(family,)+k]) < 1e-9, "Phase F mismatch")
                scores[(method,)+k] = result
                source = ("none", "-") if method in ("earlier_visit", "larger_id") else (p,i)
                raw.append([method,*source,q,j,*(result[m] for m in METRICS)])
        print("Checked",p,i,flush=True)
    summary = [["method","measure","test_zlib","test_libpng","gap","omit_low","omit_high",
                "delta_vs_earlier_zlib","delta_vs_earlier_libpng"]]
    for method, metric in product(METHODS, METRICS):
        def get(m,p,q):
            return [scores[m,p,i,q,i][metric] for i in R]
        a, b = get(method,L,Z), get(method,Z,L)
        gaps = [mean(a[:i]+a[i+1:])-mean(b[:j]+b[j+1:]) for i,j in product(range(5),repeat=2)]
        summary.append([method,metric,mean(a),mean(b),mean(a)-mean(b),min(gaps),max(gaps),
                        mean(a)-mean(get("earlier_visit",L,Z)),mean(b)-mean(get("earlier_visit",Z,L))])
    check(len(raw) == 221, "Incomplete results")
    return {"H_COUNTS.tsv":g.encode(counts), "H_SCORES.tsv":g.encode(raw),
            "H_SUMMARY.tsv":g.encode(summary)}


if __name__ == "__main__":
    check(sys.argv[1:] in ([], ["--print-only"]), "Optional argument is --print-only")
    for name, table in generate().items():
        if sys.argv[1:]:
            print(name,table,sep="\n")
        else:
            check(table == (HERE/name).read_text(encoding="utf-8"), "Mismatch in "+name)
            print(name, "OK")
    print("11,625 reconstructed vectors. 150 F.5 and 500 G score checks on shared runs.")
