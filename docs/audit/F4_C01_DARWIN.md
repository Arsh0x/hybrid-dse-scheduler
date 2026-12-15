# F.4 · C01 · DARWIN

15 December 2026 · First-pass document review by ChatGPT · Human review pending

**Verdict: partial.** The paper identifies the comparison, denominator and summary measure. The inspected records do not establish a complete path from original trials to the published count. This rating describes the evidence available for review. It does not imply that the result is wrong.

## Selected claim

Following the [F.3 selection rule](F3_PROTOCOL.md), the first numerical comparison in the [NDSS 2023 abstract, p. 1](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_s159_paper.pdf#page=1) concerns the MAGMA benchmark. The authors report DARWIN as fastest for 15 of 21 bugs observed across the comparison. The following real-world comparison uses another endpoint and is outside C01.

## Evidence chain

| Item | Documented evidence |
|---|---|
| Unit | One bug in the set observed by at least one compared method. The denominator is 21 observed bugs, not all benchmark bugs or all trials. |
| Methods | DARWIN, MOPT and AFL. The result compares three methods. |
| Budget | The MAGMA subsection on p. 11 describes five hours per target per repetition and three repetitions. |
| Aggregation | [Figure 7, p. 12](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_s159_paper.pdf#page=12) displays expected time to reach each bug over three runs. The headline counts bugs for which DARWIN was fastest. |
| Remaining uncertainty | The displayed estimates use limited precision. Some displayed times are equal. Counting displayed minima could depend on tie treatment. Trial-level observations or unrounded estimates plus the comparison rule would allow a stronger check. |

## Sources and decision

The [NDSS listing](https://www.ndss-symposium.org/ndss-paper/darwin-survival-of-the-fittest-fuzzing-mutators/) and the paper identify the publication. The [original authors’ repository](https://github.com/TUDA-SSL/DARWIN) is linked from the paper. Its inspected landing page did not establish a versioned release of the Figure 7 data. A targeted search for a separate data archive also failed to locate a verified match. This is a limitation of this search.

The [later reproduction team's README](https://github.com/fuzz-evaluator/DARWIN-eval#conducted-experiments) describes a FuzzBench coverage comparison. That comparison cannot verify the MAGMA time statistic. A difference between the reproduction's scope and the selected claim is insufficient evidence of a discrepancy in the original paper.

The original figure provides relevant evidence, supporting partial over unavailable. Record any subsequently identified source version and locator before changing this verdict. No numerical replication was performed. The combined review appears in [F.5](F5_COMPARISON.md). This case provides no evidence about recurrence of missing records in the project's pilot.
