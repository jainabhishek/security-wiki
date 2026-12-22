---
title: "Kani: A Model Checker for Rust"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Rémi Delmas, Zyad Hassan, Qinheping Hu, Rahul Kumar, Felipe R. Monteiro, Thanh Nguyen, Adrián Palacios, Celina Val, Michael Tautschnig, Justus Adam, Daniel Schwartz-Narbonne, Carolyn Zech
date: 2026-07-01
source_url: https://arxiv.org/abs/2607.01504
source_path: raw/arxiv-kani-model-checker-rust.md
source_id: S313
publisher: arXiv; ASE 2026 proceedings (Amazon Web Services and collaborators)
evidence: peer-reviewed
edition: Kani as described for ASE '26 (Munich, 2026-10-12 to 16)
tags: [kani, rust, bounded-model-checking, cbmc, function-contracts, ci, firecracker, s2n-quic, verify-rust-std]
---

# Kani: A Model Checker for Rust

> The tool paper for Kani, AWS's open-source bounded model checker for Rust, with contracts that move proofs from bounded to unbounded and a CI record on real projects.

## Summary

Kani compiles Rust proof harnesses from MIR to CBMC. It checks undefined behavior, panics, and resource properties by default, with no annotations. Function contracts, loop contracts, quantifiers, and stubbing then let teams prove functional correctness. The ACM reference line says the paper appears in ASE '26 proceedings.

The evaluation covers Firecracker, s2n-quic, Cedar, Hifitime, and the Rust standard library campaign. Kani found bugs that tests and fuzzers missed. In Hifitime, contracts gave 153 functional proofs. Kani runs on every change in CI, on the standard library campaign, which has 16,748 harnesses (69 minutes). 16,748 is the total number of harnesses. The companion paper [[arxiv-verifying-rust-standard-library]] reports that 11,970 of them verified and 4,778 failed.

## Key points

- Pipeline: `cargo kani` to `kani-driver` to `kani-compiler` (rustc plugin) to a GOTO program to CBMC and a SAT or SMT solver.
- MIR is used because it keeps validity invariants and trait objects that LLVM IR drops.
- Default checks cover undefined behavior, panics, and resource properties. The valid-value and uninit-memory passes are opt-in because of solver cost.
- s2n-quic `try_fit`: libfuzzer ran 16,777,216 executions with no failure. Kani found the bug in 20 seconds.
- Firecracker: a rate-limiter rounding error (up to 0.01% over budget) and a guest-triggered boot panic in VirtIO code.
- Hifitime: 84 `ensures` and 41 `requires` annotations, done with an AI coding assistant. Three AI-written contracts were wrong, and Kani caught them.
- The paper counts six new bugs in the abstract and eleven in its contributions list. Table 2 lists eleven.
- Limits: no generics, dynamic dispatch, or concurrency support in the specification language. Harnesses without loop contracts give bounded guarantees only.

## Practical takeaways

- Start with `cargo kani` on code that contains `unsafe` or must not panic. Default checks need no annotations.
- Write harnesses as unit tests with `kani::any()` and `kani::assume()`. Add them to CI. Reported CI runtimes run from under 1 minute to about 69 minutes, most under 25 minutes.
- Use `#[cfg_attr(kani, kani::proof)]` with Bolero to run the same harness as a fuzz test and a proof.
- Add function contracts to the central functions. Use `stub_verified` to stop re-checking loops in each caller.
- Stub clocks and other outside inputs with nondeterministic values to check time-dependent code.
- Treat AI-written contracts as drafts. Let the checker find the wrong ones.
- State the scope of each proof: unwinding bounds, stubs, and assumptions. See [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]].

## Entities

[[kani]], [[cbmc]], [[aws]], [[cedar]], [[verus]], [[sel4]]

## Concepts

[[rust-verification]], [[formal-verification]], [[memory-safety]], [[specification-gap]], [[fuzzing]], [[ci-cd-security]], [[ai-assisted-formal-verification]]

## Notable claims & data

- Bug counts differ inside the paper (six in the abstract, eleven in the text and Table 2). Use the Table 2 list for any count.
- The projects self-selected into Kani, which may favor good results. The authors say so.
- Cedar does not use Kani in its normal CI; the Cedar result is a one-time experiment.

## Connections

- [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]: an empirical study of how teams use Kani and CBMC, including specification errors that pass.
- [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]: a different Rust verification route (Aeneas and Lean).
