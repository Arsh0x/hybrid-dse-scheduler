# F.5 · Can readers trace a headline comparison to the reported measure?

16 December 2026 · Exploratory document audit · One first-pass reviewer, ChatGPT · Independent ratings pending

Four comparisons could be traced through the original published summaries. Four had at least one unresolved step. **No case provided positive evidence that the underlying comparison used a different endpoint, unit, comparator or denominator.** This result concerns the eight selected comparisons. It does not estimate how often problems occur across the field.

## Design and evidence

We used the [F.3 protocol](F3_PROTOCOL.md) and retained all eight cases from the [case index](https://github.com/fuzz-evaluator#quick-overview) of [Schloegel et al.](https://arxiv.org/abs/2405.10220). We considered the abstract, conclusion and main results in that order. For lists we took the first qualifying metric and named comparator. The [completed worksheet](F3_CASES.tsv) links the papers and separate reproduction projects. Each case links to the original evidence below.

Our unit is one comparison in one paper. An identifiable table in a published paper counts as a fixed summary record under the C04 interpretation of F.3. A reader must be able to trace the comparison to that record, identify the relevant denominator and understand the aggregation. We did not require the original trial logs for this summary-level assessment. If a separate original trial archive is required, **none of the eight has been verified at that stronger level in this audit**. This is a statement about the inspection performed.

| Case | Claim or comparison | What could be checked | First pass |
|---|---|---|---|
| [C01 DARWIN](F4_C01_DARWIN.md) | Fastest for 15 of 21 observed bugs | Figure 7 gives expected times. Ties and unrounded estimates remain unresolved. | partial |
| [C02 EcoFuzz](F4_C02_ECOFUZZ.md) | Path count 214% of AFL | Five-run curves and extremes do not establish the exact AFL means or how subjects were combined. | partial |
| [C03 Firm-AFL](F4_C03_FIRMAFL.md) | Mean throughput ratio 8.2× | Figure 3 identifies the comparison. Exact inputs and averaging remain unclear. The listing separately gives 10×. | partial |
| [C04 FishFuzz](F4_C04_FISHFUZZ.md) | FF_AFL vs AFL++ | Summing 11 printed means in Table 6 gives 40.1 and 18.9. | aligned |
| [C05 FuzzJIT](F4_C05_FUZZJIT.md) | One-month count vs Jsfunfuzz | Table 5 gives 33 and 0. Relative improvement over zero is undefined. | aligned |
| [C06 MemLock](F4_C06_MEMLOCK.md) | 59.2% more unique crashes than AFL | Table 1 sums give 2,009 and 1,262. The percentage rounds to 59.2%. | aligned |
| [C07 PolyFuzz](F4_C07_POLYFUZZ.md) | 36.7% more blocks than Atheris-C-ext | Table 3 totals yield 36.625% before display rounding. The precision behind the headline is unclear. | partial |
| [C08 SoFi](F4_C08_SOFI.md) | About eight fewer bugs with SoFi_V | Table 1 sums differ by 8.7. The comparison is approximate and involves an internal variant. | aligned |

## Counts and sensitivity

| Verdict | Cases | Share of all eight |
|---|---:|---:|
| aligned | 4 | 50% |
| partial | 4 | 50% |
| discrepancy | 0 | 0% |
| unavailable | 0 | 0% |
| no_claim | 0 | 0% |

The F.3 secondary fraction is aligned divided by aligned plus discrepancy, **4 / (4 + 0) = 4/4**. This calculation excludes half the sample. Reporting 100% without that denominator would be misleading. No performance outcomes were pooled.

The first four draft ratings were retained. The choice for C07 depends on whether one requires a traceable route to the stated one-decimal estimate. C08 uses approximate wording, so it was judged on the measure and documented aggregate. If the approximation is considered insufficient, C08 becomes partial and the counts become three aligned and five partial. Removing named variants from eligibility could instead yield three aligned, four partial and one no_claim. If C07 is treated as sufficiently defined despite the precision gap, keeping C08 as coded, five align and three remain partial. These are sensitivity readings of the same evidence.

## Review safeguards and limitations

This was an unblinded convenience sample. A later reproduction can examine a different outcome without contradicting the original publication. C08 departed from the planned order because the later repository was consulted while locating the paper, before the final passage was chosen. No independent reviewer has yet classified the cases. Record independent decisions before reconciliation.

1. Give the reader only a standalone copy of the protocol and [blank worksheet](F5_SECOND_READER.tsv). Keep first-pass notes and this report out of their review packet. The protocol link to the worksheet should point to their blank copy.
2. Ask them to select the claim and document its location before consulting the later reproduction. Ask them to record dates, evidence and reasons for all cases. Save their unmodified return separately.
3. Run `python docs/audit/check_review.py path/to/returned.tsv`. Report exact verdict agreement out of eight. Check claim selection manually even if ratings agree. Record each differing claim or verdict, the two initial judgments, resolution, supporting locator and date. Keep unresolved cases visible.
4. Stop at eight. Missing solver records in the local pilot require independent event records with comparable definitions. The eight papers cannot establish recurrence or causality.

The practical lesson from these cases is to publish the units behind the numerator and denominator, the aggregation rule, how ties are treated and the numeric precision before rounding. The [local archive analysis](F5_DIRECTION.md) asks a different question about what was measured.
