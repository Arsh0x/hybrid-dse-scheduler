# F.3 · Protocol for an external audit of measurement claims

Version 1 · 13 December 2026 · Proposed protocol following c727283

## Research question

For each of eight published case studies, can a reader trace one headline quantitative claim from the original paper to the measure documented in an available original artifact? This is a study of reporting and evidence traceability. It cannot establish recurrence of a missing-data pattern in the pilot.

## Selection and limitations

Use all eight cases listed in the [authors’ overview](https://github.com/fuzz-evaluator#quick-overview) for [Schloegel et al., SoK: Prudent Evaluation Practices for Fuzzing](https://arxiv.org/abs/2405.10220). The eight form a fixed, previously investigated convenience set. Existing findings were known when this protocol was drafted. This is an exploratory extension, with no claim of blind selection, formal preregistration or representativeness. Use the [worksheet](F3_CASES.tsv) in alphabetical order. No replacement of inaccessible or inconvenient cases.

The URLs in column three are the review team's reproduction repositories. They identify the cases and provide cross-checks. They do not establish what the original authors archived. Keep the original paper, original artifact and later reproduction distinct. Review published material and archived documentation only. No software execution is required.

## Select one claim per paper

1. Use the final published version where accessible, otherwise identify the exact public author version. Record the URL and page. Choose the first quantitative comparison of the proposed method against a named comparator in the abstract. Exclude study-size counts, citations and unrelated background figures.
2. If there is none, use the first qualifying comparison in the conclusion, then the first in the main results text in reading order. For a list take the first metric and first named comparator. Record the location before reading the reproduction team's verdict.
3. Paraphrase the claim. Extract the endpoint, unit of observation, comparator, time or resource basis where applicable, and aggregation. Record aggregation in the reason field. Use NA for inapplicable items and unclear for missing details. If no qualifying comparison exists, record no_claim. If no paper is available, record unavailable.

## Evidence and classification

Trace the selected comparison to a table or figure, then to a versioned original artifact or archived result. Record both locators. A shared metric name is insufficient if the units or denominators differ. Use one verdict per study.

| Verdict | Definition |
|---|---|
| aligned | The original evidence documents the stated measure, comparison, aggregation and applicable denominator. This describes traceability only. |
| discrepancy | Positive evidence shows a different endpoint, unit, comparator or denominator for that claim. Cite both locations and explain why an alternate interpretation fails. |
| partial | Some relevant evidence is present but a required link or definition cannot be verified. |
| unavailable | Paper or original evidence inaccessible after checking the paper links, publisher supplements and author archive. Record the search date and what was checked. |
| no_claim | Available paper contains no eligible comparison under the selection rule. |

Missing evidence alone cannot support discrepancy. Code a disclosed proxy as aligned if the claim is explicitly about that proxy and the remaining definitions match. Discuss broader interpretation separately. For example, a paper reporting accuracy against recorded labels can be aligned even when the real-world outcome is unknown.

## Analysis and stopping rule

Keep status pending until reviewed. Use reviewed for a completed assessment and record a reviewer and date. Have a second reader independently classify all eight where feasible. Retain their original ratings in a separate copy, count exact agreement before reconciliation and record disagreements. If only one reader is available, disclose that limitation.

Report counts for every verdict out of eight, including inaccessible cases. As a secondary summary show aligned divided by aligned plus discrepancy, stating the denominator and omitting the percentage if zero. List all cases individually. Avoid pooled performance scores and field-wide prevalence claims. Stop after the eight named cases. Report the results even if every claim aligns. Document amendments with dates and reasons before applying any changed rule.

## Separate pilot evidence

The v3 CSV remains discovery data. The older 6c-10min, 6h-overnight and milestone records share project lineage. Their headers and file names alone cannot identify the cause of the v3 blanks. Before any recurrence study, require a distinct data source with documented ordering, event eligibility, the same missing-field meaning and a comparable observation unit. If none is available, report recurrence as unassessed. The resource-comparison claims above cannot serve as substitute event logs.

## First action

Start with C01 (DARWIN). Fill only the paper URL, claim locator, paraphrase, endpoint, unit, denominator and comparison before assessing the original evidence. A completed worksheet should distinguish what is documented from what a reader would need to infer.
