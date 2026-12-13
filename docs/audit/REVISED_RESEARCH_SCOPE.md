# Proposed scope amendment · 13 December 2026

Companion to the frozen `docs/PAPER_SCOPE.md` · Draft for author review

## Reason for the amendment

The original research question concerns new edges per DSE CPU second. The archived pilot records a decision flag and incomplete solver outcomes. This narrower analysis preserves the original definition of utility and documents what the pilot can establish.

## Pilot question

How consistently do the archived runs record solver outcomes for observations flagged as interesting, and how does completeness vary across runs and programs?

## Results paragraph

We audited 11,625 retained observations from five repetitions each of libpng and zlib under GCC O2. Of the 3,740 observations flagged as interesting, 3,554 had both a solver result and a recorded time. Missing outcomes were more frequent among flagged zlib observations (77/525, 14.67%) than among flagged libpng observations (109/3,215, 3.39%). The difference persisted across the observed repetitions. The records do not identify its cause or establish a change in coverage efficiency.

## Evidence needed for broader claims

| Claim | Evidence still needed |
|---|---|
| Coverage utility and efficiency | Attributable coverage changes, a defined reference state and measured DSE CPU time |
| Reported pilot scores are reproducible | Original analysis version, response definition, per-fold outputs and aggregation details |
| Transfer in both directions | Results for each direction from the same corrected data version |
| Compiler or optimization robustness | Evidence spanning the claimed settings |
| Three-program validation | A third program with documented comparable repetitions |

## Editorial decision

Use the pilot paragraph in a data-quality or limitations section. Keep the original coverage question open. If adopted, append this amendment to the frozen scope with its date and rationale. Preserve the original dated results as a historical record.
