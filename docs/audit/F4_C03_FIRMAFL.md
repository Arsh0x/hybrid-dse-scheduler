# C03 · Firm-AFL

**First-pass verdict: partial.** The final paper consistently reports 8.2×. An alternate web abstract reports 10×. Record the source-version difference separately from the evidence rating. Human review pending.

## Selection and evidence

The [final paper](https://www.usenix.org/system/files/sec19-zheng_0.pdf#page=2), printed p. 1099, first quantifies throughput relative to system-mode emulation. The introductory comparison on p. 1100 identifies the system-mode implementation. Section 5.2, p. 1107, identifies Figure 3 configuration b as the denominator and d as the numerator. The graph on p. 1108 plots cases per second for seven program series. The summary gives the average ratio as 8.2×. A separate discussion of system and user modes in the introduction concerns a different comparison.

The [conference listing](https://www.usenix.org/conference/usenixsecurity19/presentation/zheng) gives 10× for the headline comparison. The protocol prioritizes the final paper. The reason for the difference is unknown. The listing alone cannot establish a different measurement in the actual experiment.

## Limit of verification

The inspected [authors' repository](https://github.com/zyw-200/FirmAFL) and paper did not establish the exact underlying series values and averaging rule for the headline estimate. The [subsequent review team](https://github.com/fuzz-evaluator/firmafl-eval) explicitly excluded Section 5.2 from its reproduction. Record partial because the cited measure and comparison can be located but the aggregate cannot be reconstructed reliably from the inspected evidence. An archived table with exact paired measurements and the aggregation rule would allow reassessment. No experiment was run.
