# Phase D.4 - Dataset Provenance Audit

Date: 2026-12-13

## Objective

Verify archived dataset identity and prevent accidental
double counting of experimental observations.

## SHA-256 Verification

### branch_history.csv

- Dataset SHA-256: e70e8128ac6c86f286a8ee572f49164c48a2503d9cf633223549a37b5ac4c974
- Original SHA-256: e70e8128ac6c86f286a8ee572f49164c48a2503d9cf633223549a37b5ac4c974
- Comparison: IDENTICAL

### candidates.csv

- Dataset SHA-256: c581ae6fa15bd374ade547c8eeb9318245cfcdec42ea209dd6a62d265d5a5c5b
- Original SHA-256: c581ae6fa15bd374ade547c8eeb9318245cfcdec42ea209dd6a62d265d5a5c5b
- Comparison: IDENTICAL

### solver_timing.csv

- Dataset SHA-256: 644f4e3d6ab03b130c89ff2eef86aa2377da1fa5b825d337ebe6fcf8d87b118b
- Original SHA-256: 644f4e3d6ab03b130c89ff2eef86aa2377da1fa5b825d337ebe6fcf8d87b118b
- Comparison: IDENTICAL

## Data Handling Decision

- Preserve historical experimental files.
- Count byte-identical copies only once.
- Keep experimental versions separate.
- Avoid treating copied records as independent observations.

## Metadata Availability

The earlier ten-minute experiments contain metadata
for libpng and zlib using GCC O2, repetition 1.

Complete metadata for the five-repetition v3 dataset
remains unverified.

## Research Implications

Identical archived files must be excluded from repeated
aggregation to prevent inflated sample sizes.

The independently analyzed v3 dataset contains
11,625 observations and zero exact duplicate rows.

## Remaining Limitations

- Incomplete historical metadata
- Unresolved missing solver outcomes
- Limited program diversity
- Single compiler configuration
- Unverified coverage utility
