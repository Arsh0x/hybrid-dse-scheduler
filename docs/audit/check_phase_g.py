"""Offline audit of ranking units in the fixed v3 archive. Python 3.10+, standard library."""
import csv
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import mean, quantiles

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_v3_archive as f5

L, Z = f5.PROGRAMS
R = f5.REPS
check = f5.require
MEASURES = ("all_rows", "first_vs_unflagged", "repeats", "equal_id_mass_all",
            "equal_id_mass_repeats", "different_id_pairs", "same_id_pairs",
            "same_id_equal_ids", "mixed_ids_only", "mixed_distinct_equal_ids")
NAMES = ("row_count", "flagged", "first", "first_flagged", "repeat_flagged",
         "eligible_ids", "eligible_rows", "same_id_pairs_n", "all_repeat_pairs_n")


def auc(rows, weights=None):
    """Rows hold score, binary flag, and ID. Return weighted concordance and pair mass."""
    masses = defaultdict(lambda: [0., 0.])
    for score, y, branch in rows:
        masses[score][y] += 1. if weights is None else weights[branch, y]
    lower = pos = wins = 0.
    for score in sorted(masses):
        n, p = masses[score]
        wins += p * (lower + n / 2)
        lower += n
        pos += p
    check(pos * lower > 0, "AUROC requires both flag classes")
    return wins / (pos * lower), pos * lower


def equal_id_mass(rows):
    counts = Counter(b for _, _, b in rows)
    return auc(rows, {(b, y): 1/n for b, n in counts.items() for y in (0, 1)})[0]


def analyze(scored):
    # A first occurrence on this snapshot always carries a positive flag.
    rows = [r[:3] for r in scored]
    repeat = [r[:3] for r in scored if r[3] > 0]
    first_neg = [r[:3] for r in scored if r[3] == 0 or r[1] == 0]
    full = auc(rows)[0]
    initial = auc(first_neg)[0]
    later, total_pairs = auc(repeat)
    positives = sum(y for _, y, _ in rows)
    first = len(rows) - len(repeat)
    first_flagged = sum(y for _, y, _, h in scored if h == 0)
    check(first == first_flagged, "First rows are no longer all positive")
    check(abs(full - (first*initial + (positives-first)*later)/positives) < 1e-12,
          "Mixture identity failed")
    groups = defaultdict(list)
    for r in repeat:
        groups[r[2]].append(r)
    mixed = [g for g in groups.values() if len({r[1] for r in g}) == 2]
    by_id = [auc(g) for g in mixed]
    n = len(mixed)
    check(n > 1, "Need at least two eligible IDs")
    same_n = sum(k for a, k in by_id)
    same_wins = sum(a*k for a, k in by_id)
    same = same_wins / same_n
    different = (later*total_pairs - same_wins)/(total_pairs - same_n)
    macro = mean(a for a, _ in by_id)
    mixrows = [r for g in mixed for r in g]
    # Equal mass for every (ID, flag) cell. Remove all same-ID pairs by subtraction.
    cells = Counter((b, y) for _, y, b in mixrows)
    both = auc(mixrows, {k: 1/v for k, v in cells.items()})[0]
    distinct = (n*n*both - n*macro)/(n*(n-1))
    vals = [full, initial, later, equal_id_mass(rows), equal_id_mass(repeat), different,
            same, macro, auc(mixrows)[0], distinct]
    check(all(0 <= v <= 1 for v in vals), "Bad score")
    counts = [len(rows), positives, first, first_flagged, positives-first,
              n, len(mixrows), int(same_n), int(total_pairs)]
    return dict(zip(MEASURES, vals)), counts


def encode(rows):
    return "\n".join("\t".join(f"{v:.8f}" if isinstance(v, float) else str(v) for v in row)
                     for row in rows) + "\n"


