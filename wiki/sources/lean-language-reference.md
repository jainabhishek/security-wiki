---
title: The Lean Language Reference
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: unknown
source_url: https://lean-lang.org/doc/reference/latest/
source_path: raw/lean-language-reference.md
source_id: S297
publisher: Lean FRO
evidence: docs
edition: Lean 4.37.0 (stated on the page)
models: []
as_of:
status:
superseded_by: []
tags: [lean, reference, kernel, tactics]
---

# The Lean Language Reference

> The front page and contents of the official Lean manual for Lean 4.37.0; only this front matter was captured, not the whole manual.

## Summary

The page describes the Lean manual and states that it covers Lean version 4.37.0. It explains the design that matters for trust: a small kernel checks every proof term, and each tactic produces a term for the kernel, so a bug in a tactic cannot make Lean accept a false theorem unless the kernel or the logic is wrong. The table of contents lists 28 chapters, including `grind`, `vcgen`, `mvcgen`, and "External Kernels", plus a section on validating a proof.

## Key points

- Edition: Lean 4.37.0. The manifest note said 4.35.0; the live page says 4.37.0.
- Trust design: minimal kernel plus independent implementations of the core theory.
- Chapters of interest for verification: 16 `grind`, 17 `vcgen`, 18 `mvcgen`, 28 External Kernels, and "Validating a Lean Proof".
- Chapter 8 (Axioms) and chapter 12 (Run-Time Code) are where native evaluation and trust assumptions are defined (not read here).

## Practical takeaways

- Pin the Lean toolchain version in `lean-toolchain` for any proof you rely on, and read the manual for that exact version. Proofs and tactics change between releases.
- Use the "External Kernels" chapter and [[lean-validating-lean-proof]] when you set up proof checking in CI.

## Entities

[[lean]], [[lean-fro]].

## Concepts

[[proof-trust-base]], [[formal-verification]].

## Notable claims & data

- The statement that bugs in tactics "do not threaten the soundness of Lean as a whole" holds only if the kernel is correct. Lean's kernel had a soundness bug in 2026 (fixed after v4.31.0), per the wiki schema. The front page does not mention it. See [[proof-trust-base]].
- Only the front page was captured. No claim here comes from the chapters.

## Connections

Contains the page [[lean-validating-lean-proof]]. Companion tutorials: [[lean-verifying-imperative-programs-mvcgen]], [[lean-theorem-proving-lean-4]], [[lean-functional-programming-lean]]. Overview of the project: [[lean-4-homepage]].
