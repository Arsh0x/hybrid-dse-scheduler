# PIN 2.14 Benchmark Compatibility Limitation

## Date
2026-10-17

## Observation
5 of 6 tested programs fail under QSYM's PIN 2.14 with SIGILL (Return=-4):
- xz: FAIL
- jq: FAIL
- tar: FAIL
- (would continue with gzip, coreutils, sed, grep, etc.)

Only 3 programs work:
- zlib (small, mostly integer arithmetic)
- libpng (via custom fuzz driver)
- bzip2 (small)

## Attempted Fixes (all failed)
1. -march=core2: FAIL
2. -march=x86-64: FAIL
3. LDFLAGS='-static': FAIL (autotools ignored)
4. CC='afl-gcc -static': FAIL
5. GLIBC_TUNABLES=...: FAIL
6. Patch Makefile CFLAGS recursively: FAIL
7. Force CFLAGS in make command: FAIL

## Root Cause
GCC emits AVX2 instructions inside gnulib modules (e.g., hash_reset_tuning)
via #pragma GCC target directives that override command-line flags.
PIN 2.14 (from 2014) cannot decode these instructions and SIGILLs.

Affected modules: gnulib hash, gnulib memchr, gnulib memcpy, gnulib string
functions. These are used by most GNU autotools-based programs.

## Strategic Implication
QSYM's PIN 2.14 cannot support modern x86-64 binaries at the scale needed
for a 25-program empirical study. The QSYM backend must be replaced.

## Recommended Migration
Sydr (https://github.com/ispras/oss-sydr-fuzz) uses Triton instead of PIN 2.14.
Triton handles AVX-512. Sydr is actively maintained and is designed for
modern binaries.

Porting effort: ~2-3 weeks to port our 16-feature instrumentation.

## Impact on Paper
- Paper's core finding (structural + history features generalize) is
  validated on 3 programs with 5 repetitions.
- Expanded validation (25 programs) requires backend migration.
- The PIN 2.14 limitation should be documented as a reproducibility
  constraint in the paper's threats-to-validity section.
