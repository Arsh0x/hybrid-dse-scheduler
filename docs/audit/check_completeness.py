"""Recalculate descriptive completeness checks for the archived 6c-v3 table."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import mean
import csv

source = Path("baseline/runs/6c-v3/processed_mainonly.csv")
expected = "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967"
if sha256(source.read_bytes()).hexdigest() != expected:
    raise SystemExit("The input differs from the audited v3 snapshot.")

counts = {"libpng": Counter(), "zlib": Counter()}
missing = {"libpng": Counter(), "zlib": Counter()}
with source.open(encoding="utf-8-sig", newline="") as handle:
    for row in csv.DictReader(handle):
        if row["is_interesting"] != "1":
            continue
        program, rep = row["program"], int(row["repetition"])
        counts[program][rep] += 1
        if not row["solver_result"].strip() and not row["solver_time_us"].strip():
            missing[program][rep] += 1

rates = {}
pooled = {}
for program, totals in counts.items():
    rates[program] = [100 * missing[program][i] / totals[i] for i in range(1, 6)]
    pooled[program] = 100 * missing[program].total() / totals.total()
    print(program, missing[program].total(), "of", totals.total(),
          "pooled %", round(pooled[program], 4),
          "mean run %", round(mean(rates[program]), 4))

z, p = rates["zlib"], rates["libpng"]
print("Pooled gap (percentage points)", round(pooled["zlib"] - pooled["libpng"], 4))
print("Equal-run gap", round(mean(z) - mean(p), 4))
print("Smallest cross-run gap", round(min(z) - max(p), 4))
gaps = []
for i in range(5):
    for j in range(5):
        gaps.append(mean(z[:i] + z[i+1:]) - mean(p[:j] + p[j+1:]))
print("Omit one run from each program, 25 combinations",
      round(min(gaps), 4), "to", round(max(gaps), 4))
