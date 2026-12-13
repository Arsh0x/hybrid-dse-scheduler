"""Descriptive audit of the fixed v3 snapshot. Run from the repository root."""
import csv
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from math import comb
from pathlib import Path
from statistics import mean

source = Path("baseline/runs/6c-v3/processed_mainonly.csv")
digest = "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967"
if sha256(source.read_bytes()).hexdigest() != digest:
    raise SystemExit("Unexpected input checksum")

def blank(row):
    return not row["solver_result"].strip() and not row["solver_time_us"].strip()

def adjacency_tail(n, m, pairs):
    # k blocks of blanks give m-k adjacent blank pairs. Count compositions
    # of m into k positive sizes and choose k gaps among the nonblank rows.
    if m == 0:
        return 1.0
    ways = sum(comb(m-1, k-1) * comb(n-m+1, k) for k in range(1, m-pairs+1))
    return ways / comb(n, m)

groups = defaultdict(list)
with source.open(newline="", encoding="utf-8-sig") as handle:
    for row in csv.DictReader(handle):
        groups[row["program"], int(row["repetition"])].append(row)

totals = defaultdict(list)
remaining = []
print("program rep flagged blank pairs expected longest IDs seconds all_rows tail adjusted equal_ID_pct")
for (program, rep), records in sorted(groups.items()):
    records.sort(key=lambda row: int(row["timestamp_us"]))
    flagged = [row for row in records if row["is_interesting"] == "1"]
    blocks = [list(rows) for missing, rows in groupby(flagged, blank) if missing]
    longest = max(blocks, key=len)
    n = len(flagged)
    m = sum(map(len, blocks))
    pairs = m - len(blocks)
    expected = m*(m-1)/n
    tail = adjacency_tail(n,m,pairs)
    by_id = defaultdict(list)
    for row in flagged:
        by_id[row["branch_id"]].append(blank(row))
    equal_id = mean(mean(values) for values in by_id.values())
    start = int(longest[0]["timestamp_us"])
    end = int(longest[-1]["timestamp_us"])
    count = sum(start <= int(row["timestamp_us"]) <= end for row in records)
    ids = len({row["branch_id"] for row in longest})
    print(program, rep, n, m, pairs, f"{expected:.3f}", len(longest), ids,
          f"{(end-start)/1e6:.3f}", count, f"{tail:.4g}",
          f"{min(1,tail*len(groups)):.4g}", f"{100*equal_id:.3f}")
    summary = (n, m, pairs, expected, equal_id)
    totals[program].append(summary)
    if program == "libpng" and rep != 2:
        remaining.append(summary)

for program, values in totals.items():
    print(program, "equal-run equal-ID percent", 100*mean(v[4] for v in values))
    print("Adjacent pairs observed and expected", sum(v[2] for v in values),sum(v[3] for v in values))
print("libpng excluding run 2, missing / flagged",sum(v[1] for v in remaining),sum(v[0] for v in remaining))
print("Remaining libpng pairs observed and expected",sum(v[2] for v in remaining),sum(v[3] for v in remaining))
