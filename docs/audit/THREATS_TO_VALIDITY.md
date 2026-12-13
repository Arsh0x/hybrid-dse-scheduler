# Threats to validity

13 December 2026 · Suggested manuscript text

**Construct validity.** Our original endpoint was previously unseen coverage per DSE CPU second. The retained records contain a decision flag and partial solver outcomes. Neither a positive decision nor a satisfiable constraint establishes a coverage gain. The archive therefore supports a descriptive study of recorded decisions and outcome availability.

**Internal validity.** Candidate identifiers recur within runs. Matching errors are possible, although identifier reuse alone does not demonstrate an incorrect join. The first retained observation in each run records one prior SAT result and zero branch hits. Filtering, initialization and the timing of history updates remain possible explanations. The processed file alone cannot establish leakage.

**Missing observations.** Solver fields are absent for 4.97% of flagged records overall, with different rates across programs. Restricting analysis to observed outcomes may change the composition of the sample. The September handoff describes cases without a solver invocation, but it provides no row-level explanation for these 186 cases.

**External validity.** The data cover two programs under GCC O2. Additional repetitions of the same programs provide limited evidence about new programs, compiler families or optimization levels. The compatibility note lists three successes and three failures while reporting five failures in six tests. We omit a compatibility rate pending reconciliation with run records.

**Reproducibility.** The handoff names AFL++ in its heading and AFL 2.52b in its environment description. The exact version for the October runs requires contemporaneous metadata. The checksum identifies the archived CSV. It cannot certify the original collection or filtering procedure.
