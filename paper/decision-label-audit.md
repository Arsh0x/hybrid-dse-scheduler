# How the unit of comparison changes a cross-program decision score

### A reproducibility audit of a hybrid fuzzing archive

Research draft for supervisor review · Phase I · 18 December 2026

## Abstract

A reproducible model score can answer a different question from the one specified in a study. We audited 11,625 records from five runs each of libpng and zlib. The project sought new coverage per CPU second of dynamic symbolic execution (DSE), while the recorded outcome was a decision flag. We recovered the original means and population standard deviations for eight feature families at three decimals. The baseline mean AUROC was 0.937 from libpng to zlib and 0.793 in reverse. The recorded path length equalled the candidate ID on all 11,625 rows. Archived logging code advances separate branch and candidate counters, providing a mechanism for this equality. Ranking by fewer previous visits alone gave mean AUROCs of 0.916 on zlib and 0.787 on libpng. All 1,295 first retained observations of a branch ID within a run were flagged. Among repeat records the directional difference was 0.129 across all pairs, 0.023 within the same ID and −0.011 when each eligible ID contributed equally to the within-ID estimate. The two within-ID contrasts changed sign across run omissions. These exploratory results show that the interpretation depends on which records are compared. The archive lacks attributable coverage changes and total DSE CPU time.

## 1. Motivation

