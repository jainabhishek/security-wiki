# Kani: A Model Checker for Rust — Delmas et al. (raw capture)

> Source: https://arxiv.org/abs/2607.01504 (full text read from https://arxiv.org/pdf/2607.01504; sections 1, 3, 5 and 7 read in full; section 2 examples and 4 specification-language detail skimmed)
> Publisher: arXiv; ACM reference line "Proceedings of 39th IEEE/ACM International Conference on Automated Software Engineering (ASE '26), Munich, 12 to 16 October 2026"; authors Rémi Delmas, Zyad Hassan, Qinheping Hu, Rahul Kumar, Felipe R. Monteiro, Thanh Nguyen, Adrián Palacios, Celina Val, Michael Tautschnig (Amazon Web Services; Queen Mary University of London), Justus Adam (Brown), Daniel Schwartz-Narbonne (Datadog), Carolyn Zech (MIT) · Date: 2026-07-01
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase.

## Abstract

Rust's ownership types prevent memory errors in safe code, but three kinds of property remain open: soundness of `unsafe` operations, functional correctness, and absence of runtime panics. Kani is an open-source model checker for Rust. It compiles proof harnesses from Rust's MIR into CBMC's bit-precise engine and checks a broad set of safety properties without annotations. A specification language (function contracts, loop contracts, quantifiers, function stubbing) extends checking from bounded to unbounded. Case studies on industrial Rust projects show contracts raising verification from panic-freedom to functional correctness, finding six previously unknown bugs (abstract) and, in the contributions list, eleven bugs missed by testing and fuzzing. Kani runs in production CI, with over 16,000 harnesses verified per code change in the Rust standard library verification campaign.

## 1. Introduction

- Gap: deductive tools (Prusti, Creusot, Verus) prove rich properties but need heavy proof engineering. Dynamic tools like Miri detect undefined behavior but cannot prove its absence. Bounded model checking offers an automated entry point: harnesses look like unit tests, and properties hold over all inputs within a bound. The bound limits guarantees.
- Kani extends the code-level model checking method (Chong et al., used with CBMC on C code at AWS) to Rust. It checks default safety properties with no annotation, then moves to unbounded proofs as contracts are added.
- Used in CI at: Firecracker (VMM behind AWS Lambda and Fargate), s2n-quic, Hifitime (aerospace time library), and the Rust standard library campaign (over 16,000 harnesses per change).

## 3. Architecture

- `cargo kani` runs `kani-driver`, which calls `kani-compiler`, a `rustc` plugin hooked after MIR generation. Kani applies MIR-to-MIR passes (reachability, contract and loop-contract instrumentation, stubbing, safety-check insertion), lowers MIR to a GOTO program, and runs `goto-instrument` (Dynamic Frame Condition Checking for contracts) and CBMC.
- Why MIR, not LLVM IR: MIR keeps monomorphized types, enum layouts, and validity invariants (a `bool` is 0 or 1, a `char` is a valid Unicode scalar), and keeps trait objects and closures that LLVM erases.
- Kani API calls (`kani::any()`, `kani::assume()`, `kani::assert()`, `forall!`, `exists!`) become CBMC nondeterministic values, assumptions, assertions, and quantifiers.
- Solvers: MiniSat (default), Kissat, CaDiCaL (SAT); Z3, cvc5, Bitwuzla (SMT).
- Default properties, no annotation: absence of undefined behavior (invalid or dangling pointers, misaligned casts, invalid enum discriminants), absence of panics (overflow, division by zero, bad shifts, out-of-bounds indexing, `unwrap()` on `None`), resource properties (float-to-integer cast finiteness). Two opt-in passes for deeper checks: valid-value pass and uninit-memory pass (shadow memory); opt-in because of solver cost.

## 5. Evaluation

- Table 1 (projects using Kani in CI): Firecracker 34 harnesses, 21 min, contracts yes; s2n-quic 102, 23 min; Hifitime 153, 42 min, contracts yes; verify-rust-std 16,748, 69 min, contracts yes; zerocopy 10, 3 min; lading 22, 2 min; x86_64 6, under 1 min; rust-sel4 1, 4 min.
- RQ-I bugs missed by testing and fuzzing (Table 2): s2n-quic (`try_fit` assertion; packet-number decode overflow), Firecracker (rate limiter rounding; VirtIO panic from a guest), Cedar (`contains_at_least_two` string slicing across a character boundary), Hifitime (six bugs, for example `normalize()` sign overflow, `i64::MIN.abs()` panic, Epoch and Duration Eq/Ord inconsistencies). Paper's answer: eleven bugs across four codebases.
  - s2n-quic `try_fit`: libfuzzer ran over ten minutes (16,777,216 executions) with no failure. Kani found the failing assertion in 20 seconds, near the one-byte to two-byte integer encoding boundary.
  - Firecracker rate limiter: Kani with a nondeterministic stub for `libc::clock_gettime` found a rounding error that lets a guest exceed its I/O budget by up to 0.01% under adversarial timing. VirtIO: with nondeterministic guest memory, Kani found that a guest can make Firecracker panic on boot by placing a queue start address in the MMIO gap.
  - Cedar already used differential testing against a formal reference model; the bug survived. The fix was merged.
- RQ-II Hifitime case study: Phase I had 11 panic-freedom harnesses (2022 to 2023) that found 8 bug categories in one pull request, in a library with 78 existing tests. By 2024: 168 harnesses; of 158 auto-generated harnesses, 57 timed out at the 60-second CI budget, because the `normalize()` loop was re-verified in every caller. Phase II (done with an AI coding assistant): `ensures` postconditions on 84 functions, `requires` preconditions on 41, 12 panic-freedom harnesses converted to `proof_for_contract`, and `stub_verified` to reuse the `normalize()` contract. Result: 153 functional proofs.
- RQ-III CI: runtimes from under 1 minute to about 69 minutes, most under 25 minutes. The standard library campaign verifies 16,748 harnesses with 3.97 times speedup from parallelization and caching. Bolero lets one harness run as a fuzz test and a Kani proof with `#[cfg_attr(kani, kani::proof)]`.
- Threats: projects self-selected into Kani; three AI-generated contracts needed correction (all caught by Kani, not human review); harnesses without loop contracts give bounded guarantees only; no support for generics (checked per monomorphization), dynamic trait dispatch, or concurrency.

## 7. Conclusion

- Kani finds bugs that testing and fuzzing miss, upgrades panic-freedom to unbounded functional correctness with contracts, and runs sustainably in CI. Available as `cargo kani`.
