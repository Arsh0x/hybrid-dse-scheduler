# C04 · FishFuzz

**First-pass verdict: aligned at the published-summary level.** An arithmetic check recovers both totals from the original paper. Independent trial data remain unverified. Human review pending.

## Selection under F.3

The [final paper](https://www.usenix.org/system/files/usenixsecurity23-zheng.pdf) uses a generic baseline in the numerical abstract comparison. The conclusion reports counts without a named comparator. Section 6.1 compares with a runner-up described by rank. We interpreted a named comparator as an explicit method name in the same quantitative comparison in prose. The first qualifying passage is Section 6.2, printed p. 1351, under Bugs Found. We selected the first proposed variant (FF_AFL) and the first named comparator (AFL++). A second reviewer should verify this choice before seeing the rating.

## Arithmetic check

[Table 6, printed p. 1352](https://www.usenix.org/system/files/usenixsecurity23-zheng.pdf#page=11) reports the ASan benchmark with ten 60-hour rounds. The comparison uses the sum of per-program mean unique-bug counts over the 11 displayed rows. Keeping the published row order and scaling by ten makes the arithmetic exact at displayed precision.

| Column | Ten times each displayed mean | Sum after dividing by ten |
|---|---|---:|
| FF_AFL | 6, 9, 13, 20, 19, 33, 66, 18, 3, 40, 174 | 40.1 |
| AFL++ | 2, 0, 7, 20, 0, 26, 1, 18, 2, 40, 73 | 18.9 |

The ratio of the two sums is 401/189, approximately 2.12. Both totals agree with the prose and the reported sum row. They are benchmark summaries, not counts of distinct bugs pooled across all trials. The rating relies on the versioned published table as the archived result under F.3. Raw-data reproducibility would require the individual trial records and classification rules.

## Artifact boundary

The [official artifact appendix](https://www.usenix.org/conference/usenixsecurity23/presentation/zheng) describes a two-stage benchmark. The [independent reproduction](https://github.com/fuzz-evaluator/FishFuzz-eval) also examines a two-stage coverage comparison. Neither is evidence of a fresh reconstruction of the Table 6 ASan trial means. Use the same summary-versus-trial distinction for every case.
