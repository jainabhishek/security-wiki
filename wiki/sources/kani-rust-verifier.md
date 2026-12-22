---
title: The Kani Rust Verifier (docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Kani project
date: unknown
source_url: https://model-checking.github.io/kani/
source_path: raw/kani-rust-verifier.md
source_id: S304
publisher: AWS / model-checking project
evidence: docs
edition: live docs, "Getting started" page read 2026-12-16 (monthly releases; no version stated)
models: []
as_of:
status:
superseded_by: []
tags: [kani, rust, model-checking, unsafe, cbmc]
---

# The Kani Rust Verifier (docs)

> The "Getting started" page of the Kani manual: what Kani checks, how it reports results, and its release rhythm.

## Summary

Kani is an open-source model checker for Rust. It checks for undefined behavior (useful for `unsafe` code), panics, arithmetic overflow, and user assertions or function contracts. You write proof harnesses that look like property-based tests. Kani reports one of three outcomes: it proves the property, it gives a counterexample, or it runs out of resources. It supports many Rust features but not concurrency. It ships monthly and syncs with a recent Rust nightly.

## Key points

- Three outcomes: proved, disproved with a counterexample, or out of resources.
- Checks: undefined behavior, panics, overflow, assertions, function contracts.
- A harness (`#[kani::proof]`) runs the code on symbolic inputs.
- Limits: not all Rust features; concurrency is named as unsupported.

## Practical takeaways

- Add Kani harnesses for functions that contain `unsafe` code or parse untrusted input. Run them in CI on each pull request.
- Treat "out of resources" as "not proved", not as a pass.
- Pin the Kani version in CI, since Kani releases monthly and tracks Rust nightlies.

## Entities

[[kani]], [[cbmc]], [[aws]].

## Concepts

[[rust-verification]], [[memory-safety]], [[formal-verification]], [[static-analysis]].

## Notable claims & data

- Docs statements only; no benchmark numbers on this page. The scale evidence for Kani is in [[arxiv-verifying-rust-standard-library]] (11,970 verified harnesses, with named limits).
- The page does not mention bounded loop unwinding or the CBMC back end. [[cbmc-bounded-model-checking-software]] and the paper do.

## Connections

Used in [[arxiv-verifying-rust-standard-library]] and introduced in [[aws-verify-safety-rust-standard-library]]. Built on [[cbmc-bounded-model-checking-software]]. Compare [[verus-tutorial-reference]].
