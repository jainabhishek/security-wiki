---
title: "Lessons Learned So Far From a Community Effort to Verify the Rust Standard Library"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Alex Le Blanc, Patrick Lam
date: 2025-10-01
source_url: https://arxiv.org/abs/2510.01072
source_path: raw/arxiv-lessons-learned-so-far-community-effort-verify.md
source_id: S354
publisher: arXiv (University of Waterloo)
evidence: preprint
edition: arXiv v3 (2025-10-26); work in progress
tags: [rust, unsafe, kani, verifast, flux, standard-library, model-checking]
---

# Lessons Learned So Far From a Community Effort to Verify the Rust Standard Library

> Outside researchers report what the Amazon-led, Rust Foundation-hosted effort to verify the Rust standard library has done so far, which tools it uses, and what blocks progress.

## Summary

The paper counts 27 challenges, 9 solved, with 50 or more contributors. Six of the nine solutions use Kani, two use VeriFast, and one uses randomized testing. Coverage of `unsafe` functions is low: 3.98% in `core` and 1.4% in `std` have Kani contracts. The authors list lessons about specifications (UB can happen before a postcondition runs) and about verification (no single tool fits). They propose a general dataflow API in Kani for caller requirements such as "initialized" or "came from `into_raw`". The state is as of the v3 text, October 2025. It is work in progress.

## Key points

- Over 20 CVEs relate to the standard library; all appear to involve `unsafe` code (Section 1).
- Rewards run from 5,000 to 25,000 USD per challenge; the committee and most reviewers are Amazon staff (Section 2.1).
- Coverage figures: 361 of 9,078 in `core` (3.98%); 10 of 714 in `std` (1.4%). Annotated functions are not necessarily fully verified (Section 2.1).
- Kani is bounded: loops need unrolling bounds or invariants. VeriFast and Flux give unbounded proofs (Section 2.2).
- 67% of `transmute` callers in scope are trivially safe, so no safety condition needs proof (Section 3.2).
- Concurrency: only VeriFast supports it among the approved tools (Section 4.3).

## Practical takeaways

- Count your own `unsafe` blocks. Require a `// SAFETY:` comment with each, as `clippy` can enforce.
- For small, sequential `unsafe` helpers, a Kani proof harness is the cheapest first step (`kani::any()` for inputs, `kani::assume` for preconditions). See [[rust-verification]].
- State safety conditions that cause UB as checks inside the function, not as postconditions.
- Do not claim "verified" for a Kani result without the bounds: unwinding limit, input types, and the properties checked.

## Entities

[[kani]], [[verus]], [[cbmc]], [[aws]], [[sel4]].

## Concepts

[[rust-verification]], [[memory-safety]], [[formal-verification]], [[specification-gap]].

## Notable claims & data

- The CVE count (over 20) comes from the authors and has no list in the paper.
- Reward and review details describe the program in October 2025. The program may have changed since.

## Connections

Describes the effort that [[arxiv-verifying-rust-standard-library]], [[aws-verify-safety-rust-standard-library]], and [[kani-verify-rust-std-lib-repo]] report from the organizers' side. Uses the tool described in [[arxiv-kani-model-checker-rust]] and [[cs-verifying-dynamic-trait-objects-rust]].
