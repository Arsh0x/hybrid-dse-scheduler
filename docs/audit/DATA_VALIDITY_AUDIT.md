# Phase D.1 · Data validity audit

13 December 2026 · Reference commit 6632993 · Milestone 6c-v3

## What the records measure

The frozen definition in `docs/FORMULATION.md` requires at least one previously unseen edge for a positive utility label. The research log describes `is_interesting` as a flag recorded at the branch decision. The CSV has no per-attempt coverage change, coverage outcome or global CPU-time denominator. Treat the flag as an observed decision indicator. Its exact implementation and the mapping from decisions to attempts remain unverified.

## File checks

Source file: `baseline/runs/6c-v3/processed_mainonly.csv`

SHA-256: `bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967`

The file has 11,625 rows, 28 columns, ten run IDs and zero exact duplicate rows. Five repetitions per program use GCC at O2. The summary reports 14,426 candidates before filtering. The archive contains only the retained v3 rows, so the filtering step could not be reconstructed.

## Solver fields

The result and time fields are blank together in 8,071 rows. All 7,885 unflagged rows lack both fields. This pattern is consistent with selective recording. Among 3,740 flagged rows, 907 record SAT, 2,647 record UNSAT and 186 lack both fields. The archive does not identify the reason for each absence. Keep these outcomes unknown.

## Record identity

Only 1,763 distinct pairs of run ID and candidate ID occur. A join using those fields alone risks assigning outcomes to multiple observations. The run ID and timestamp pair is unique within this file. A separate outcome log could use a different time reference. Validate the original matching rule against source records before attributing an outcome to a specific event.
