# Phase G · How the unit of comparison changes the result

16 December 2026 · Exploratory extension of commit 78704be · Existing v3 records only

**The large direction gap describes how the baseline ranks rows drawn from the entire run.** On repeat visits the gap is +0.129 across all pairs and +0.023 when comparisons stay within a recorded branch ID. Giving each eligible ID equal weight gives −0.011. The small within-ID contrasts change sign under run omissions. The data do not establish either direction as superior for comparisons within an ID.

![Changing the comparison rule reduces the gap and changes its sensitivity to omissions](G_GAP.svg)

## G.1 · A first observation is a special case

We sorted each run by timestamp. There were no timestamp ties. For every retained row, the recorded hit count equalled the number of earlier rows with the same branch ID in that run. Every first retained row was flagged. The checks use the pair of run ID and recorded branch ID. The same ID can contribute once in each run.

| Test program | Total rows | First rows flagged / first rows | Repeat rows flagged / repeat rows | Repeat IDs with both flags, summed over runs |
|---|---:|---:|---:|---:|
| libpng | 9,469 | 1,092 / 1,092 | 2,123 / 8,377 | 378 |
| zlib | 2,156 | 203 / 203 | 322 / 1,953 | 89 |
| Combined | 11,625 | 1,295 / 1,295 | 2,445 / 10,330 | 467 |

First records alone contain no negative example, so their AUROC is undefined. On repeat observations 23.67% were flagged. An apparent link between the hit counter and the flag calls for checking how the original decision was constructed. A deterministic relationship in the retained table cannot prove a specific implementation, data leakage or the order in which fields were recorded. Neither field establishes later coverage gain.

In a run, let p be the fraction of positives that are first records. Then the all-row AUROC equals p times the concordance of first positives against all negatives plus (1 − p) times the repeat-only AUROC. This identity holds because every negative is a repeat. The verifier checks it per evaluation before averaging. First positives versus all negatives scored 0.9914 forward and 0.8332 in reverse. Excluding them reduced the matched direction gap by 0.0144. The rest of the gap survives.

[Run counts](G_RUNS.tsv) · [All scores](G_SCORES.tsv)

## G.2 · Feature distributions

The two baseline variables have different scales and class separation. On zlib repeats, the middle halves of the flagged and unflagged path lengths do not overlap. On libpng they overlap from 45 to 86. Hit counts also overlap more in libpng by this description. These are distributions conditional on observed flags. They suggest a difference in how easily rows can be distinguished, without identifying its cause.

| Repeat rows | Flag | Rows | Path length, median [Q1, Q3] | Prior hits, median [Q1, Q3] |
|---|---:|---:|---:|---:|
| libpng | 1 | 2,123 | 88 [45, 137] | 6 [2, 15] |
| libpng | 0 | 6,254 | 36 [17, 86] | 14 [6, 28] |
| zlib | 1 | 322 | 14 [11, 17] | 3 [1, 5] |
| zlib | 0 | 1,631 | 6 [3, 9] | 13 [6.5, 21] |

These quartiles pool rows within each program and use linear interpolation at fractional ranks (n − 1) times the quantile from a zero origin. The [feature table](G_FEATURES.tsv) also reports every run separately and includes all-row distributions. In contrast, the AUROC summaries below weight the five run scores equally.

## G.3 · What is being compared?

We reused the exact [Phase F baseline procedure](check_v3_archive.py) on all training rows. We changed only the test comparison rule for this table. For each direction, training repetition i was tested on repetition i of the other program. Each result averages five scores. A positive gap means a higher average on zlib test rows. All differences use unrounded inputs.

| Rule | libpng to zlib | zlib to libpng | Gap | Range after one omission in each direction |
|---|---:|---:|---:|---:|
| Original, all rows | 0.9367 | 0.7934 | +0.1433 | +0.1125 to +0.1693 |
| All rows, equal total weight per ID | 0.9390 | 0.8391 | +0.0999 | +0.0219 to +0.1261 |
| Repeat rows | 0.9019 | 0.7731 | +0.1288 | +0.0943 to +0.1594 |
| Repeats, equal total weight per ID | 0.8569 | 0.7210 | +0.1359 | +0.0334 to +0.1866 |
| Repeats, different IDs only | 0.9042 | 0.7730 | +0.1312 | +0.0965 to +0.1614 |
| Repeats, same ID, equal pairs | 0.8053 | 0.7821 | +0.0232 | −0.0113 to +0.0760 |
| Repeats, same ID, equal IDs | 0.8294 | 0.8403 | −0.0109 | −0.0419 to +0.0259 |

