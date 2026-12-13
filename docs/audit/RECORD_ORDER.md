# Phase F.2 · Which sequence survives a stricter check?

Exploratory reanalysis of the same ten v3 runs, 13 December 2026. Run `python docs/audit/check_record_order.py` from the repository root. The script checks the archived CSV digest and uses the Python standard library.

## What changes from F.1

F.1 counted adjacent flagged rows and also confirmed that the 21-row block was contiguous in the retained table. Here we sort all retained rows by timestamp within each run. Each row in a block must be flagged and have both solver fields blank. In the stricter version each successive candidate ID must also increase by exactly one. Candidate IDs can repeat within runs. Unit steps are a sensitivity check on recorded order, not proof of a shared process or an unfiltered event stream.

| Run | ID decreases | Longest blank block among all retained rows | Longest with unit ID steps |
|---|---:|---:|---:|
| libpng 1 | 25 | 1 | 1 |
| libpng 2 | 28 | 21 | 15 |
| libpng 3 | 18 | 1 | 1 |
| libpng 4 | 17 | 1 | 1 |
| libpng 5 | 25 | 1 | 1 |
| zlib 1 | 31 | 1 | 1 |
| zlib 2 | 34 | 1 | 1 |
| zlib 3 | 38 | 1 | 1 |
| zlib 4 | 35 | 1 | 1 |
| zlib 5 | 33 | 1 | 1 |

In libpng repetition 2 the retained block separates into four ID intervals: 540–554, 570–571, 587–588 and 610–611. The first spans 3.878580 seconds and 15 distinct branch IDs. Gaps between IDs cannot establish record loss because the archive was filtered. The full 21-row interval spans 26.287319 seconds. Across all runs, 152 isolated blanks and seven multirow unit-step blocks account for all 186 blanks among flagged rows. All seven multirow blocks occur in one run.

## Revisiting the restart hypothesis

Across 284 decreases, all 113 in libpng land on 3 and all 171 in zlib land on 1. The 611-to-3 transition after the block ends at the usual libpng value. Its gap of 31.945654 seconds is the largest in that run, but four decreases elsewhere have longer gaps. The gap follows the blank records. It cannot establish a preceding outage or explain the blanks. The repeated destinations also cannot rule out a restart.

## Evidence boundary

The repository inventory reports only the processed CSV, analysis script and results under 6c-v3 at commit 9ee21bf. Listed raw logs are from other experiments. The original conversation export (printed pages 836–838) shows an extractor version that could leave solver fields empty after an unmatched record. The executed version and the raw records for this specific run remain unverified. A blank is compatible with an absent event, absent recording or an unmatched record. Keep these categories unresolved.

The next evidence check is a read-only inventory of historical file names, including deleted CSVs outside the v3 directory. A record needs a matching experiment identity and time range before it can support attribution. If those records are unavailable, retain the observation as a single-run exception. The stricter rule was chosen after inspecting the cluster. This is a sensitivity analysis on discovery data, not independent confirmation.
