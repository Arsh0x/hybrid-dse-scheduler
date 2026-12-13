# Phase D.3 - Research Label Validity

Date: 2026-12-13

## Original Research Objective

The original formulation defines utility as the discovery
of at least one previously unseen edge.

## Observed Experimental Label

The archived classification dataset uses is_interesting
as its binary response variable.

## Available Evidence

- 11,625 retained observations
- Two programs
- Five repetitions per program
- Recorded candidate decisions
- Partial solver outcomes and timings
- Independently reproduced classification statistics

## Missing Evidence

- Attributable new coverage outcomes
- Previously unseen edge counts
- Coverage utility labels
- Complete DSE CPU expenditure

## Interpretation

The existing AUROC measurements quantify prediction
of recorded selection decisions.

The available experimental records cannot establish
an improvement in coverage efficiency.

## Additional Data Quality Concern

The six-hour dataset directory and individual libpng
logs have identical row counts across three CSV files.
Their identity requires checksum verification before
any aggregation.

## Research Decision

Preserve the original utility definition.
Treat selection prediction as a separate empirical question.
Restrict current conclusions to recorded decision behaviour.
Keep the coverage efficiency hypothesis open.

## Limitations

The absence of coverage columns in the inventoried CSV
files does not establish that all historical coverage
artifacts are unavailable.
