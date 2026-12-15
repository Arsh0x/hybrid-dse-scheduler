# C08 · SoFi

16 December 2026 · First pass by ChatGPT · **Aligned at the published-summary level, conditional on the selection below**

## Selection requires a second reader

We inspected the [SMU archive](https://ink.library.smu.edu.sg/sis_research/6939/) and its [full proceedings copy](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=7942&context=sis_research) of [He et al., CCS 2021](https://doi.org/10.1145/3460120.3484823), printed pp. 2229–2242. The institutional copy has two front pages. SHA-256 of the inspected PDF was `8db467455326190e9f2e22e92f7f93f597e1d82eba72982952962cfc0860bbcb`.

The abstract and Section 8 give standalone discovery counts. Section 5.2, p. 2237, compares with Superion on five engines, but five describes the sample size. The nine exclusive bugs and seven-of-nine coverage statement use unnamed groups. The discussion of two examples in relation to DIE explains a hypothesized mechanism. It gives no measured pair of per-method outcomes for those examples.

In Section 5.3 on p. 2237, the results paragraph names the ablated variants, then quantifies the loss relative to full SoFi. We treated a named variant as a comparator and read the two adjacent sentences together. The first is SoFi_V, the version without the validity components. The paper describes about eight fewer bugs on average. This is the first numerical difference we identified with a named comparator under that reading. The protocol leaves the treatment of internal variants open.

## Evidence and arithmetic

Section 5.1.3 on p. 2236 describes a 24-hour budget, ten repetitions for RQ1 and an ablation study for RQ2. The RQ2 passage and [Table 1, p. 2238](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=7942&context=sis_research#page=12) identify the 24-hour means. We did not infer a separate RQ2 repetition count from RQ1.

| Method | Mean unique bugs per engine in printed row order | Sum |
|---|---|---:|
| SoFi | 0.4, 0, 0, 0, 5.4, 0.8, 5.2, 0, 0.4 | 12.2 |
| SoFi_V | 0, 0, 0, 0, 1, 0, 2.5, 0, 0 | 3.5 |

The difference between sums of engine means is **8.7**. Dividing again by nine would yield 0.967 per engine, a different quantity. Treat the prose as approximate. Conventional rounding to the nearest integer gives nine. The rating concerns the documented measure and comparator, with no assertion of an exact eight. A stricter reader could reasonably rate the approximation or run basis partial. If variants are excluded and the remaining passages fail the selection rule, use no_claim. Keep both questions open for adjudication.

## Order of review

The [project site](https://sites.google.com/view/sofi4js) and [later reproduction](https://github.com/fuzz-evaluator/SoFi-eval) were seen during the search for the full paper, after screening the abstract but before selecting the final passage. This departs from the F.3 order. The evidence used for the rating comes from the original paper. A second reader should select the passage independently.
