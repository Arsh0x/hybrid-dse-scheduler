# F.6 · Manuscript and evidence decision

16 December 2026 · Recommended scope for author review

**Proceed with a short two-program reproducibility case study for supervisor review.** Remove the 0.87–0.94 bidirectional wording from any new manuscript. Retain the original results file as a historical record. The stronger result concerns the dependence of the archived flag score on which program supplies the test records. The [draft manuscript](../../paper/decision-label-audit.md) includes this distinction.

## Evidence index

| Question | Evidence | What is established |
|---|---|---|
| What was the planned outcome? | [Formulation](../FORMULATION.md), [log schema](../LOG_SCHEMA.md), [label audit](LABEL_VALIDITY.md) | The planned coverage label and CPU-time denominator differ from the response used for the score. |
| Which records were used? | [Input](../../baseline/runs/6c-v3/processed_mainonly.csv), [provenance](DATA_PROVENANCE.md), [input hash](F5_DIRECTION.md) | Fixed v3 input only. The earlier overnight copies do not add replications. |
| Does the earlier analysis reproduce? | [Results](../../baseline/runs/6c-v3/RESULTS.md), [historical script](../../baseline/runs/6c-v3/per_rep.py), [D.2](STATISTICAL_VALIDATION.md), [new calculation](F5_DIRECTION.md) | All eight forward means and population SDs agree at three decimals. The new precision note supersedes two five-decimal entries. |
| What changes in reverse? | [All scores](F5_V3_PAIRS.tsv), [summary](F5_V3_SUMMARY.tsv), [numeric sensitivity](F5_V3_PRECISION.tsv) | A decrease of 0.1433 in matched baseline AUROC. Reassigning these runs cannot close the gap. |
| How complete are the records? | [Run sensitivity](PHASE_E3_DECISION.md), [flagged order](MISSING_SEQUENCES.md), [retained order](RECORD_ORDER.md) | Program differences and one unusual block. Cause and independent recurrence remain unresolved. |
| Can readers trace other studies’ comparisons? | [Protocol](F3_PROTOCOL.md), [worksheet](F3_CASES.tsv), [matrix](F5_COMPARISON.md) | Eight first-pass ratings. Four aligned and four partial. Independent assessment outstanding. |

## Offline checks

Run from the repository root with Python 3.10 or later. The scripts use the standard library. The CSV is pinned by hash. No Docker, network or new experiments are needed.

```sh
python -B docs/audit/check_review.py
python -B docs/audit/check_v3_archive.py
python -B docs/audit/check_completeness.py
python -B docs/audit/check_missing_sequences.py
python -B docs/audit/check_record_order.py
```

The review check validates worksheet structure, counts and arithmetic transcribed from the publications. Human inspection remains necessary to verify claim selection and transcription. The archive replay compares 400 scores and the derived tables. Passing the checks does not imply independent experimental replication. If machine precision changes a stored value, preserve the log and use `--print-only` on the archive replay to inspect it before changing any reference data.

The local update checks whether the two historical E.2 review files are present. They were absent from the supplied commit list. Their contents are separate from these analyses. The update leaves existing E.2 work unchanged and does not rely on it.

## Open decisions

- Request an independent assessment using the isolated reader packet in the distribution. Preserve all eight first ratings and record exact agreement before discussing differences. Prioritize C07 precision, C08 variant eligibility and the evidence standard used for published summaries.
- Compare the working draft with the primary sources and request supervisor feedback. Record substantive revisions and authorship decisions. No submission or supervisor contact has occurred.
- If independent records with the same event definitions become available, assess the unusual missing-data sequence in a separate study. Leave recurrence unassessed until then.
- Reconsider coverage efficiency only if linked new-edge observations, a defined coverage reference, comparable policy records and measured total DSE CPU time become available. No scheduling improvement can be inferred today.

The fixed eight-case audit ends here. Expanding the sample simply to obtain a discrepancy would undermine the stopping rule. The present evidence supports an audit of this archive. A wider publication claim needs separate justification.