A scheduling decision is observable when a system selects an item. Whether the selected item subsequently contributes new coverage is a different observation, requiring a defined reference state and attribution. Inferring value from later seed performance has precedent in [Chen et al. (2020)](https://www.usenix.org/conference/raid2020/presentation/chen). That example illustrates why label construction must be documented. It does not establish what a particular column in our archive means.

The [project formulation](../docs/FORMULATION.md) defines utility through newly observed edges. The [research questions](../docs/RESEARCH_QUESTIONS.md) further require CPU time to measure efficiency. Yet the [historical analysis](../baseline/runs/6c-v3/per_rep.py) uses the binary field `is_interesting`. We ask four questions. The last extends the original audit after the directional difference was observed.

1. Can the archived decision-label scores be recovered?
2. Does the reported performance range hold when the two programs exchange roles, and does matching by repetition number matter?
3. How often are solver outcomes present among flagged records, and what can they tell us about coverage utility?
4. Does the direction gap persist when we compare repeat observations of the same recorded branch?

## 2. Data and methods

We used only [the main-module v3 table](../baseline/runs/6c-v3/processed_mainonly.csv). It contains 9,469 libpng and 2,156 zlib records under GCC O2. Each of the ten runs includes both flag classes. Earlier data versions and duplicate overnight archives were excluded. Each retained row is an observation. Repeated branch IDs preclude interpreting rows as independent program replications.

The original analysis trains one model on one libpng repetition and evaluates it on the zlib repetition with the same number. We retained the eight feature sets and the estimation procedure. Each model uses training means and population scales, starts from zero and runs 2,000 full-batch logistic updates at step size 0.05. The baseline uses path length and branch hit count. An AUROC of 0.5 corresponds to chance ranking. Each positive-negative score tie receives half credit. Run-level AUROCs receive equal weight, and the descriptive standard deviation uses divisor five.

For the exploratory extension we exchanged training and test programs. To test sensitivity to arbitrary repetition numbering, each fitted model was evaluated on each destination run. Each one-to-one assignment uses five different source runs and five different destination runs. We computed the minimum and maximum mean over the 120 assignments in each direction. These are finite-data sensitivity bounds. Every assignment reuses the same runs.

We defined incomplete solver records as rows with both result and elapsed-time fields blank among observations carrying a positive flag. All rows were retained for decision-label scoring. Within each run we examined consecutive flagged blanks in timestamp order among all retained rows, then required consecutive candidate IDs as a sensitivity check. This last condition was chosen after the unusual block was observed.

In the exploratory extension we held each fitted baseline fixed while changing how its test records contributed to AUROC. We defined a first record within each run and branch ID by timestamp. For repeats, we compared all positive-negative pairs, pairs with different IDs and pairs with the same ID. Same-ID comparisons require both flag values among repeats. We either weighted each eligible pair equally or calculated a separate AUROC per eligible ID and averaged these values equally within a run. All estimates average runs equally.

We checked sensitivity by dropping one matched score independently in each direction in all 25 ways. We also examined all four training and test program combinations with unequal repetition numbers, averaging 20 scores per cell to keep the design balanced and exclude evaluation on the training run. No new data were collected.

We subsequently checked whether the two baseline inputs could be reconstructed from event metadata. We substituted candidate ID for path length and the number of earlier retained visits per run and branch for hit count. We repeated the baseline analysis, fitted each input separately and evaluated two fixed rankings and a shallow classification tree. These checks were chosen after inspecting the archive. The [Phase H report](../docs/audit/PHASE_H.md) specifies the controls and split rules.

To trace the two fields, we inspected four archived logger snapshots, the extractor and the analysis script. We compared integer values in candidate logs after removing byte-identical file copies. We searched for exact matches to v3 using timestamp, recorded branch ID and candidate ID. We kept those files outside the model evaluation. The [provenance audit](../docs/audit/PHASE_I.md) lists the sources, checks and exclusions.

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

### 3.3 Repetition and the unit of comparison

In every run, the hit count matched the number of earlier retained rows with the same recorded branch ID. All 1,295 first observations were flagged, compared with 2,445 of 10,330 repeat observations (23.67%). First observations alone have no negative examples, so their AUROC is undefined.

| Test comparison | libpng to zlib | zlib to libpng | Mean difference | Omission range |
|---|---:|---:|---:|---:|
| Full set | 0.9367 | 0.7934 | +0.1433 | +0.1125 to +0.1693 |
| Repeat records | 0.9019 | 0.7731 | +0.1288 | +0.0943 to +0.1594 |
| Repeats with different IDs | 0.9042 | 0.7730 | +0.1312 | +0.0965 to +0.1614 |
| Same ID among repeats, equal pairs | 0.8053 | 0.7821 | +0.0232 | −0.0113 to +0.0760 |
| Same ID among repeats, equal IDs | 0.8294 | 0.8403 | −0.0109 | −0.0419 to +0.0259 |

![Sensitivity of the recorded-flag AUROC difference to the comparison rule](../docs/audit/G_GAP.svg)

On average only 2.26% of repeat positive-negative pairs on zlib and 1.66% on libpng shared a branch ID. As a result, ranking records from different branches dominates the ordinary repeat-only AUROC. The within-ID analysis instead asks how often a flagged revisit outranks an unflagged revisit to the same recorded branch. It includes 89 eligible run and ID combinations on zlib and 378 on libpng.

Restricting the comparison to these eligible IDs while allowing all pairs yields an intermediate difference of +0.0660. Giving all distinct ordered pairs of eligible IDs equal weight produces −0.0496. Eligibility and weighting therefore matter even before requiring a shared ID. The overlapping omission ranges describe sensitivity to the available runs. They cannot establish equality of performance. See the [analysis and definitions](../docs/audit/PHASE_G.md) and [full results](../docs/audit/G_SUMMARY.tsv).

### 3.4 Training and test composition

The middle 50% of path lengths among repeated zlib records ranged from 11 to 17 when flagged and from 3 to 9 when unflagged. For libpng the ranges overlapped substantially at 45 to 137 and 17 to 86. These [descriptive quartiles](../docs/audit/G_FEATURES.tsv) pool rows within each program.

In the separate [balanced comparison](../docs/audit/G_CONTRASTS.tsv) using unequal repetition numbers, scores were higher on zlib test rows for either training program. The difference between the two cross-program means was 0.14328. The average difference when changing the test program from libpng to zlib was +0.13172. The average difference when switching the training program from zlib to libpng was +0.01156. Their sum recovers the cross-program difference algebraically. The programs differ in sample sizes, features and potentially the recording process, so this comparison cannot identify a causal mechanism.

### 3.5 Predictor identity and fixed rankings

Both reconstructed columns matched on every row. Substitution reproduced all 500 cross-program Phase G statistics at the precision reported. Candidate IDs decreased 284 times within timestamp-ordered runs. Thus candidate ID is neither a unique observation key nor a global clock. Within runs, 362 distinct input pairs occurred with both decision values. Even a separate deterministic rule for each run using only these two inputs would misclassify at least 371 rows. The exact source of the decision remains unresolved.

Ranking fewer previous visits higher gave all-row mean AUROCs of 0.9161 on zlib and 0.7869 on libpng, matching the single-input hit-count model. The two-input model improved on the fixed rule by 0.0205 and 0.0065 respectively. On repeat pairs within the same branch ID, the corresponding differences were +0.0097 and −0.0093. With equal weight per eligible ID, the directional gap was −0.0109 for the two-input logistic model and +0.2065 for a depth-limited tree. These contrasts depend on both the model and the unit of comparison.

### 3.6 What the path-length field records

The archived logger passes a running branch-decision counter as path length. A separate candidate counter advances inside the logging routine. Starting at zero, the two values coincide when both advance once per event. The archived extractor reads each column by its own name. This explains how a predictor described as structural can encode the same values as an event counter.

Five distinct candidate files contained 91,780 rows with both fields. All pairs agreed. Two earlier files lacked path length, and we counted one exact file duplicate only once. None of the five files shared an exact event key with v3. We therefore have evidence of equality in earlier candidate logs and a compatible mechanism in the archived source. The executable and raw records used for v3 remain unverified.

### 3.7 Scope of the evidence

For a given recorded decision score, several incompatible coverage histories are possible. For example, assigning zero new edges after every action or assigning one new edge to one action would leave the observed AUROC unchanged. These are hypothetical completions. The archive supplies no way to select between them. Even identifying the 186 missing solver outcomes would leave both attributable coverage and total CPU time undetermined.

## 4. Exploratory comparison with published evidence

We reviewed one comparison per paper in the eight-case convenience set documented by [Schloegel et al. (2024)](https://arxiv.org/abs/2405.10220) and the [case index](https://github.com/fuzz-evaluator#quick-overview). This exercise asked whether a reader could trace a stated comparison to a defined measure and aggregation in the original evidence. We used a published result table as a fixed summary record. We did not run the research systems.

A single first pass classified four comparisons as aligned at the published-summary level and four as partial. None met the protocol's positive-evidence criterion for a discrepancy. The main obstacles were precision, treatment of ties and the aggregation of program-level values. C07 and C08 illustrate how different interpretations of precision or comparator eligibility can affect classification. The [case matrix](../docs/audit/F5_COMPARISON.md) records the alternate counts, sources and one departure from the planned review order. Independent classification remains pending. The published comparisons do not test whether the pilot's missing records recur elsewhere.

## 5. Limitations and implications

Two programs, one compiler setting and five runs per program support a within-archive comparison. Switching direction changes the training sample and the test population together. The within-program reference runs may share branch IDs with the training runs. The equality of candidate ID and path length prevents this archive from separating these interpretations of the same numeric input. The observed hit-count pattern cannot establish when the label was generated or prove leakage. Run pairing cannot remove shared provenance. Predictor timing, event linkage and the source of incomplete records are unresolved. No inference here concerns population prevalence, causal policy effects or the presence of a software defect. The external review is exploratory and unblinded.

A useful reporting practice is to put four items beside each headline number. Identify the actual response, the unit being averaged, the reference denominator and the evidence from which the number was computed. In this archive that practice distinguishes successful numerical reproduction from the still-open efficiency question.

## 6. Conclusion

The original direction is reproducible for a recorded decision flag. Across all records, every one-to-one assignment gave a higher mean baseline AUROC on zlib. Among revisits to the same branch ID, the small directional contrast depends on weighting and the runs retained. A claim about ranking all records cannot be extended directly to ranking observations within a branch. The archived path-length field cannot isolate a contribution from path depth independent of the candidate counter. New edges per DSE CPU second remain unmeasured. The contribution is a traceable case study of the difference between the stated outcome and the outcome available for analysis.

## Reproduction and disclosure

The [evidence index](../docs/audit/F6_DECISION.md) documents the initial audit. The [Phase G report](../docs/audit/PHASE_G.md) links the additional data tables and two independent implementations of the ranking calculations. The [counter replay](../docs/audit/PHASE_H.md) includes fixed rankings, a model sensitivity check and the limits of the source evidence. ChatGPT assisted with analysis, literature extraction and drafting. A human author should verify the source selections, document independent review and follow the intended venue's disclosure requirements. The historical summary is preserved.
