---
title: "How We Built Cedar: A Verification-Guided Approach"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Craig Disselkoen, Aaron Eline, Shaobo He, Kyle Headley, Michael Hicks, Kesha Hietala, John Kastner, Anwar Mamat, Matt McCutchen, Neha Rungta, Bhakti Shah, Emina Torlak, Andrew Wells
date: 2024-07-01
source_url: https://arxiv.org/abs/2407.01688
source_path: raw/arxiv-built-cedar-verification-guided-approach.md
source_id: S291
publisher: arXiv; FSE Companion '24 (ACM)
evidence: peer-reviewed
edition: Cedar as of mid-2024
models: []
as_of:
status:
superseded_by: []
tags: [cedar, lean, differential-testing, fuzzing, authorization, aws]
---

# How We Built Cedar: A Verification-Guided Approach

> AWS authors describe verification-guided development: prove a Lean model, then check the Rust production code against the model with differential and property-based random testing.

## Summary

The paper explains how AWS built Cedar, an open-source authorization policy language. The team writes a small executable model in Lean and proves properties about it. It then keeps the production Rust code separate and uses differential random testing (DRT) to check that the Rust code and the model agree on millions of random inputs. Property-based testing (PBT) covers parts with no model, such as the parser. The authors reject two alternatives: shipping code generated from Lean, and proving the Rust code directly.

## Key points

- Proofs: forbid trumps permit; default deny; explicit allow; order independence; sound slicing; validation soundness; termination.
- Size (lines of code): Lean model 1,673; Lean proofs 5,714; Rust production 15,693. Proof-to-model ratio about 3.4 : 1. Proof checking takes about 3 minutes.
- Bugs: 4 found while writing proofs (validator), 21 found by DRT and PBT.
- DRT runs daily on Amazon ECS: 4 vCPUs, 8 GB memory, 6 hours per target, using `cargo-fuzz`.
- Testing missed the non-termination bug, which only the termination proof exposed.

## Practical takeaways

- For a security-critical component such as an authorization engine, keep a small, readable reference model and diff the production code against it with a differential fuzzer. This works without proof tools.
- Use a coverage-guided fuzzer (`cargo-fuzz` for Rust) with type-directed input generators. Check generator quality: the authors found 35.5% of generated conditions were trivial literals.
- Save a minimized fuzz corpus per release and replay it in CI as integration tests.
- Run long fuzz jobs on a schedule (the authors use 6 hours per target per day), not only on pull requests.

## Entities

[[aws]], [[cedar]], [[lean]], [[kani]], [[verus]], [[aeneas]].

## Concepts

[[formal-verification]], [[fuzzing]], [[specification-gap]], [[secure-by-design]].

## Notable claims & data

- Scope of the proofs: they hold for the Lean model of the evaluator, authorizer, and validator. They do not cover the Rust code. DRT gives test evidence that the two match, not proof. The parser has no model.
- The authors state that Cedar's Rust code is the part shipped, so the model-to-code link is statistical (random testing), not mathematical.
- Written in 2024; the authors say the tradeoff against proving Rust directly may change as Rust tools improve (see [[arxiv-verifying-rust-standard-library]] and [[arxiv-aeneas-rust-verification-functional-translation]]).

## Connections

Extends [[lean-powers-secure-software-aws-cedar-s]] (the Lean FRO case study of Cedar). Related: [[aws-formally-verified-cloud-scale-authorization]] (Dafny proofs for AWS authorization) and [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]] (the opposite choice: verify the Rust code directly).
