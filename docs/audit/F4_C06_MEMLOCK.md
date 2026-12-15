# C06 · MemLock

16 December 2026 · First pass by ChatGPT · **Aligned at the published-summary level**

## Claim and scope

The [author-hosted ICSE 2020 paper by Wen et al.](https://scqin.github.io/papers/icse2020-memlock.pdf#page=7) gives overall findings in the abstract and conclusion. In Section 4.2, the 10-of-17 group count compares against the set of methods collectively. The next numerical comparison lists named methods and starts with AFL. The claim is a 59.2% increase in unique crashes associated with memory consumption.

Section 4.1 reports five repetitions of 24 hours. [Table 1, PDF p. 8](https://scqin.github.io/papers/icse2020-memlock.pdf#page=8) lists 14 programs and 17 program-by-type rows. Multiple rows for a program represent different categories. Count all 17 to reconstruct the table totals. Counting each program once would omit information.

## Recalculation

| Column | First eight rows | Remaining nine rows | Total |
|---|---|---|---:|
| MemLock | 114, 448, 127, 132, 61, 4, 23, 156 | 273, 10, 16, 5, 145, 18, 264, 3, 210 | 2,009 |
| AFL | 36, 373, 12, 6, 0, 0, 6, 34 | 104, 11, 8, 2, 78, 20, 336, 2, 234 | 1,262 |

Using AFL as denominator gives 100 × (2,009 − 1,262) / 1,262 = 59.19176%, which rounds to 59.2%. A mean of individual percentage gains would be undefined for the rows with zero AFL counts.

The [authors’ project page](https://icse2020-memlock.github.io/) also reports the gain. The audit verifies the arithmetic from published group counts. The run-to-row reduction and crash classification were not independently verified. This statistic counts crashes. It cannot identify a corresponding number of distinct underlying faults. The [later reproduction](https://github.com/fuzz-evaluator/MemLock-Fuzz-eval) is a separate source. Human review remains pending.
