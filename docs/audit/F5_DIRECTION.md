# F.5 · Does the archived result hold in reverse?

16 December 2026 · Follow-up on the original v3 data · Exploratory, separate from the eight-paper review

**The original direction reproduces. The reverse direction is weaker for all three feature families highlighted in the historical summary.** The baseline mean drops by 0.1433 AUROC in the matched analysis. The result concerns the recorded decision flag.

## Evidence and design

The input [processed_mainonly.csv](../../baseline/runs/6c-v3/processed_mainonly.csv) contains 11,625 records, five runs of each program, GCC O2. Its SHA-256 is `bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967`. The [archived summary](../../baseline/runs/6c-v3/RESULTS.md) describes two-way transfer. The [analysis script](../../baseline/runs/6c-v3/per_rep.py) as supplied fits on one libpng run and scores the same-numbered zlib run. The other four runs are outside that fit. The description of leave-one-repetition-out training in the summary is therefore inaccurate.

We reproduced this direction, then exchanged source and destination on the same fixed CSV. Both analyses used the eight archived predictor lists, recorded flag as response, training-only standardization with population SD, zero-initialized unpenalized logistic regression, 2,000 full-batch updates and step size 0.05. Constant training columns use scale one. AUROC is the fraction of positive-negative pairs in the right order with half credit for a tie. Each matched run contributes equally. SD divides by five. Agreement at three decimals was assessed against all eight forward means and eight SDs.

| Feature family | libpng → zlib mean | SD | zlib → libpng mean | SD |
|---|---:|---:|---:|---:|
| Baseline | 0.937 | 0.014 | 0.793 | 0.067 |
| History frequency | 0.916 | 0.011 | 0.787 | 0.037 |
| Structural | 0.872 | 0.016 | 0.776 | 0.070 |
| Symbolic | 0.604 | 0.172 | 0.750 | 0.119 |
| Instruction mix | 0.587 | 0.006 | 0.539 | 0.035 |
| History outcomes | 0.498 | 0.069 | 0.468 | 0.049 |
| Control flow | 0.488 | 0.123 | 0.536 | 0.023 |
| Geometry | 0.459 | 0.142 | 0.436 | 0.035 |

Source files are the [summary](F5_V3_SUMMARY.tsv) and [400 pair scores](F5_V3_PAIRS.tsv). The two programs have different observation counts and flagged fractions. Direction changes both the training and evaluation distributions. This comparison cannot isolate which change accounts for the gap. Some families increase in reverse.

## Dependence on the numbering of repetitions

We fitted five models per family per direction and evaluated each one on the five other-program runs. For each 5 × 5 matrix we enumerated 5! = 120 one-to-one assignments. Each assignment uses each source and destination run once. Its statistic is the mean of the five corresponding AUROCs. The average over assignments equals the mean over all 25 cells, because every cell occurs equally often.

| Baseline | Matched mean | Mean over all cells | Smallest assignment mean | Largest assignment mean |
|---|---:|---:|---:|---:|
| libpng → zlib | 0.93665 | 0.93677 | 0.93582 | 0.93769 |
| zlib → libpng | 0.79340 | 0.79350 | 0.79249 | 0.79419 |

Even pairing the smallest forward mean with the largest reverse mean leaves about 0.142 AUROC. Renumbering these runs alone cannot explain the gap. The bounds describe sensitivity to pairing. They do not quantify sampling uncertainty. The same ten runs supply every score and assignment. No independent trials were added.

## Precision and checks

The [offline verifier](check_v3_archive.py) combines identical predictor vectors within each run, retaining multiplicity and positive counts for the batch sum. A separate calculation used one row at a time in dense arrays and average ranks. Both agreed on all 400 scores to ten decimal places in this environment. A direct replay of the supplied loop for the matched baseline agreed in both directions. Python and platform floating-point details can affect near ties.

The forward baseline for run 1 was 0.95278422 and the population SD was 0.01439760. To five decimals use 0.95278 and 0.01440, respectively, superseding the D.2 display of 0.95277 and 0.01439. The three-decimal conclusions remain unchanged. The [precision check](F5_V3_PRECISION.tsv) also ranks the linear scores before the probability transform. Floating-point probabilities can tie at extreme values. The reverse mean changes from 0.79340 to 0.79449. The forward mean is unchanged at displayed precision.

## Interpretation

The model ranks records by an archived flag. No row links a dispatch to a measured coverage gain and total DSE CPU cost. Missing solver fields therefore pose a separate question from the availability of the flag. This check does not establish time ordering of features, efficiency, causation, statistical significance or generalization beyond these programs. The reverse check and enumeration were added after the original results were known.
