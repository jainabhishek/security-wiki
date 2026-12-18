---
title: "Lean Powers Secure Software at AWS: Cedar's Journey with Verified Development"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO (features Emina Torlak and Kesha Hietala)
date: unknown
source_url: https://lean-lang.org/use-cases/cedar/
source_path: raw/lean-powers-secure-software-aws-cedar-s.md
source_id: S292
publisher: Lean FRO
evidence: vendor-claim
edition:
models: []
as_of:
status:
superseded_by: []
tags: [lean, cedar, aws, differential-testing]
---

# Lean Powers Secure Software at AWS: Cedar's Journey with Verified Development

> A short Lean FRO use-case page that summarizes how AWS uses Lean models and proofs to build the Cedar authorization language.

## Summary

The Lean FRO reports that the AWS Cedar team uses Lean to model and prove properties of Cedar's evaluator, authorizer, and validator. The Lean models are about 10 times smaller than the production Rust code. Differential testing on millions of random inputs checks that the Rust code matches the model. The page says no Cedar version ships unless its model, proofs, and differential tests are current. The page is undated; the manifest dates it to 2024.

## Key points

- Three Cedar components are modeled: evaluator, authorizer, validator.
- The page reports 5 microseconds per test case for Lean and 7 for Rust. The peer-reviewed paper reports medians of 6 and 10 (see Connections).
- The release rule ties each Cedar version to a current model, current proofs, and current differential tests.
- The page says Lean's small proof-checking kernel keeps the trusted base small.

## Practical takeaways

- Tie your release gate to the checks you rely on, as Cedar does: a release does not ship if the model, proofs, or differential tests are out of date. Add the same rule to your CI release job for any component that has a reference model.

## Entities

[[lean-fro]], [[lean]], [[aws]], [[cedar]].

## Concepts

[[formal-verification]], [[proof-trust-base]], [[fuzzing]].

## Notable claims & data

- Vendor description (`vendor-claim`); the primary evidence is the paper in [[arxiv-built-cedar-verification-guided-approach]].
- The claim "developers only need to trust Lean's minimal proof-checking kernel, not the entire toolchain" is limited: the Rust production code is trusted through testing only, and the 2026 Lean kernel bug shows the kernel is not beyond question (see [[proof-trust-base]] and [[lean-validating-lean-proof]]).
- Timing figures differ from the paper (5 and 7 microseconds here; medians of 6 and 10 in the paper). Likely different test runs; neither source explains the gap.

## Connections

Summarizes [[arxiv-built-cedar-verification-guided-approach]]. Related: [[lean-4-homepage]], [[aws-amazon-investing-lean-focused-research-organization]].
