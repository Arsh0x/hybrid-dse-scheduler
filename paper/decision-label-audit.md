# How well does a recorded decision transfer between two programs?

### A reproducibility audit of a hybrid fuzzing archive

Research draft for supervisor review · 16 December 2026

## Abstract

The project asked whether scheduling dynamic symbolic execution (DSE) increased new coverage per CPU second. Its archived classifier instead used the recorded decision to flag an observation as interesting. We audited 11,625 retained rows from five repetitions each of libpng and zlib. For eight feature families, all original mean AUROCs and population standard deviations were recovered to three decimal places. The baseline mean was 0.937 when trained on libpng and tested on zlib. An exploratory reversal yielded 0.793. The gap remained at least 0.141 across all one-to-one pairings of the available runs. Among 3,740 flagged observations, 186 lacked both solver fields. The archive contained neither linked coverage gains nor total DSE CPU time. The original score is numerically reproducible, but it supports a narrower, direction-dependent statement about recorded decisions. We provide a calculation record for the two directions and a separate exploratory audit of reporting in eight published comparisons.

## 1. Motivation

A scheduling decision is observable when a system selects an item. Whether the selected item subsequently contributes new coverage is a different observation, requiring a defined reference state and attribution. Inferring value from later seed performance has precedent in [Chen et al. (2020)](https://www.usenix.org/conference/raid2020/presentation/chen). That example illustrates why label construction must be documented. It does not establish what a particular column in our archive means.

The [project formulation](../docs/FORMULATION.md) defines utility through newly observed edges. The [research questions](../docs/RESEARCH_QUESTIONS.md) further require CPU time to measure efficiency. Yet the [historical analysis](../baseline/runs/6c-v3/per_rep.py) uses the binary field `is_interesting`. We ask three questions.

1. Can the archived decision-label scores be recovered?
2. Does the reported performance range hold when the two programs exchange roles, and does matching by repetition number matter?
3. How often are solver outcomes present among flagged records, and what can they tell us about coverage utility?

## 2. Data and methods

We used only [the main-module v3 table](../baseline/runs/6c-v3/processed_mainonly.csv). It contains 9,469 libpng and 2,156 zlib records under GCC O2. Each of the ten runs includes both flag classes. Earlier data versions and duplicate overnight archives were excluded. Each retained row is an observation. Repeated branch IDs preclude interpreting rows as independent program replications.

The original analysis trains one model on one libpng repetition and evaluates it on the zlib repetition with the same number. We retained the eight feature sets and the estimation procedure. Each model uses training means and population scales, starts from zero and runs 2,000 full-batch logistic updates at step size 0.05. The baseline uses path length and branch hit count. An AUROC of 0.5 corresponds to chance ranking. Each positive-negative score tie receives half credit. Run-level AUROCs receive equal weight, and the descriptive standard deviation uses divisor five.

For the exploratory extension we exchanged training and test programs. To test sensitivity to arbitrary repetition numbering, each fitted model was evaluated on each destination run. Each one-to-one assignment uses five different source runs and five different destination runs. We computed the minimum and maximum mean over the 120 assignments in each direction. These are finite-data sensitivity bounds. Every assignment reuses the same runs.

We defined incomplete solver records as rows with both result and elapsed-time fields blank among observations carrying a positive flag. All rows were retained for decision-label scoring. Within each run we examined consecutive flagged blanks in timestamp order among all retained rows, then required consecutive candidate IDs as a sensitivity check. This last condition was chosen after the unusual block was observed.

## 3. Results

### 3.1 Reproducibility and direction

All eight forward means and eight population standard deviations matched the [historical summary](../baseline/runs/6c-v3/RESULTS.md) at three decimals. The historical description of two-way performance exceeded what the one-way analysis had tested. The three highlighted families all had weaker reverse means and larger reverse standard deviations.

| Feature family | libpng → zlib mean (SD) | zlib → libpng mean (SD) |
|---|---:|---:|
| Baseline | 0.937 (0.014) | 0.793 (0.067) |
| History frequency | 0.916 (0.011) | 0.787 (0.037) |
| Structural | 0.872 (0.016) | 0.776 (0.070) |
| Symbolic | 0.604 (0.172) | 0.750 (0.119) |
| Instruction mix | 0.587 (0.006) | 0.539 (0.035) |
| History outcomes | 0.498 (0.069) | 0.468 (0.049) |
| Control flow | 0.488 (0.123) | 0.536 (0.023) |
| Geometry | 0.459 (0.142) | 0.436 (0.035) |

Source [F.5 direction summary](../docs/audit/F5_V3_SUMMARY.tsv). Means in the table are rounded after aggregation.

Across the matched pairs, the unrounded baseline difference was 0.1433 to four decimals. Forward assignment means ranged from 0.93582 to 0.93769, while reverse means ranged from 0.79249 to 0.79419. Even the most conservative comparison of endpoints leaves a gap of approximately 0.142. Ranking the linear score before the probability transformation gave a reverse mean of 0.79449, a small change attributable to numerical ties. See [all pair scores](../docs/audit/F5_V3_PAIRS.tsv) and the [precision check](../docs/audit/F5_V3_PRECISION.tsv).

### 3.2 Availability of solver records

| Program | Flagged | Both solver fields recorded | Both blank | Blank among flagged |
|---|---:|---:|---:|---:|
| libpng | 3,215 | 3,106 | 109 | 3.39% |
| zlib | 525 | 448 | 77 | 14.67% |
| Combined | 3,740 | 3,554 | 186 | 4.97% |

The zlib minus libpng gap was 11.28 percentage points when pooling rows and 11.50 points when weighting each run equally within program. All five zlib run rates exceeded all five libpng rates. The [omission analysis](../docs/audit/PHASE_E3_DECISION.md) found equal-run differences of 10.29 to 13.13 percentage points after omitting one run from each program.

The longest contiguous block of flagged blanks among all retained rows occurred in libpng repetition 2. It spanned 21 observations over 26.287 seconds. Requiring unit increments in the candidate ID reduced the longest block to 15 rows over 3.879 seconds. Each of the other nine runs had a maximum of one under either retained-row rule. This observation describes ordering in a filtered table. It cannot establish a logging outage, process restart or failed solver call. See the [order audit](../docs/audit/RECORD_ORDER.md).

### 3.3 Scope of the evidence

For a given recorded decision score, several incompatible coverage histories are possible. For example, assigning zero new edges after every action or assigning one new edge to one action would leave the observed AUROC unchanged. These are hypothetical completions. The archive supplies no way to select between them. Even identifying the 186 missing solver outcomes would leave both attributable coverage and total CPU time undetermined.

## 4. Exploratory comparison with published evidence

We reviewed one comparison per paper in the eight-case convenience set documented by [Schloegel et al. (2024)](https://arxiv.org/abs/2405.10220) and the [case index](https://github.com/fuzz-evaluator#quick-overview). This exercise asked whether a reader could trace a stated comparison to a defined measure and aggregation in the original evidence. We used a published result table as a fixed summary record. We did not run the research systems.

A single first pass classified four comparisons as aligned at the published-summary level and four as partial. None met the protocol's positive-evidence criterion for a discrepancy. The main obstacles were precision, treatment of ties and the aggregation of program-level values. C07 and C08 illustrate how different interpretations of precision or comparator eligibility can affect classification. The [case matrix](../docs/audit/F5_COMPARISON.md) records the alternate counts, sources and one departure from the planned review order. Independent classification remains pending. The published comparisons do not test whether the pilot's missing records recur elsewhere.

## 5. Limitations and implications

Two programs, one compiler setting and five runs per program support a within-archive comparison. Direction changes the training sample and the test population together. The data cannot isolate their separate contributions. Run pairing cannot remove shared provenance. Predictor timing, event linkage and the source of incomplete records are unresolved. No inference here concerns population prevalence, causal policy effects or the presence of a software defect. The external review is exploratory and unblinded.

A useful reporting practice is to put four items beside each headline number. Identify the actual response, the unit being averaged, the reference denominator and the evidence from which the number was computed. In this archive that practice distinguishes successful numerical reproduction from the still-open efficiency question.

## 6. Conclusion

The original direction is reproducible for a recorded decision flag. Performance is lower in the reverse direction for the three highlighted families, across every pairing tested for the baseline. New edges per DSE CPU second remain unmeasured. The contribution is a traceable case study of the difference between the stated outcome and the outcome available for analysis.

## Reproduction and disclosure

The [evidence index](../docs/audit/F6_DECISION.md) maps each result to its input and calculation. ChatGPT assisted with analysis, literature extraction and drafting. A human author should verify the source selections, document independent review and follow the intended venue's disclosure requirements. The historical summary is preserved.
