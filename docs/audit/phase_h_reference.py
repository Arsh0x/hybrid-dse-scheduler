"""Separate Phase H check. Direct pair comparisons, using only standard Python."""
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "baseline/runs/6c-v3/processed_mainonly.csv"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def pairs(data):
    p = [s for s,y in data if y]
    n = [s for s,y in data if not y]
    twice = sum(2*(a>b) + (a==b) for a in p for b in n)
    return twice, 2*len(p)*len(n)


def main():
    require(sha256(SOURCE.read_bytes()).hexdigest() ==
            "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967", "Changed input")
    groups = defaultdict(list)
    vectors = defaultdict(Counter)
    with SOURCE.open(encoding="utf-8-sig",newline="") as src:
        for row in csv.DictReader(src):
            cid = row["candidate_id"]
            require(cid == row["path_length"], "Unequal CSV text")
            key = row["program"],row["repetition"],row["branch_id"]
            n = int(row["branch_hit_count"])
            y = int(row["is_interesting"])
            groups[key].append((int(row["timestamp_us"]),n,int(cid),y))
            vectors[key[:2],cid,n][y] += 1
    mixed = [v for v in vectors.values() if v[0] and v[1]]
    require((len(mixed),sum(sum(v.values()) for v in mixed),sum(min(v[0],v[1]) for v in mixed))
            == (362,851,371), "Conflicts differ")
    runs = defaultdict(list)
    for (p,i,b), rows in groups.items():
        for j,(t,n,cid,y) in enumerate(sorted(rows)):
            require(n == j, "Within-branch rank differs")
            runs[p,i].append((-j,cid,y,b))
    with (HERE/"H_SCORES.tsv").open(encoding="utf-8",newline="") as src:
        tests = [r for r in csv.DictReader(src, delimiter="\t") if r["method"] in
                 ("earlier_visit","larger_id","hit_logit")]
    results = {}
    for key, rows in runs.items():
        for column, control in enumerate(("earlier_visit","larger_id")):
            all_pairs = pairs([(r[column],r[2]) for r in rows])
            repeat = [(r[column],r[2]) for r in rows if r[0]<0]
            by_branch = defaultdict(list)
            for r in rows:
                if r[0]<0:
                    by_branch[r[3]].append((r[column],r[2]))
            same = [pairs(v) for v in by_branch.values()]
            sums = tuple(map(sum,zip(*same)))
            scores = [u/v for u,v in (all_pairs,pairs(repeat),sums)]
            scores.append(mean(u/v for u,v in same if v))
            results[key,control] = scores
    for r in tests:
        control = "earlier_visit" if r["method"] == "hit_logit" else r["method"]
        expected = results[(r["test"],r["test_run"]),control]
        for name, value in zip(("all_rows","repeats","same_id_pairs","same_id_equal_ids"),expected):
            require(abs(float(r[name])-value)<5.01e-9, "Mismatch " + str(r))
    require(len(tests)==70 and len(results)==20, "Incomplete comparison")
    print("Confirmed both identities, conflicts, 80 fixed-control scores and 200 hit-only scores.")


if __name__ == "__main__":
    main()
