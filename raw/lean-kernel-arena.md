# Lean Kernel Arena — Lean FRO (raw capture)

> Source: https://arena.lean-lang.org/
> Publisher: Lean FRO · Date: undated (live page; "Round in progress"; newest checker entry dated 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page; the results table text is flattened and some columns are hard to align, so exact counts for individual checkers are not recorded here). Condensed paraphrase.

## What it is

- The arena presents, tests, and benchmarks proof checkers (independent kernels) for the Lean theorem prover.
- Round-based: results are comparable only within a round, since checkers, tests, and the Lean version change between rounds. Closed rounds are archived on a rounds page.

## Scoring

- Each checker runs a suite of test inputs: invalid proofs it should reject, valid proofs it should accept, and corner cases with no expected outcome.
- For each group it counts correct, wrong, and declined answers. Crashes and time-outs count as declined. Checkers may decline features they do not implement.
- Sort order: first by the number of wrongly accepted invalid proofs, then wrongly rejected valid proofs, then time to check the mathlib test (checkers that cannot finish rank lower), then declined tests.
- Performance: measured on the mathlib test, the largest valid test. Time is virtual CPU time at a fixed 6.0 Ginstr/s from instruction counts, plus peak memory. Per-test cells show runtime relative to the `official` checker.

## Downloads and contributing

- Test tarball `lean-arena-tests.tar.gz`: 140 good tests and 98 bad tests, 8.4 MB, excluding tests above 10 MB. Raw data: `results.json` (11.6 MB).
- Tutorial tests exercise one feature of the Lean type system at a time (definitions, inductives, recursors, projections, definitional equality, quotients). The project wants more tests that should be rejected.
- Submission details are in the project README.

## State of the table when captured (2026-12-16)

- About 41 checkers listed (examples: `lean-jl`, `leck-kernel`, `alien`, `nano-lean`, `rpylean`, `slean`, `gruszka`, `sokonanoda`, `mathgraph`, `kefir`, `pestka`, `nanobruijn`, `nanoda`, `tenet`, `lean4lean`, `nanoclo`, plus `official` at v4.35.0 and `official-nightly`).
- Top rows show 98 invalid proofs rejected and 150 valid proofs accepted, with 30 corner cases handled, with no wrong answers.
- Several checkers wrongly accept some invalid proofs (for example `sokonanoda`, `nanoda` at the time of its listed entry, `con-ron`, `kiota`) and several lower-ranked experimental ones accept many.
- Checkers differ widely in speed on the mathlib test. The table lists `lean-jl` at 48.8 s, `official` v4.35.0 at 33.5 min, and the slowest at about 51 min. Some entries show no result on the mathlib test.
- Test names include `cedar`, `con-leche`, `cslib`, `init`, `init-prelude`, `mathlib`, `navier-stokes-euler`, and `reachability`.