The ordinary AUROC compares every positive with every negative within a run, giving half credit for ties. On repeat rows, same-ID pairs account for only 2.26% of these comparisons on zlib and 1.66% on libpng, averaging fractions across runs. The all-pair repeat score therefore largely reflects comparisons between different IDs.

- Equal total weight per ID assigns each included row the reciprocal of its ID's row count in that run and subset. Pair weights are the products of the row weights. The flags can come from different IDs.
- Same ID, equal pairs retains only positive-negative pairs within an ID. An ID with P positives and N negatives contributes P × N pairs.
- Same ID, equal IDs averages a separate AUROC per eligible ID within each run. In both same-ID analyses the ID must have both flags among repeats. A one-class ID cannot yield a within-ID AUROC.
- Omission ranges independently drop one matched score from each direction, giving 25 overlapping choices. The [summary](G_SUMMARY.tsv) also gives the five omissions using the same repetition index for both directions. Both same-ID ranges still cross zero under that restriction. These are descriptive checks. They cannot establish equivalence, sampling uncertainty or significance.

**Eligibility also matters.** Restricting to the same eligible IDs but allowing all row pairs yields 0.8624 versus 0.7964, a gap of +0.0660. This includes 1,487 zlib and 7,670 libpng repeat rows. If each ordered pair of distinct eligible IDs receives equal weight, averaging all positive rows of one against all negatives of the other, the gap is −0.0496 (0.7279 versus 0.7776). Its range is −0.0751 to −0.0039. This last comparison equalizes the marginal ID weights for each flag, matching the equal-ID within-branch analysis. Restricting eligibility, changing weights and requiring a shared ID change the question. Attributing the entire reduction to any one factor would overstate the evidence.

## G.4 · Training and test programs

For a separate comparison we used all ordered pairs of different repetition numbers i and j, also for cross-program evaluations. Each cell averages 20 scores. A model fitted on run i never scores its own run. The same-program cells may still share branch IDs between runs. They are descriptive references for the direction comparison.

| Training program | Test on libpng | Test on zlib | Difference, zlib minus libpng |
|---|---:|---:|---:|
| libpng | 0.82364 | 0.93680 | +0.11317 |
| zlib | 0.79352 | 0.94380 | +0.15028 |

The all-row cross-program difference in this design is 0.14328. Holding the training program fixed, the two test-program differences average **+0.13172**. Holding the test program fixed, the differences between libpng-trained and zlib-trained scores average **+0.01156**. These two contrasts sum to the cross-program gap before rounding. Thus the test set is associated with the larger change in these comparisons. This is an algebraic breakdown of a separate set of averages. It cannot estimate causation or allocate explained variance.

The training contrast itself changes sign across test programs. Switching training from zlib to libpng changes the mean by +0.03011 on libpng and −0.00700 on zlib. Same-program familiarity, row counts, feature distributions and the recorded selection process remain entangled. See [all contrasts](G_CONTRASTS.tsv).

## Replication and limits

Run `python -B docs/audit/check_phase_g.py` from the repository root with Python 3.10 or later. The verifier imports the existing F.5 functions and checks the original v3 SHA-256. It recalculates ten baseline fits, 50 cross-program evaluations and 40 same-program evaluations. The 50 original scores must agree with F.5 within 1e-9. Each of the 90 evaluations yields ten related statistics. The accompanying tables are checked at eight decimals. The optional `--print-only` flag prints regenerated values without updating any files.

A separate dense implementation directly enumerated positive-negative pairs and checked all 900 estimates against the rounded tables within 0.0000000051. The optional [reference checker](phase_g_reference.py) requires NumPy. The main verifier uses only the Python standard library. Agreement checks calculations on shared inputs. It adds no independent observations.

The analyses were chosen after examining the original direction gap, including the checks of eligibility and repetition. Run numbering does not imply matched experimental conditions. Ten runs of two programs cannot estimate field-wide effects. No new experiments or coverage outcomes are included. Human review of the eight-study comparison is still pending, and this extension does not alter its ratings.
