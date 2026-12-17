# Phase H · What the two predictors record

17 December 2026 · Exploratory audit of the archived v3 table after f1bdba2

**All 11,625 baseline inputs can be reconstructed from the candidate ID and the number of earlier retained observations of the same branch in the run.** This gives a second interpretation of the published feature names. The archive cannot distinguish a path-length explanation from a candidate-counter explanation. It also cannot establish how the decision was made in the executable.

## H.1 · What is directly observable?

We compared candidate ID and path length row by row, including their CSV text. We separately sorted timestamps within each run and counted prior occurrences of each recorded branch ID. There were no timestamp ties. Both checks had zero discrepancies in every run.

| Program | Rows | Distinct run and candidate ID pairs | ID decreases | Mixed input groups | Rows in those groups | Minimum errors |
|---|---:|---:|---:|---:|---:|---:|
| libpng | 9,469 | 1,653 | 113 | 299 | 683 | 301 |
| zlib | 2,156 | 110 | 171 | 63 | 168 | 70 |
| Total | 11,625 | 1,763 | 284 | 362 | 851 | 371 |

The ID repeats and decreases. Treating it as a unique key or a global time index would be incorrect. The reconstructed counters can still carry meaningful information about execution. Equality alone proves neither leakage nor a software defect.

**Can these two values fully determine the flag?** Within each run we grouped identical pairs of path length and prior hits. Of 10,379 groups, 362 contain both flag values. A deterministic classifier using just those values must disagree with at least the minority class in each group. The minima sum to 371 rows even if the rule may change by run. This is a bound on in-sample classification errors for those inputs. AUROC measures ranking, so the bound has no direct AUROC interpretation.

A separate historical rule also fails here. Predicting a flag exactly when constraint count is positive yields 654 false positives and 256 false negatives. The [research log](../../RESEARCH_LOG.md) discusses an earlier version in milestones 5a–5c. Its claims about constraint count cannot be assumed to hold for v3.

### Evidence for the origin of the fields

- The [schema](../LOG_SCHEMA.md) distinguishes a decision from subsequent coverage. Milestones 4c–4d in the research log describe the flag and a timing change. The v3 results record gives counts and scores. None of these records identifies the precise source and binary used for all ten runs.
- The author's historical conversation export, PDF sheets 81 and 107–108, shows a proposed branch decision using a previous decision in one case and a conditional-branch test otherwise. A separate logging change increments a branch counter for path length and increments a candidate counter at logging. This could produce equal values. The transcript mixes proposals and observations. It cannot authenticate the v3 build. The private export is excluded from this package. Its SHA-256 is `cdb095597a618b96569dc41371078c21c58db806b4e3fdec63842b1ff43a5f55`.
- To resolve the implementation question, match the historical source revision, build hash, run metadata, unfiltered candidate rows and extractor version. Check how the decision, timestamp, candidate ID, path counter and hit count were recorded and reset. Compare raw and processed values before attributing the equality to a particular stage. Without that chain the exact flag logic remains open.

[Per-run counts](H_COUNTS.tsv) · [Earlier order checks](RECORD_ORDER.md)

## H.2 · How much does fitting add?

The first row below is the original logistic procedure fitted from the reconstructed inputs. Its 50 cross-program evaluations reproduce all ten Phase G measures each at the table's eight-decimal precision. This equality follows from the inputs and verifies the replay. It supplies no additional replication. We also fitted each predictor separately, compared two rules requiring no training, and tested one shallow tree.

| Method | All, zlib | All, libpng | Repeats, zlib | Repeats, libpng | Same ID by pair, zlib | Same ID by pair, libpng |
|---|---:|---:|---:|---:|---:|---:|
| Both counters, logistic | 0.9367 | 0.7934 | 0.9019 | 0.7731 | 0.8053 | 0.7821 |
| Prior hits only, logistic | 0.9161 | 0.7869 | 0.8628 | 0.6758 | 0.7956 | 0.7914 |
| Fewer prior hits first | 0.9161 | 0.7869 | 0.8628 | 0.6758 | 0.7956 | 0.7914 |
| Path length only, logistic | 0.8718 | 0.7763 | 0.9011 | 0.7720 | 0.6365 | 0.7655 |
| Larger candidate ID first | 0.8718 | 0.7752 | 0.9011 | 0.7702 | 0.6365 | 0.7423 |
| Tree, depth at most three | 0.7860 | 0.6972 | 0.6488 | 0.5670 | 0.6234 | 0.5797 |

Each column names the test program. Fitted methods train on the other program with the same repetition number and use all its retained rows. Each mean gives equal weight to five test runs. Fixed rules operate on the test rows alone. Fewer prior hits first means sorting by the negative number of earlier visits to that ID. It compares visit numbers across IDs, not absolute timestamps. Same-ID scores here use only repeats and give every eligible positive-negative pair equal weight. Ties earn half credit.

**On all rows**, the two-input baseline exceeds the no-fit visit rule by 0.0205 on zlib and 0.0065 on libpng. It scores higher in five of five zlib runs and three of five libpng runs. **On repeats** these differences increase to 0.0391 and 0.0973. For same-ID pairs the changes are +0.0097 and −0.0093. With equal weight for each eligible ID the changes are +0.0121 and +0.0646. The comparison unit affects the apparent value of the second input.

The hit-only fit and the fixed visit rule give equal AUROCs for all 50 test combinations on all four reported measures. Agreement in AUROC does not imply equal probabilities. The path-only comparison uses rounded floating point sigmoid outputs as in F.5. Saturation can introduce ties. The fixed larger-ID rule ranks integer values directly. It therefore need not give identical results even though the raw columns coincide.

## H.3 · A check with a different model

We used a greedy Gini classification tree with depth limited to three, at least 20 training rows per leaf and unsmoothed leaf proportions. Splits use the largest observed value of the left partition as the threshold. Ties prefer the first feature, then the smallest threshold. We tried one specification without tuning. The all-row zlib minus libpng contrast is +0.0888 for the tree and +0.1433 for logistic regression. With equal weight per eligible ID on repeats, the tree contrast is +0.2065 and the logistic contrast is −0.0109. The small within-ID gap in Phase G is specific to its model and comparison rule. This check cannot establish a general model ranking.

[Run scores](H_SCORES.tsv) · [All four measures and omission ranges](H_SUMMARY.tsv)

Each fitted method has 25 train-test combinations in each direction. Each fixed rule has ten test rows in the score table, one per run. Summary means use matching repetition numbers for fitted methods. The omission range removes one score separately per program in all 25 ways. These overlapping subsets are sensitivity checks, not confidence intervals.

## Reproduction and limits

From the repository root, run `python -B docs/audit/check_phase_h.py` and `python -B docs/audit/phase_h_reference.py`. Both require Python 3.10+ and only the standard library. The first checks the pinned CSV, 150 cross-program scores from F.5, 500 statistics from Phase G and all three H tables. The second uses literal field comparison, separately sorted branch histories and direct pair enumeration to check the conflicts, both fixed controls and the hit-only scores. It does not independently fit the tree. The scripts use the same underlying observations.

These are post hoc diagnostics of one processed table. The archive has no linked new-edge outcome or total DSE CPU denominator. We cannot infer scheduling gains, explain a particular flag by its generating code, or establish that another program will follow this pattern. The [next validation protocol](H_VALIDATION.md) separates the open checks from this replay.
