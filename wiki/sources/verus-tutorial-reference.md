---
title: Verus Tutorial and Reference
type: source
created: 2026-12-16
updated: 2026-12-16
author: Verus project
date: unknown
source_url: https://verus-lang.github.io/verus/guide/
source_path: raw/verus-tutorial-reference.md
source_id: S303
publisher: Verus project
evidence: docs
edition: live guide, overview page read 2026-12-16 (no version stated)
models: []
as_of:
status:
superseded_by: []
tags: [verus, rust, smt, z3, docs]
---

# Verus Tutorial and Reference

> The overview page of the Verus guide: what Verus proves, how it uses Rust's types and an SMT solver, and what it does not try to do.

## Summary

Verus is a static verifier for Rust. You write specifications (`requires`, `ensures`, `forall`, `exists`) and proofs in Rust syntax. Verus turns the code and specs into verification conditions for the Z3 SMT solver. Verus adds no run-time checks. The overview says the main goal is full functional correctness of low-level systems code. It lists non-goals: all Rust features, verifying the verifier, and verifying the Rust and LLVM compilers.

## Key points

- Specs and proofs live in Rust syntax. The Rust type checker checks them.
- Linear typing and borrowing handle memory and aliasing, so SMT reasoning stays small.
- Verus states three things it does not verify: the verifier itself, the Rust compiler, and the LLVM compiler. These form its trusted base.
- The SMT solver rarely does induction alone; the guide says to write a recursive function whose `ensures` clause is the induction hypothesis.

## Practical takeaways

- Read the non-goals before you rely on a Verus proof. A Verus result covers the Rust code under the solver and compilers it names, not the compiled binary.
- Expect to write helper proofs and lemmas. The guide says harder proofs need effort from both the programmer and the solver.

## Entities

[[verus]], [[aws]], [[microsoft]].

## Concepts

[[rust-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]].

## Notable claims & data

- Docs describe behavior of the live guide with no version number. Re-check against the release you use.
- Only the overview page was captured, not the tutorial or reference chapters.
- Trust base: Z3 and the Verus tool are not proved correct (the guide says it does not intend to verify the verifier).

## Connections

Research paper for the same tool: [[acm-verus-practical-foundation-systems-verification]]. Compared with other Rust tools in [[arxiv-verifying-rust-standard-library]] (Verus is under review as a fifth tool), [[kani-rust-verifier]], and [[arxiv-aeneas-rust-verification-functional-translation]].
