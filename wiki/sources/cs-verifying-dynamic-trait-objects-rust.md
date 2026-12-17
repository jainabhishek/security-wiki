---
title: "Verifying Dynamic Trait Objects in Rust (ICSE-SEIP 2022)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Alexa VanHattum, Daniel Schwartz-Narbonne, Nathan Chong, Adrian Sampson
date: 2022-05
source_url: https://cs.wellesley.edu/~avh/dyn-trait-icse-seip-2022-preprint.pdf
source_path: raw/cs-verifying-dynamic-trait-objects-rust.md
source_id: S357
publisher: Cornell University and Amazon (ICSE-SEIP 2022; author preprint)
evidence: peer-reviewed
edition: ICSE-SEIP '22; Kani as of early 2022
tags: [kani, rust, cbmc, dynamic-dispatch, firecracker, model-checking]
---

# Verifying Dynamic Trait Objects in Rust (ICSE-SEIP 2022)

> A peer-reviewed paper from AWS and Cornell that explains how the Kani Rust verifier handles `dyn` trait objects, and shows a Firecracker proof that goes from "never finishes" to 16 minutes.

## Summary

Kani translates Rust MIR to CBMC's Goto-C and checks memory safety, overflow, panics, and user assertions for all inputs, within unrolling bounds. Dynamic dispatch through vtables creates many possible function targets, which makes proofs too slow. The authors use Rust's trait information to restrict the targets of each vtable call. On a Firecracker block-device parser this cuts the run from over four hours (timeout, no result) to 16 minutes. The paper is peer-reviewed. The numbers come from the authors' own measurements on their own machines.

## Key points

- `dyn` appears in 37% of the 500 most downloaded crates; 70% link dynamic dispatch in (Section 4.1).
- Kani prefers soundness over completeness: it stops early on unsupported features. It supports sequential Rust only (Section 3.1.1).
- Unwinding assertions make a "success" mean loops were unrolled far enough (Section 1 and 3.1.1).
- Function-pointer restriction: serial device proof 4 min 4 s against 4 min 13 s (about 5%); block-device parser from a 4-hour timeout to 16 min (at least 15x) (Section 4.2).
- Trusted base: MIR-to-Goto-C translation, CBMC, and the SAT or SMT solver. Kani is not itself verified (Section 5).
- Specs are Rust assertions, so rich specs (loop invariants, existentials) are not yet possible (Section 5).

## Practical takeaways

- Write Kani proof harnesses next to unit tests, using `kani::any()` for inputs. The authors found this style fits developer workflows.
- Run Kani in CI when a harness finishes in under about 20 minutes, the range the authors call "suitable for use in continuous integration".
- Avoid `dyn` in the code you want to prove, or expect long proofs. Replace `std::io::Error` in a harness if it drags in many vtable targets.
- When you report a Kani result, state the unwinding bounds, the properties checked, and the Kani and CBMC versions.

## Entities

[[kani]], [[cbmc]], [[aws]].

## Concepts

[[rust-verification]], [[memory-safety]], [[formal-verification]], [[proof-trust-base]].

## Notable claims & data

- The authors say Kani is "the first" symbolic model-checking tool for Rust to support the full range of dynamic trait objects, as of 2022. Other tools may have changed since.
- Firecracker figures: 4 min 4 s against 4 min 13 s; 16 min against a 4-hour timeout; 0.96 GB against 1.02 GB code size.
- This 2022 paper predates the Rust standard library effort in [[arxiv-lessons-learned-so-far-community-effort-verify]].

## Connections

Describes the tool that [[arxiv-kani-model-checker-rust]] and [[kani-rust-verifier]] document. Used by the std-library effort in [[arxiv-verifying-rust-standard-library]]. Compare [[arxiv-lessons-learned-so-far-community-effort-verify]] on bounded checking limits.
