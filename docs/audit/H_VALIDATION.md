# Follow-up protocol · Draft for review before inspecting new data

The ten v3 runs are discovery data. Reproducing their calculations closes the numerical check only. No independent dataset, second-reader judgment or supervisor approval is claimed here.

## 1. Trace the measurement

Use `python ~/Downloads/phase-h.zip --evidence` from the project root for a read-only index of likely evidence in tracked files. It reports filenames and line numbers. A filename match is a lead. Check the actual records before marking any item verified.

| Evidence needed | How to check it | Status at handoff |
|---|---|---|
| Decision and counter source | Trace assignments, increments, resets and write order. Identify fields computed during extraction. | Earlier transcript only |
| V3 build and run link | Compare revision, build or binary digest, configuration, run ID and time range against original manifests. | Unverified |
| Raw to processed transformation | Compare raw and processed fields for the same event. Account for filtering and missing or multiple matches. | Unverified |
| Utility measurement | Require a defined coverage reference, attributable new edges and total DSE CPU time before considering efficiency. | Absent from v3 table |

Keep records with ambiguous links unresolved. Candidate ID alone, even with run ID, is insufficient. Preserve original files and hash any input used in a new analysis.

## 2. Independent data check

Before inspecting fresh flags, record the data source, collection dates, program set, unit of independent replication, inclusion rules and exact scoring procedure in a dated revision. Use only independently collected, authorized archival records with compatible fields. Compare hashes and event identities against v3 and known copies. Report all eligible runs, including single-class and unusable ones, with explicit reasons. A second copy of an old run adds no evidence.

1. Report candidate-ID equality and hit-rank agreement separately, by program and run. For tied timestamps require a documented tie-breaker or mark visit rank unresolved. Any mismatch rejects exact identity for that input on the new data.
2. Use the original path and hit fields for the fitted model even if reconstruction differs. Freeze the source model selection before reading test labels. For each new test run, average scores over the five archived source fits for each source program separately. Subtract the fixed fewer-prior-hits AUROC once per test run. Keep target runs as the unit of reporting. Do not treat source fits as additional target runs.
3. The primary descriptive comparison is the all-row AUROC difference above. Also report repeat-only results and within-ID results with equal pair and equal ID weights. A single-class group has undefined AUROC. Report eligibility denominators. Preserve all directions and any sign reversals.
4. Separate same-program replication from evaluation on a new program. Repeating the original direction comparison requires independent runs of both programs with a fixed pairing rule. Report dependence between reused sources. Avoid population claims from a small program set.

## 3. Independent publication review

Have a second human reader complete the existing blinded worksheet before viewing the first ratings. Preserve both original answers, exact agreement counts and the reasons for subsequent adjudication. Leave the fixed eight-study set unchanged. Check the draft's evidence boundaries with the supervisor before any submission.

## Decision

The defensible current result is a two-program measurement case study. Keep the counter equality tied to the archived rows. Require authenticated source evidence for any implementation explanation and external observations for any claim of recurrence.
