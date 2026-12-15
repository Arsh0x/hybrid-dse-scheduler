# C05 · FuzzJIT

16 December 2026 · First pass by ChatGPT · **Aligned at the published-summary level**

## Claim and scope

The [USENIX Security 2023 paper by Wang et al.](https://www.usenix.org/system/files/usenixsecurity23-wang-junjie.pdf) gives discovery counts in the abstract and conclusion without a numerical result against a named comparator. Section 5.1, printed p. 1875, paragraph on new bugs, supplies the first eligible comparison. The first comparator named there is Jsfunfuzz. The authors report 33 unique new bugs for FuzzJIT and zero for Jsfunfuzz over one month per engine. The order of other methods differs between prose and table, so match headers by name.

## Recalculation

[Table 5, p. 1876](https://www.usenix.org/system/files/usenixsecurity23-wang-junjie.pdf#page=13) lists 38 rows for the combined comparison. Count each marked bug once per method. The quantities in parentheses are discovery times. The first 33 rows carry FuzzJIT marks, and rows 34–38 add none for FuzzJIT. The Jsfunfuzz column has no marks in any of the 38 rows.

| Method | JavaScriptCore | V8 | SpiderMonkey | ChakraCore | Sum |
|---|---:|---:|---:|---:|---:|
| FuzzJIT | 10 | 5 | 2 | 16 | 33 |
| Jsfunfuzz | 0 | 0 | 0 | 0 | 0 |

Both totals agree with the paper. A percentage improvement over zero would be undefined. This verifies the published counts under the authors’ classification. There was no independent check of uniqueness or of the individual reports.

## Scope of other evidence

The [USENIX artifact proceedings](https://www.usenix.org/sites/default/files/sec23_full_artifact_proceedings.pdf#page=125) describe a software artifact. The evidence for this comparison is the final paper’s marked rows. The [later reproduction](https://github.com/fuzz-evaluator/fuzzjit-eval) considers other measures and cannot substitute for the one-month record. Human review remains pending.
