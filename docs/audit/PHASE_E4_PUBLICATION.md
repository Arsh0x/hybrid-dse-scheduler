# Phase E.4 · Publication decision

13 December 2026 · Proposed author decision · Scope and costs checked against publisher pages

## Recommendation

Write the two-program case study now. Hold a full journal submission until the analysis can be checked from the exact archived input and the paper demonstrates a lesson beyond this repository. The strongest candidate for an expanded empirical paper is Empirical Software Engineering. A brief report for supervisor review is an appropriate immediate deliverable.

## Venue comparison

Quartiles are 2025 SJR Software category values reported by a secondary index. Verify the edition and category required by the university before relying on them. Journal Citation Reports and CiteScore use different classifications. The fit judgments below are editorial judgments.

| Journal | Fit and decision | 2025 Software | Publication route |
|---|---|---|---|
| [Empirical Software Engineering](https://link.springer.com/journal/10664/aims-and-scope) | Explicitly covers original and replicated work. Prioritize this venue for an expanded study with reusable evidence and a clear implication for practitioners. | [Q1](https://scienceaijournal.com/journals/empirical-software-engineering-1382-3256) | [Subscription APC $0, optional open access USD 3,390](https://link.springer.com/journal/10664/how-to-publish-with-us) |
| [Automated Software Engineering](https://link.springer.com/journal/10515/aims-and-scope) | Covers testing, validation and software metrics. Consider if the contribution becomes a reusable, independently evaluated method for checking research artifacts. | [Q2](https://scienceaijournal.com/journals/automated-software-engineering-0928-8910) | [Subscription APC $0, optional open access USD 3,390](https://link.springer.com/journal/10515/how-to-publish-with-us) |
| [Software Quality Journal](https://link.springer.com/journal/11219/aims-and-scope) | Explicitly accepts case studies about quality measurement. Consider for a practitioner-facing case study. Its Q2 categories are Media Technology and Safety, Risk, Reliability and Quality. | [Q3](https://scienceaijournal.com/journals/software-quality-journal-0963-9314) | [Subscription APC $0, optional open access USD 3,390](https://link.springer.com/journal/11219/how-to-publish-with-us) |

APC means article processing charge. Choose subscription if the author has no publication budget and no immediate open-access obligation. Readers may need institutional access. Open-access pricing is determined at acceptance and taxes may apply. No dedicated negative-results track was verified for these journals. An absent endpoint is a limitation of the evidence. A negative result would require actually measuring the outcome.

## Draft for author review

**Title** — Decision Labels and Coverage Claims in Hybrid Fuzzing: A Two-Program Reproducibility Audit

### Abstract

A reproducible classification score can leave the original research question unanswered when the recorded label differs from the intended outcome. We examined this problem in an archive of 11,625 observations from five runs each of libpng and zlib under one compiler configuration. We compared the documented definition of utility with the response used in the analysis and recalculated the reported scores for eight feature groups. Each evaluation paired a libpng training run with the corresponding zlib test run. All eight means and population standard deviations agreed with the archived summary to three decimal places. The baseline achieved a mean area under the receiver operating characteristic curve of 0.937 for the recorded decision flag. Among flagged observations, solver results and times were missing in 109 of 3,215 libpng records and 77 of 525 zlib records. The archive lacked attributable coverage changes and total processor time for dynamic symbolic execution. Consequently, the classification results establish how well the model distinguished recorded decisions, while the effect on coverage efficiency remains unresolved. The case illustrates why a reproducibility audit should trace each reported metric back to its intended outcome.

**Keywords** — software testing, hybrid fuzzing, reproducibility, measurement validity, missing data

## Evidence needed before submission

1. Package the exact v3 CSV checksum, environment information, original analysis version, portable reproduction instructions, per-run outputs and the independently calculated comparison. Have a second reader verify the numbers from a fresh copy. The archived script references a container-specific absolute path. The completeness check alone cannot reproduce the classification scores.
2. Trace the definition, recorded field, observation time and denominator for each outcome. Confirm what the flag records from contemporaneous documentation. Report the unresolved provenance of the 186 blank flagged records. Avoid treating blank outcomes as failed attempts.
3. Decide the scope. For the audit paper, apply a written rubric to an independent set of published artifacts and report cases where the stated outcome and recorded label agree as well as cases where they differ. For the original efficiency claim, determine whether existing matched coverage records, total CPU measurements and a comparable policy contrast are available. Without those records, leave that question open.
4. Report the audited repository version and distinguish the author's reanalysis from external replication. Verify all cited claims against full sources. Keep the literature screen described as bounded. The two programs do not establish a field-wide prevalence estimate.

## Submission details

[Empirical Software Engineering author guidelines](https://link.springer.com/journal/10664/submission-guidelines) specify a 150–250 word abstract and four to six keywords. Prepare a title page, author and affiliation details, data availability statement, funding and competing-interest declarations, and relevant methodological disclosures. Check the final journal instructions at submission.

**Draft disclosure for author verification.** ChatGPT assisted with literature screening, statistical reanalysis, preparation of audit scripts and drafting of manuscript text. Describe the checks the authors actually performed, the materials reviewed and any other material assistance in the Methods section before submission. Record tool versions where known. Only claim independent human verification after it occurs.
