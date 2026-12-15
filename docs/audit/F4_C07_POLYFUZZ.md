# C07 · PolyFuzz

16 December 2026 · First pass by ChatGPT · **Partial**

## Claim and scope

The [USENIX Security 2023 paper by Li et al.](https://www.usenix.org/system/files/usenixsecurity23-li-wen.pdf#page=12) uses generic baseline descriptions in the abstract and conclusion. Section 5.2, Coverage, printed p. 1389, first compares whole-system basic blocks against Atheris-C-ext. The claimed increase is 36.7%. The following 52.3% uses a Python-only endpoint and another comparator.

Section 5.1 describes five 24-hour repetitions and averaging. Table 3 on the following page of the PDF relative to the setup reports ten Python–C benchmarks. Use the two whole-system block columns. The versioned evidence is the final Table 3. The [artifact appendix](https://www.usenix.org/sites/default/files/sec23_full_artifact_proceedings.pdf#page=87) and [later reproduction](https://github.com/fuzz-evaluator/PolyFuzz-eval) are separate from those printed totals.

## Recalculation

| Method | Counts in the order of Table 3 | Sum |
|---|---|---:|
| PolyFuzz | 198, 2139, 1363, 377, 453, 1359, 239, 374, 245, 572 | 7,319 |
| Atheris-C-ext | 149, 1891, 915, 238, 160, 886, 205, 197, 223, 493 | 5,357 |

The two sums match Table 3. Their relative difference is 100 × (7,319 − 5,357) / 5,357 = 36.62498%, or **36.6%** to one decimal. The reported value exceeds the unrounded calculation by about 0.075 percentage points.

The paper presents integer rows for an averaged measure. If each true numerator mean were 0.2 higher than printed, every displayed row could remain unchanged under nearest-integer rounding. The hypothetical numerator would be 7,321 and the gain would be 36.66231%, rounding to 36.7%. This example establishes compatibility with rounding alone. It does not identify the actual calculation.

## Decision

The units, comparator and time basis agree. The precision and aggregation used for the headline percentage remain unresolved. Retain partial pending unrounded inputs and the calculation rule. There is no positive evidence of a changed endpoint or denominator. An alternative assessment treating the metric definition alone as sufficient would classify this as aligned. See the sensitivity analysis in [F.5](F5_COMPARISON.md).
