"""Check retained-row adjacency and ID gaps in the fixed v3 pilot."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import csv

path = Path("baseline/runs/6c-v3/processed_mainonly.csv")
if sha256(path.read_bytes()).hexdigest() != "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967":
    raise SystemExit("Input differs from the v3 snapshot.")

def blank(row):
    return (row["is_interesting"] == "1" and not row["solver_result"].strip()
            and not row["solver_time_us"].strip())

def streaks(rows, strict):
    block = []
    for row in rows:
        if block and (not blank(row) or (strict and row["candidate_id"] != block[-1]["candidate_id"] + 1)):
            yield block
            block = []
        if blank(row):
            block.append(row)
    if block:
        yield block

groups = defaultdict(list)
with path.open(newline="", encoding="utf-8-sig") as handle:
    for row in csv.DictReader(handle):
        for column in ("candidate_id", "timestamp_us"):
            row[column] = int(row[column])
        groups[row["run_id"]].append(row)

destinations = Counter()
gaps = []
lengths = Counter()
print("run decreases longest_retained longest_unit_step")
for name, rows in sorted(groups.items()):
    rows.sort(key=lambda row: row["timestamp_us"])
    decreases = 0
    for left, right in zip(rows, rows[1:]):
        if right["candidate_id"] < left["candidate_id"]:
            decreases += 1
            destinations[right["program"], right["candidate_id"]] += 1
            gaps.append(right["timestamp_us"] - left["timestamp_us"])
    retained = max(streaks(rows, False), key=len, default=[])
    strict = list(streaks(rows, True))
    lengths.update(map(len, strict))
    longest = max(strict, key=len, default=[])
    print(name, decreases, len(retained), len(longest))
    if name == "libpng-gcc-O2-rep2":
        print("Retained block IDs", [r["candidate_id"] for r in retained])
        print("Unit-step block, distinct branch IDs", len({r["branch_id"] for r in longest}))
        print("Unit-step span in seconds", (longest[-1]["timestamp_us"]-longest[0]["timestamp_us"])/1e6)
        end = rows.index(retained[-1])
        gap = rows[end+1]["timestamp_us"] - retained[-1]["timestamp_us"]
print("Decrease destinations", dict(destinations))
print("Following gap in seconds", gap/1e6, "strictly larger gaps at decreases", sum(g > gap for g in gaps))
print("Unit-step length frequencies", dict(sorted(lengths.items())))
