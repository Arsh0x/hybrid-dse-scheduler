# Where do solver records go missing?

Exploratory extension · 13 December 2026 · Archived 6c-v3 pilot

## Two different patterns

Of 3,740 rows flagged as interesting, 186 lack both solver fields. The rate is higher in zlib (77/525, 14.67%) than in libpng (109/3,215, 3.39%). Yet the longest sequence of missing records occurs in libpng. Overall completeness and the ordering of missing records describe different aspects of data quality.

In libpng repetition 2, 21 consecutive flagged observations across 19 distinct recorded branch IDs lack both fields. The first and last timestamps are 26.287 seconds apart. Those 21 records also form a consecutive block in the complete retained table for that run. The other nine runs have a maximum streak of three or fewer flagged rows. The timestamps describe the interval between records. They cannot establish the duration or existence of a logging outage.

| Program | Rep | Missing / flagged | Adjacent missing pairs | Expected pairs | Longest streak |
|---|---:|---:|---:|---:|---:|
| libpng | 1 | 15 / 574 | 2 | 0.37 | 3 |
| libpng | 2 | 54 / 757 | 35 | 3.78 | 21 |
| libpng | 3 | 9 / 743 | 1 | 0.10 | 2 |
| libpng | 4 | 11 / 413 | 1 | 0.27 | 2 |
| libpng | 5 | 20 / 728 | 1 | 0.52 | 2 |
| zlib | 1 | 15 / 109 | 3 | 1.93 | 3 |
| zlib | 2 | 14 / 99 | 0 | 1.84 | 1 |
| zlib | 3 | 14 / 116 | 2 | 1.57 | 2 |
| zlib | 4 | 17 / 104 | 1 | 2.62 | 2 |
| zlib | 5 | 17 / 97 | 1 | 2.80 | 2 |

## Sensitivity to run size and repeated observations

- One run contributes 35 of 40 adjacent missing pairs in libpng. Omitting it leaves 55/2,458 (2.24%) missing, compared with 14.67% in zlib. Retain all runs in the main result. The exclusion is a post hoc influence check.
- Giving each distinct branch ID equal weight within a run, then each run equal weight within a program, gives 4.28% for libpng and 18.78% for zlib. The direction persists. This quantity describes a typical recorded ID in a typical run and differs from a pooled row proportion.
- The analysis describes record availability only. No coverage change or cause of missingness can be inferred. Rows may correspond to events for which a solver record was never expected.

## Reference calculation

Order retained rows by timestamp within program and repetition. Restrict the order to flagged observations. Count a pair whenever two adjacent flagged rows both lack result and timing. A block of length three contributes two pairs. Equal-length longest blocks use their first occurrence.

For n flagged rows and m blanks, a reference model places the m blanks uniformly over the n positions. The expected pair count is m(m−1)/n. If blanks form k blocks, there are m−k pairs and C(m−1,k−1) × C(n−m+1,k) possible placements. Divide by C(n,m) and sum over pair counts at least as large as observed. In libpng repetition 2 the one-sided reference tail for 35 or more adjacent pairs is about 2.90 × 10⁻³³. This calculation concerns the pair count, not the longest block.

The script also reports a ten-run Bonferroni adjustment. The statistic was selected during exploration. This adjustment covers only the ten runs, not the exploratory search. Serial dependence, event eligibility, filtering and matching rules can invalidate exchangeability. Treat the calculation as a descriptive diagnostic against a simple model. It cannot distinguish mechanisms or confirm a generalizable program effect.

## Follow-up with a stopping rule

1. Establish record eligibility from existing run documentation. Classify blank entries as expected, unexplained or unverifiable only where contemporaneous records support that distinction. Preserve the original observations.
2. Before examining a separate archive, record the input version, eligibility definition, timestamp ordering, primary adjacent-pair statistic and planned exclusions. Report every eligible run regardless of direction. The existing ten runs are discovery data.
3. If no independent archive with comparable definitions exists, report the exploratory finding and stop at that scope. If the clustering fails to recur, report the non-recurrence. If it recurs, describe its extent and keep causal explanations separate from observations.

From the repository root, run `python docs/audit/check_missing_sequences.py` with Python 3.10 or later. The script reads the checksum-verified CSV and prints the diagnostics. It requires no additional packages or earlier review patches.