def generate():
    runs = f5.load_runs()
    with (HERE / "F5_V3_PAIRS.tsv").open(encoding="utf-8", newline="") as stream:
        reference = {(r["train"], int(r["train_rep"]), r["test"], int(r["test_rep"])): float(r["auroc"])
                     for r in csv.DictReader(stream, delimiter="\t") if r["family"] == "baseline"}
    check(len(reference) == 50, "F.5 baseline register is incomplete")
    data = {}
    for key, rows in sorted(runs.items()):
        order = sorted(rows, key=lambda r: int(r["timestamp_us"]))
        check(len({int(r["timestamp_us"]) for r in rows}) == len(rows), "Timestamp tie")
        seen = Counter()
        data[key] = []
        for r in order:
            branch = r["branch_id"]
            h = int(r["branch_hit_count"])
            check(h == seen[branch], "Hit count differs from the number of earlier rows")
            seen[branch] += 1
            data[key].append(((int(r["path_length"]), h), int(r["is_interesting"]), branch))
    dist = [["program","run","subset","flag","rows","path_q1","path_median","path_q3",
             "hits_q1","hits_median","hits_q3"]]
    for p, rep, subset, flag in product((L,Z), (0,*R), ("all","repeats"), (0,1)):
        points = [x for (q,i), obs in data.items() if q==p and rep in (0,i)
                  for x,y,b in obs if flag==y and (subset=="all" or x[1]>0)]
        qs = [v for j in (0,1) for v in quantiles([x[j] for x in points],n=4,method="inclusive")]
        dist.append([p,rep or "pooled",subset,flag,len(points),*qs])
    out = [["train","train_run","test","test_run",*MEASURES]]
    units = [["test","test_run",*NAMES]]
    scores = {}
    for (p,i), train in sorted(runs.items()):
        model = f5.fit(f5.group(train, f5.FAMILIES["baseline"].split()))
        for (q,j), obs in sorted(data.items()):
            if (p,i) == (q,j):
                continue
            test = [(f5.sigmoid(model(x)),y,b,x[1]) for x,y,b in obs]
            result, counts = analyze(test)
            if p != q:
                check(abs(result["all_rows"]-reference[p,i,q,j]) < 1e-9, "Phase F mismatch")
                if i == j:
                    units.append([q,j,*counts])
            scores[p,i,q,j] = result
            out.append([p,i,q,j,*result.values()])
    summary = [["measure","L_to_Z","Z_to_L","gap","min_omit_one_each","max_omit_one_each",
                "min_omit_matched","max_omit_matched"]]
    cells = [["measure","L_to_L","L_to_Z","Z_to_L","Z_to_Z","offdiag_gap",
              "test_contrast","training_contrast"]]
    for name in MEASURES:
        a = [scores[L,i,Z,i][name] for i in R]
        b = [scores[Z,i,L,i][name] for i in R]
        omit = {(i,j): mean(a[:i]+a[i+1:])-mean(b[:j]+b[j+1:]) for i,j in product(range(5),repeat=2)}
        paired = [omit[i,i] for i in range(5)]
        summary.append([name,mean(a),mean(b),mean(a)-mean(b),min(omit.values()),max(omit.values()),
                        min(paired),max(paired)])
        ll,lz,zl,zz = [mean(scores[p,i,q,j][name] for i,j in product(R,repeat=2) if i!=j)
                       for p,q in product((L,Z),repeat=2)]
        test = ((lz-ll)+(zz-zl))/2
        training = ((lz-zz)+(ll-zl))/2
        check(abs(lz-zl-test-training) < 1e-12, "Contrast sum failed")
        cells.append([name,ll,lz,zl,zz,lz-zl,test,training])
    check(len(out)==91 and len(units)==11, "Incomplete output")
    return {"G_RUNS.tsv":encode(units), "G_FEATURES.tsv":encode(dist),
            "G_SCORES.tsv":encode(out), "G_SUMMARY.tsv":encode(summary),
            "G_CONTRASTS.tsv":encode(cells)}


if __name__ == "__main__":
    check(sys.argv[1:] in ([],["--print-only"]), "Optional argument is --print-only")
    for name, table in generate().items():
        if sys.argv[1:]:
            print(name, table, sep="\n")
        else:
            expected = (HERE/name).read_text(encoding="utf-8")
            check(table==expected, "Difference in "+name+". Inspect with --print-only.")
            print(name, sha256(table.encode()).hexdigest()[:12], "OK")
            if name=="G_SUMMARY.tsv":
                print(table)
    print("10 archived baseline fits, 90 evaluations, 50 Phase F score checks. Same ten runs throughout.")
