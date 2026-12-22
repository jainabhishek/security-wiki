# Lessons Learned So Far From a Community Effort to Verify the Rust Standard Library (work in progress) — arXiv 2510.01072 (raw capture)

> Source: https://arxiv.org/abs/2510.01072 (full text read from https://arxiv.org/pdf/2510.01072v3, 13 pages)
> Publisher: arXiv (Alex Le Blanc, Patrick Lam; University of Waterloo) · Date: 2025-10-01 (v1); v3 2025-10-26
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase). Sections 1 to 4 read in full; Section 5 skimmed.

## Abstract and introduction

- `unsafe` Rust lets code skip compiler checks and can cause undefined behavior (UB). The Rust standard library uses it heavily.
- Over 20 CVEs related to the standard library are known; all appear to involve `unsafe` code in some way.
- Amazon started a community effort to verify the standard library, hosted by the Rust Foundation (repo `verify-rust-std`). At least 50 contributors. Focus: safety properties, not full functional correctness.
- The authors solved 1 of 27 challenges (`transmute`) and proposed 2 (Challenges 26 and 27).

## 2 State of current work

- 27 challenges posted; 9 solved; 18 open (3 with real engagement). 24 of 27 came from Amazon, 3 from outside (Cryspen: Challenge 15; Waterloo: 26 and 27).
- Rewards run from 5,000 to 25,000 USD, set by a committee that is mostly Amazon staff. Solutions are reviewed mostly by Amazon staff.
- Coverage is small. In `core`, 361 of 9,078 `unsafe` functions and safe wrappers have Kani function contracts (3.98%). In `std`, 10 of 714 (1.4%).
- Solved challenges: `transmute` (1, Kani), raw-pointer arithmetic (3, Kani), linked list (5, VeriFast), `NonNull` (6, Kani), `core::time::Duration` (9, Kani), numeric primitives (11, Kani), primitive conversions (14, Kani), SIMD intrinsics (15, randomized testing), `RawVec` (19, VeriFast). Six of nine use Kani.
- Tools approved: Kani (bounded model checking on CBMC; proof harnesses use `kani::any()`, `kani::assume`); goto-transcoder (Kani front end for ESBMC; adds k-induction and SMT; solved nothing yet); VeriFast (separation logic, unbounded loops via annotations, supports concurrency); Flux (refinement types, first-order only, unbounded, weak on `unsafe`). In approval: KMIR (K framework, Runtime Verification), Creusot (first-order deductive), RAPx (abstract interpretation).
- Suggested tools per remaining challenge depend on three questions: concurrency (VeriFast), unbounded sizes (VeriFast, Flux), generic type T (VeriFast, Flux). Hybrid use is possible.

## 3 Things learned

- Internal safety properties: some UB happens before any postcondition runs (for example making a misaligned reference in `from_raw_parts`). Specs must check these inside the function body, not as postconditions.
- No one-size-fits-all tool. People still pick Kani for convenience when they can, even though VeriFast is more expressive.
- Trivially safe `unsafe` code is common: 67% of functions in scope for the `transmute` challenge that call `transmute` have no safety constraint at all (for example `as_bytes`).

## 4 Remaining obstacles

- Complex caller requirements (for example "this `MaybeUninit<T>` is initialized", "this pointer came from `into_raw`") are hard to state. Kani's `uninit-checks` flag tracks initialization with shadow memory. The authors propose generalizing it into a dataflow-analysis API.
- Generic-typed inputs: bounded tools check a finite set of concrete types, not all T.
- Concurrent code: Kani and goto-transcoder do not support it; VeriFast does; KMIR and Flux do not appear to.

## 5 Discussion (skimmed)

- Kani is a bounded model checker. Arrays and loops with large or unbounded size need loop invariants or limits. Unbounded proofs for slices and collections may need VeriFast-like tools.
