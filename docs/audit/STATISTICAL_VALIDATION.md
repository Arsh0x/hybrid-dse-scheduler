# Statistical validation · Milestone 6c-v3

13 December 2026 · Descriptive results recalculated from the archived CSV

## Outcome completeness by run

Flagged means `is_interesting = 1`. The final column divides flagged records with both solver fields blank by all flagged records in that run.

| Program | Rep | Rows | Flagged | SAT | UNSAT | Blank among flagged | Blank rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| libpng | 1 | 1520 | 574 | 107 | 452 | 15 | 2.61% |
| libpng | 2 | 2433 | 757 | 159 | 544 | 54 | 7.13% |
| libpng | 3 | 1930 | 743 | 195 | 539 | 9 | 1.21% |
| libpng | 4 | 923 | 413 | 87 | 315 | 11 | 2.66% |
| libpng | 5 | 2663 | 728 | 173 | 535 | 20 | 2.75% |
| zlib | 1 | 382 | 109 | 35 | 59 | 15 | 13.76% |
| zlib | 2 | 434 | 99 | 39 | 46 | 14 | 14.14% |
| zlib | 3 | 507 | 116 | 43 | 59 | 14 | 12.07% |
| zlib | 4 | 431 | 104 | 31 | 56 | 17 | 16.35% |
| zlib | 5 | 402 | 97 | 38 | 42 | 17 | 17.53% |

Across runs, 109 of 3,215 flagged libpng records (3.39%) and 77 of 525 flagged zlib records (14.67%) lack outcomes. The pooled difference is 11.28 percentage points. Every zlib run has a higher missing fraction than every libpng run. This describes these ten runs and leaves the cause unresolved.

## Interpretation of reported AUROC

The v3 summary describes libpng to zlib only. Its baseline mean of 0.937 and SD of 0.014 are reported values. The earlier `data/milestone_6c/analysis.csv` covers both directions under an earlier data version. Combining those results with v3 would mix distinct datasets. The v3 analysis script and fold-level outputs were absent from the supplied archive, so the exact labels, splits, averaging convention and reported scores remain unverified.

An instruction-mix mean of 0.587 exceeds the numerical chance reference of 0.5. Statistical significance and practical relevance remain open. Five repetitions measure variation within this program pair. The 11,625 rows include repeated branches and cannot be treated as independent program replications.

## Phase D.2 - Independent Statistical Reproducibility

Date: 2026-12-13

### Verification summary

All eight reported AUROC means and population standard
deviations were independently reproduced to three decimal places.

### Experimental methodology

- Dataset: 11,625 observations
- Programs: libpng and zlib
- Repetitions: 5
- Compiler: GCC
- Optimization: O2
- Classification label: is_interesting
- Evaluation: Matched-repetition cross-program evaluation
- Direction: libpng to zlib
- Total evaluations: 40

### Independently verified results

| Family | Mean AUROC | Population SD | Sample SD |
|---|---:|---:|---:|
| Baseline | 0.93665 | 0.01439 | 0.01609 |
| History frequency | 0.91615 | 0.01064 | 0.01190 |
| Structural | 0.87178 | 0.01629 | 0.01821 |
| Symbolic | 0.60354 | 0.17155 | 0.19179 |
| Instruction mix | 0.58726 | 0.00591 | 0.00661 |
| History outcome | 0.49828 | 0.06933 | 0.07752 |
| CFG | 0.48810 | 0.12268 | 0.13717 |
| Geometry | 0.45883 | 0.14223 | 0.15901 |

### Methodological corrections

1. The evaluation uses matched repetitions.
2. Only one transfer direction was evaluated.
3. The prediction label represents a recorded decision flag.
4. Actual coverage improvement remains unverified.
5. Population standard deviation uses denominator N.
6. Statistical significance remains unestablished.
7. The 186 missing flagged outcomes remain unresolved.

### Conclusion

The reported numerical results are reproducible.
The interpretation of these results as coverage utility
requires additional independent evidence.

This section supersedes the earlier numerical verification status.
