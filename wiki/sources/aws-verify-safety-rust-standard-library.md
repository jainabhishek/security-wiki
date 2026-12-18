---
title: Verify the Safety of the Rust Standard Library
type: source
created: 2026-12-16
updated: 2026-12-16
author: unknown (AWS Open Source Blog)
date: 2024-11-20
source_url: https://aws.amazon.com/blogs/opensource/verify-the-safety-of-the-rust-standard-library/
source_path: raw/aws-verify-safety-rust-standard-library.md
source_id: S289
publisher: AWS Open Source Blog
evidence: vendor-claim
edition: launch announcement, November 2024
models: []
as_of:
status:
superseded_by: []
tags: [rust, unsafe, kani, crowdsourcing, aws]
---

# Verify the Safety of the Rust Standard Library

> AWS announces a contest-style, community effort to verify the Rust standard library, and lists the Rust verification tools that existed at the time.

## Summary

AWS reports the launch of a crowdsourced effort, hosted by the Rust Foundation, to verify memory safety and a subset of undefined behavior (UB) in the Rust standard library. Each challenge has a goal, success criteria, and a financial reward. The effort is tool-agnostic and keeps its artifacts in a fork of the standard library repository. The post gives size figures for the library and lists seven tools: Aeneas, Creusot, Gillian-Rust, Kani, Miri, Prusti, and Verus.

## Key points

- Library size (AWS figures): about 35K functions; about 7.5K unsafe; 3K safe abstractions.
- AWS reports 57 soundness issues and 20 CVEs in three years. The later paper reports 74 soundness bugs and 18 CVEs (see Connections).
- Four reasons verification is hard: no specification, no existing verification mechanism, large size, unknowns of scalable verification.
- Aim: several tools, used continuously in CI. AWS works with the Rust language team on function and loop contracts.

## Practical takeaways

- When you pick a Rust verification tool, expect to combine tools: Kani for bounded checks, Miri for run-time UB checks, a deductive tool for unbounded proofs. This post lists each tool's role in one line.
- Treat `unsafe` code as a review hot spot in your own crates, since the standard library itself has had 57 soundness issues by AWS's count.

## Entities

[[aws]], [[kani]], [[verus]], [[aeneas]].

## Concepts

[[rust-verification]], [[memory-safety]], [[formal-verification]].

## Notable claims & data

- Figures are AWS's own (`vendor-claim`) at announcement time. The follow-up paper gives updated, scoped counts.
- No results appear here; this is a call to action.

## Connections

Extended by [[arxiv-verifying-rust-standard-library]] (results through March 2026). Tool pages in this batch: [[kani-rust-verifier]], [[acm-verus-practical-foundation-systems-verification]], [[arxiv-aeneas-rust-verification-functional-translation]].
