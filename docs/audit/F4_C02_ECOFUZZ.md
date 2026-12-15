# F.4 · C02 · EcoFuzz

15 December 2026 · First-pass document review by ChatGPT · Human review pending

**Verdict: partial.** The article identifies the metric, comparator and experimental budget. The exact cross-program calculation remains unresolved. No contradictory result was established.

## Claim selected before checking the reproduction

Following the [F.3 protocol](F3_PROTOCOL.md), the first quantitative result with a named comparator in the [USENIX Security 2020 abstract](https://www.usenix.org/conference/usenixsecurity20/presentation/yue) concerns path coverage. Yue et al. report 214% of AFL’s coverage, equivalent to 2.14 times the baseline or a 114% increase. The percentage reduction in generated tests is a separate endpoint. The study-size and CPU-day counts are context.

## Evidence chain

References below use printed proceedings pages. The [official PDF](https://files.usenix.org/s3fs-public/cdn/sec20-yue.pdf) starts with a cover sheet.

| Location | What a reader can verify |
|---|---|
| Abstract, p. 2307 | The stated ratio and the named AFL comparator. |
| Sections 5.1–5.2, pp. 2314–2315 | Fourteen subjects, five 24-hour runs per method and subject. Seven methods including EcoFuzz give 14 × 5 × 7 = 490 single-core days. That total describes the full evaluation. |
| Figure 6 and overall summary, p. 2315 | The plot shows path counts averaged over five runs against executions. The summary repeats 214%. |
| Table 2, p. 2315 | The comparison includes FidgetyAFL. That column cannot supply the plain AFL denominator for this claim. |
| Appendix Table 7, p. 2323 | Minimum and maximum path counts are given for both AFL and EcoFuzz. Two extrema do not determine a five-run mean. |

## Why aggregation matters

For a hypothetical two-subject example, suppose baseline counts are 10 and 100 and comparison counts are 20 and 100. Equal weighting of subject ratios gives (2 + 1)/2 = 1.50. Pooling counts gives 120/110 = 1.09. These invented values illustrate the distinction only. Neither formula is attributed to the authors. To verify 2.14 exactly, obtain the corresponding unrounded program-level inputs and the rule used to combine them, or an equivalent calculation record.

The [authors’ repository](https://github.com/MoonLight-SteinsGate/EcoFuzz) provides software. The inspected project page and publisher materials did not establish a versioned data table and calculation for this number. The [later reproduction](https://github.com/fuzz-evaluator/EcoFuzz-eval) uses three selected targets and a different baseline configuration. Its results do not independently resolve the 14-subject headline ratio.

## Review decision

The published figure and tables provide partial evidence. Missing calculation details alone do not justify a discrepancy verdict. A second reader should independently check the original aggregation rule and record any additional source version or locator. This case concerns reporting traceability. It supplies no independent test of the missing-record cluster in our pilot.
