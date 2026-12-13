# Phase E.3 · Research gap and publication decision

13 December 2026 · Companion to the E.1 review and E.2 screening · Working decision for author review

## Decision

Develop a short reproducibility case study or student research report now. Defer a full journal submission claiming improved coverage efficiency. The central contribution is a traceable example in which an independently reproducible statistic answers a different question from the one specified in the protocol. The record-completeness analysis below provides a second, separately testable result.

**Proposed title** — What the Decision Flag Measures: A Reproducibility Audit of Two Hybrid Fuzzing Programs

## From research question to evidence

| Question | Evidence in the archived pilot | Decision |
|---|---|---|
| Can the reported classification scores be reproduced? | All eight mean AUROCs and population SDs agree to three decimals across five matched libpng-to-zlib run pairs. | Supported for the recorded flag in this dataset. |
| Is the difference in record availability driven by one unusually large run? | Equal weighting and all 25 one-run-per-program exclusions preserve the observed direction. | Supported as a descriptive sensitivity result. |
| Does the decision flag predict actual coverage gain? | No linked new-edge outcome appears in the v3 CSV. | Unidentified. The flag could be informative or uninformative about coverage. |
| Did a scheduling policy increase new edges per DSE CPU second? | Attributable new edges, total DSE CPU time and a comparable policy contrast are missing from the audited evidence. | Leave the original hypothesis open. |

## Prior work and the remaining question

- [Chen et al., MEUZZ](https://www.usenix.org/conference/raid2020/presentation/chen) derive training labels from later seed performance. In this pilot the classifier predicts a flag recorded at decision time. The unit and timing differ.
- [Guerdan et al., Ground(less) Truth](https://arxiv.org/abs/2302.06503) discuss how a proxy can diverge from a target in human-algorithm decisions. This is methodological context. Our archive cannot quantify the divergence because the target was never observed in the supplied table.
- [Böhme et al., On the Reliability of Coverage-Based Fuzzer Benchmarking](https://doi.org/10.1145/3510003.3510230) distinguish correlation from agreement. [Madadi et al., In Bugs We Trust?](https://mboehme.github.io/paper/FSE26-concordance.pdf) examine how stable the reference benchmark is across repetitions. Both concern benchmark outcomes. The present audit asks an earlier question about whether the intended outcome exists in the records.
- [Schloegel et al., Prudent Evaluation Practices for Fuzzing](https://arxiv.org/abs/2405.10220) already examine reproducibility across published studies. The defensible contribution here is specific to one auditable archive. The bounded E.2 search and these additional targeted checks cannot establish priority.

**Open question for the field.** How often do published evaluations provide enough information to link a reported model score to the downstream outcome named in their research question? This study documents one instance. Estimating prevalence would require a defined sample of independent studies and a consistent review rubric.

## New sensitivity analysis

The denominator is the number of rows with `is_interesting = 1`. A row counts as incomplete when both solver fields are blank. The earlier audit found the fields missing together in every case. The difference is zlib minus libpng. The analysis is exploratory and uses the same ten archived runs throughout.

| Weighting | libpng | zlib | Gap in percentage points |
|---|---:|---:|---:|
| Each flagged row equally | 109/3,215 (3.39%) | 77/525 (14.67%) | 11.28 |
| Each run equally within its program | 3.27% | 14.77% | 11.50 |

Even the lowest zlib run rate exceeded the highest libpng run rate by 4.94 percentage points. Dropping one run from each program independently leaves four per program. Across the 25 possible omissions, the equal-run gap ranged from 10.29 to 13.13 percentage points. These subsets overlap. The range is a sensitivity check, not a confidence interval. This pattern identifies neither a cause nor a bias in the AUROC. It concerns solver fields, while the classifier response is present on every retained row.

From the repository root, run `python docs/audit/check_completeness.py` using Python 3.10 or newer. The script verifies the CSV checksum before calculation and uses only the standard library.

## Suggested manuscript paragraph

Across five paired runs per program, we reproduced the reported baseline mean AUROC of 0.937 for the archived decision flag. Among flagged observations, both solver fields were absent in 3.39% of libpng rows and 14.67% of zlib rows. Giving each run equal weight yielded a difference of 11.50 percentage points. The difference remained positive across all 25 ways of omitting one run per program. The archive did not record linked coverage changes, so the relationship between the decision flag and the stated coverage objective remains unknown.

## What would change the decision?

First establish whether an existing independent record for these exact v3 runs contains attributable coverage outcomes with a defined reference state. Document the link and its completeness before interpreting agreement. A claim of improved efficiency additionally requires comparable policy observations and total DSE CPU time. If those records are unavailable, close the case study at the level of decision labels and reporting quality. A separate multi-study audit could test how widespread this documentation gap is.

Evidence trail: [statistical audit](STATISTICAL_VALIDATION.md), [label review](LABEL_VALIDITY.md), [provenance](DATA_PROVENANCE.md), [E.2 review](PHASE_E2_REVIEW.md).
