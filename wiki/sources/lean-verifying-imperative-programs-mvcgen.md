---
title: Verifying Imperative Programs Using `mvcgen` (Lean tutorial)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: unknown
source_url: https://lean-lang.org/doc/tutorials/latest/mvcgen/
source_path: raw/lean-verifying-imperative-programs-mvcgen.md
source_id: S298
publisher: Lean FRO
evidence: docs
edition: Lean tutorials "latest" (needs `Std.Tactic.Do`; Lean version not stated on the page)
models: []
as_of:
status:
superseded_by: []
tags: [lean, mvcgen, hoare-logic, program-verification, tutorial]
---

# Verifying Imperative Programs Using `mvcgen` (Lean tutorial)

> A Lean tutorial on `mvcgen`, the tactic that turns a proof about imperative-style Lean code into small verification conditions.

## Summary

The tutorial shows how to prove properties of Lean programs written with `do` notation, mutable locals, `for` loops, early `return`, state, and exceptions. `mvcgen` computes weakest preconditions and leaves verification conditions (VCs). The user supplies loop invariants. `grind` usually closes the VCs. The tutorial covers Hoare triples `⦃P⦄ prog ⦃Q⦄`, composing specification lemmas with `@[spec]`, monad transformers, exceptions, custom monads, and a proof mode for stateful goals.

## Key points

- Workflow: `Id.of_wp_run_eq`, then `mvcgen invariants ... with grind`.
- The user must write the loop invariant. The tutorial's example: the accumulator equals the sum of the loop prefix.
- Specifications are Hoare triples. They can be lossy on purpose, so proofs stay small and resilient.
- The tutorial says to state non-overflow requirements as ordinary hypotheses.
- `mvcgen` is extensible through the `WP` and `WPMonad` type classes. The tutorial gives Aeneas's `Result` monad as a use case, which links this tutorial to Rust verification.

## Practical takeaways

- For Lean code that you ship, state each function's contract as a Hoare triple and prove it with `mvcgen`. Keep specifications loose where details do not matter.
- Review the invariant and the specification by hand. A proof that passes shows only that the code meets the stated triple (see [[specification-gap]]).
- Pin the Lean toolchain in `lean-toolchain`, because `Std.Tactic.Do` is a newer interface and may change between releases.

## Entities

[[lean]], [[lean-fro]], [[aeneas]].

## Concepts

[[formal-verification]], [[specification-gap]], [[rust-verification]].

## Notable claims & data

- Tutorial content, no measurements. No Lean version number appears on the captured page; record the toolchain used before relying on the syntax.
- The Reference manual front page lists chapters on `grind`, `vcgen`, and `mvcgen` ([[lean-language-reference]]).

## Connections

Part of the Lean docs set: [[lean-language-reference]], [[lean-theorem-proving-lean-4]], [[lean-functional-programming-lean]]. Connects to Aeneas through the `Result` monad: [[aeneas-verification-framework-rust-github-repo]].
