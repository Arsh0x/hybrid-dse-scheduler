# Phase E.1 · What the pilot can establish

13 December 2026 · Targeted review of the supplied novelty matrix and related-work notes, following audit commit 37def11. This is a proposed amendment for author review. The frozen scope and original results remain historical records.

## Working title

Predicting Recorded Branch Decisions in Hybrid Fuzzing: A Two-Program Reproducibility Study

## Evidence and contribution

The archived pilot supports a narrow reproducibility result. A model trained on one libpng repetition and evaluated on the corresponding zlib repetition reproduced the reported decision-label scores. The mean baseline AUROC was 0.937 across five pairs (population SD 0.014). The input includes 11,625 rows, two programs and one GCC O2 configuration. The response is the recorded flag `is_interesting`.

The original formulation requires a previously unseen edge attributable to a decision. The archived CSV lacks that outcome and the DSE CPU-time denominator. Even perfect prediction of the flag would leave the original efficiency question unanswered. The discrepancy between the proposed endpoint and the measured label is the central issue for the manuscript.

## Claim review

| Statement in the project notes | Editorial decision | Reason |
|---|---|---|
| The proposed system improves new edges per DSE CPU second | Retain as an open hypothesis | No measured change in that endpoint or comparison of policies appears in the audited data. |
| The matrix marks value, cost and budget control as demonstrated | Label those cells as proposed in a future revision | The supplied analysis estimates a binary decision flag. |
| Transfer is bidirectional with AUROC 0.909/0.941 | Retire this sentence for v3 | The corrected evaluation is libpng to zlib only. Keep earlier versions separate. |
| The study explains why feature families transfer across compilers and optimization levels | Limit the result to observed variation in one setting | There is no compiler or optimization contrast. Feature association cannot identify a causal mechanism. |
| This is the first systematic study | Leave priority open | A targeted comparison cannot establish an absence across the literature. |
| Duplicate files inflated the published scores | Avoid this inference | Byte-identical copies were found in the overnight archive. The v3 calculation used a separate CSV. |

## Literature comparison

The keys below correspond to `paper/phase-e-references.bib`. The review checked selected central claims against publisher records, conference papers and a preprint. It does not certify every tick or cross in the historical ten-row matrix.

| Source | Relevant evidence | Implication for this manuscript |
|---|---|---|
| Chen et al. 2020, chen2020meuzz | MEUZZ uses later seed performance to infer labels. Appendix D reports feature importance. The authors report improvement in 68% of 56 transfer campaigns. | Distinguish seed outcomes, feature importance and decision labels. The campaign percentage and the reported 27.1% coverage gain over QSYM have different denominators from AUROC. |
| Jiang et al. 2023, jiang2023evaluation | Evaluates hybrid fuzzing across experimental settings, including benchmarks and seed corpora. | Treat setup sensitivity as established prior work. Five runs per program do not establish generality across programs. |
| Yoon and Cha 2024, yoon2024featmaker | Studies automated feature construction for symbolic execution. | Feature engineering is established. This pilot audits fixed groups of recorded variables. |
| Lakkaraju et al. 2017, lakkaraju2017selective | Examines outcomes observed selectively after decisions. | A conceptual precedent. The logs cannot distinguish unattempted cases from missing links or other recording gaps. |
| Berlakovich et al. 2026, berlakovich2026lool | The journal article concerns optimization logs in compiler testing. | Cite it for context. A study of compiler testing cannot establish robustness of the present pilot across builds. |
| Wang et al. 2026, wang2026s2f | The cited arXiv version describes hybrid testing with sampling. | Label the version as a preprint. Remove the unsupported state-of-the-art designation. |

### Bibliographic and scope corrections

- HyperGo appears as 2023 in the matrix. The journal record is July 2024, Computers & Security 142, 103851. See https://doi.org/10.1016/j.cose.2024.103851.
- OptSE already frames resource allocation as a constrained optimization problem. Avoid claiming the broad idea as new. The claim about observed versus predicted costs needs a methods citation. See https://doi.org/10.1109/TSE.2025.3564666.
- SyML concerns learned guidance for symbolic execution. Cite its actual task when discussing transfer. See https://seclab.cs.ucsb.edu/publications/ruaro21syml/.
- LOOL has a registered report and a later journal article. Use the journal citation below for the 2026 entry.

## Proposed research questions and answers

1. Can the archived decision-label summaries be reproduced? All eight means and population SDs agree to three decimals under the supplied analysis. This is an independent recalculation on the same records.
2. How often are solver outcomes absent among flagged observations? The archive lacks paired results and times for 109/3,215 libpng observations (3.39%) and 77/525 zlib observations (14.67%). Each zlib run exceeds every libpng run. These are descriptive comparisons. Missingness causes remain unknown.
3. Can these data quantify agreement between selection and later coverage gain? The required coverage outcome is absent. The magnitude and direction of any discrepancy remain unidentified.

## Suggested manuscript paragraph

We evaluated the reproducibility of a decision-label analysis using five paired runs of two programs compiled with GCC O2. All eight reported mean AUROCs and population standard deviations were reproduced to three decimal places. The baseline achieved a mean AUROC of 0.937 for the recorded selection flag. Among flagged observations, solver records were incomplete in 3.39% of libpng cases and 14.67% of zlib cases. The archive supports conclusions about recorded decisions and outcome availability. It leaves the relationship between those decisions and subsequent coverage gain unresolved.

## Decision for the next review

Check whether an independently archived outcome record exists for these exact v3 runs. A matching record would need a documented event link, coverage reference and CPU-time definition to address the original efficiency question. If these are unavailable, restrict the paper to the reproducibility case study. A wider literature review is still required before claiming novelty or selecting a journal.
