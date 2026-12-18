# Phase I · Why the two recorded counters agree

18 December 2026 · Evidence from commit `2ef357d7ccf10591e08631fd739c96774bfddbe0`

**The archived logger provides a mechanism for equality.** The field called `path_length` receives a running branch counter. The logger separately advances a candidate counter. When the two advance once per logged decision from the same starting point, they have the same value. This pattern already appears in the candidate logs examined here. The archive does not establish which executable produced the ten v3 runs.

## Source trace

The line numbers refer to the Phase H commit. The [source manifest](I_SOURCES.tsv) lists file hashes and the last changes recorded in its history.

| Location | Observation | Implication |
|---|---|---|
| [Logger](../../baseline/qsym/solver.cpp.latest), lines 97–98, 619, 625–626 | Two counters start at zero. The branch counter advances, then the logging call passes it in the path-length position. | The value on this route counts branch decisions. It cannot by itself establish a separate measure of path depth. |
| Same file, lines 387–394, 409–411 | The logger checks for an available log, increments the candidate counter and emits the supplied path-length value. The prior hit count comes from branch history. | Equal numbers can arise from two distinct variables. The hit count is a third quantity. |
| [Extractor](../../scripts/extract_dataset.py), lines 21–24, 104, 110–111 | Candidate ID is copied directly. A loop copies path length using its own column name. | The displayed extraction step preserves the two fields separately. |
| [Historical analysis](../../baseline/runs/6c-v3/per_rep.py), lines 98–109 | The structural model uses path length. The baseline adds prior hits. | The model can reproduce candidate-counter information even when the literal ID column is omitted. |

The same counter pattern appears in the 5a, 5g and fix snapshots. The latest logger and the v3 scoring script both list `9ee21bf` as their last change in this history. A shared commit cannot identify the executable used earlier.

If the two counts start at zero and each advances once for every event in a common sequence, both equal the event number after each advance. That explanation is conditional. For example, the branch count advances before the log call, while an unavailable log can return before the candidate increment. The excerpts cannot establish every reset, skipped event or interleaving. The v3 IDs decrease 284 times within runs. They cannot be treated as one continuous within-run sequence.

## What was observed before processing?

We compared integer values in candidate files tracked under the two baseline directories. We counted exact file duplicates once using SHA-256. We did not assume that rows in different files represent independent events. [Log manifest](I_LOGS.tsv)

| Candidate file | Rows with both values | Equal | Exact v3 keys |
|---|---:|---:|---:|
| 5a spike | 344 | 344 | 0 |
| 6c 10-minute libpng | 9,996 | 9,996 | 0 |
| 6c 10-minute zlib | 1,875 | 1,875 | 0 |
| 6h dataset, identical to the libpng copy | 54,287 | 54,287 | 0 |
| 6h zlib | 25,278 | 25,278 | 0 |
| **Five distinct file contents** | **91,780** | **91,780** | **0** |

The 4c and 4d files lack path length and are excluded. The 6h dataset copy and the 6h libpng copy share the same digest. File names do not establish run duration or independence.

The separately analyzed [v3 table](../../baseline/runs/6c-v3/processed_mainonly.csv) has 11,625 equal pairs. The tuple of timestamp in microseconds, recorded branch ID and candidate ID is unique within this table. The collector's 11,625 matches on its first comparison are a self-check. The five comparable candidate files share zero exact tuples with v3. An exact comparison can miss a relationship after re-encoding or filtering. It provides no event-level link here.

The local history inspected for `baseline/runs/6c-v3/` listed only the results, analysis script and processed CSV. The history was not shallow. Files stored outside that path, other branches, external artifacts and untracked data remain possible. The earlier candidate files establish a recurring pattern in the available material. They cannot authenticate a step-by-step reconstruction of v3.

## Consequence for the paper

Report the historical field name and the observed counter interpretation together. A high ranking score for this feature cannot isolate an effect of independently measured path depth. Equality with an identifier does not establish target leakage. The ordering relative to the decision, flag construction, and data available at prediction time require their own evidence. The [Phase H scores](H_SUMMARY.tsv) stay unchanged.

The next decisive evidence would be a build or run manifest tied to the ten runs, the corresponding unfiltered event records, and the extractor revision. If those are unavailable, preserve the uncertainty in the paper. An independent dataset with separately documented path depth could test whether this observation recurs. No new experiments, external replication or independent human ratings are included here.

## Reproduce

Run `python -B docs/audit/check_phase_i.py` at the project root with Python 3.10+ and Git. The check reads Git objects at the fixed commit, compares both manifests, scans the candidate logs, and checks the source markers and last-change metadata. It does not execute the archived research programs. Passing confirms the repository observations. It cannot verify which build ran.
