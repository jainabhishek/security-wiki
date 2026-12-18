---
title: Kani
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, rust, model-checking, kani, aws]
---

# Kani

> Kani is AWS's open-source bounded model checker for Rust. It compiles Rust to CBMC and checks undefined behavior, panics, and overflow.

## Overview

You write proof harnesses that look like property-based tests (`#[kani::proof]`). Kani runs the code on symbolic inputs and returns one of three results: proved, counterexample, or out of resources ([[kani-rust-verifier]], `docs`). It does not support concurrency. It ships monthly ([[kani-rust-verifier]]).

## Key facts

- Pipeline: `cargo kani` to a rustc plugin, then a GOTO program, then [[cbmc]] and a SAT or SMT solver. Kani reads MIR because MIR keeps validity invariants and trait objects ([[arxiv-kani-model-checker-rust]], `peer-reviewed`).
- The tool paper is for ASE '26 (Munich, 12 to 16 October 2026). Kani has no version number on its docs page ([[arxiv-kani-model-checker-rust]], [[kani-rust-verifier]]).
- Default checks cover undefined behavior, panics, and resource properties. Valid-value and uninitialized-memory checks are opt-in for solver cost ([[arxiv-kani-model-checker-rust]]).
- In s2n-quic, libfuzzer ran 16,777,216 executions with no failure. Kani found the bug in 20 seconds ([[arxiv-kani-model-checker-rust]]).
- The Rust standard library campaign runs Kani in CI on 16,748 harnesses (69 minutes). Kani verified 11,970 of the 16,748 generated harnesses, and 4,778 failed. The campaign found no new memory-safety vulnerabilities ([[arxiv-kani-model-checker-rust]], [[arxiv-verifying-rust-standard-library]], `peer-reviewed`).
- Only 3.98% of `core` functions and 1.4% of `std` functions had Kani contracts in October 2025 ([[arxiv-lessons-learned-so-far-community-effort-verify]], `preprint`).
- A study of 2,005 CBMC and Kani artifacts found 35 harnesses with specification errors. 34 of them still passed ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], `preprint`).
- Restricting `dyn` call targets cut a Firecracker proof from a 4-hour timeout to 16 minutes ([[cs-verifying-dynamic-trait-objects-rust]], `peer-reviewed`).

## Relationships

- Built on [[cbmc]]. Peers: [[verus]], [[aeneas]]. Used by [[aws]] for Firecracker, s2n-quic, and [[cedar]].
- Concepts: [[rust-verification]], [[memory-safety]], [[formal-verification]].

## Appears in

- [[kani-rust-verifier]], [[arxiv-kani-model-checker-rust]], [[kani-verify-rust-std-lib-repo]], [[arxiv-verifying-rust-standard-library]], [[aws-verify-safety-rust-standard-library]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[cs-verifying-dynamic-trait-objects-rust]]

## Contradictions / open questions

- AWS's launch post counts 57 soundness issues and 20 CVEs in the Rust standard library. The later paper counts 74 soundness bugs and 18 CVEs. The periods differ ([[aws-verify-safety-rust-standard-library]], [[arxiv-lessons-learned-so-far-community-effort-verify]]).
- A passing Kani run covers only the harness, bounds, and models. The study of 2,005 artifacts shows this gap in practice ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]).
