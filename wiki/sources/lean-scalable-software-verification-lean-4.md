---
title: Scalable Software Verification in Lean 4 (SViL 2026 keynote slides)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Leonardo de Moura
date: 2026-04-20
source_url: https://leodemoura.github.io/static/svil26/
source_path: raw/lean-scalable-software-verification-lean-4.md
source_id: S315
publisher: Leonardo de Moura (AWS, Lean FRO)
evidence: vendor-claim
tags: [lean, formal-verification, symm, grind, trust, slides]
---

# Scalable Software Verification in Lean 4 (SViL 2026 keynote slides)

> Keynote slides that argue the platform, not AI or human time, limits program verification in proof assistants, and that describe the `SymM` framework and the Lean trust layers.

## Summary

De Moura says verification with proof assistants has not scaled, and that the bottleneck is the platform. He uses a small challenge from Andres Erbsen: with default `MetaM`, proving a generated program takes 2073 ms at n=100 and fails before n=700. `SymM` with a new simplifier takes 16 ms at n=100 and stays linear to n=700. The slides then show AI results on Lean (zlib, a ten-agent "Radix" experiment, IMO and Putnam systems). The last third covers trust: AI can exploit any unsoundness, so Lean offers layers of checking (`#print axioms`, `lean4checker`, `comparator` with independent kernels). Signal Shot adds the specs, Charon and Aeneas, and the Rust compiler to the trusted base. These are an AWS and Lean FRO speaker's claims.

## Key points

- Timings on the challenge (goal 10, 50, 100): tactics 88 ms, 665 ms, 2073 ms; kernel 5 ms, 42 ms, 161 ms.
- `SymM` keeps the local context growing only and terms maximally shared. This makes pointer equality a valid cache key.
- `mvcgen` ported to `SymM` is linear to n=1000. Velvet ported to `SymM` beats Dafny on 24 of 27 benchmarks and is competitive on 3 (preliminary).
- zlib: a general-purpose AI converted C zlib to Lean, passed its tests, and proved a round trip theorem with the bound `data.size < 1024 * 1024 * 1024`.
- Radix Experiment: 10 AI agents, one weekend, about 7,400 lines of Lean, 52 theorems, zero `sorry`.
- Trust layers: everyday (`#print axioms`), replay (`lean4checker`), gold standard (`comparator` with independent kernels `nanoda` or the reference kernel).
- Standard axioms: `propext`, `Classical.choice`, `Quot.sound`. `sorryAx` marks incomplete proofs. The Lean compiler is not in the trusted base for proofs.
- Quote on a slide (Terence Tao): reinforcement learning is good at finding backdoors in proof assistants.

## Practical takeaways

- When you accept AI-written Lean proofs, check them outside the AI session: run `#print axioms` on each theorem, replay the build with the Lean toolchain checker (`lake env leanchecker`), and for high stakes use `lake comparator` with a second kernel (see [[lean-comparator]]).
- Pin the statement you care about in a separate file that the AI cannot edit, so a proof of a different statement cannot pass.

## Entities

[[lean-fro]], [[lean]], [[aws]], [[aeneas]], [[google]], [[aristotle]], [[alphaproof-code]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]], [[rust-verification]], [[protocol-verification]]

## Notable claims & data

- Usage figures (April 2026): 242,000+ installs, 8,000+ repositories, Mathlib 200,000+ theorems (the June talk, S314, says 270,000+ formalized theorems and 9,000+ repositories).
- The slides state the Lean compiler is outside the trusted base for proofs. The Lean 4.12 post (S322) says `bv_decide` proofs use `Lean.ofReduceBool`, which does put the compiler in the trusted base for those proofs.

## Connections

Companion to [[lean-theorem-proving-industry-lean]] and the essay [[lean-when-ai-writes-world-s-software-who]]. Trust tools: [[lean-comparator]], [[lean4checker]], [[lean-kernel-arena]], [[lean-validating-lean-proof]]. Kernel bug context: [[lean-postmortem-kernel-soundness-bug-14576]]. Signal Shot: [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]].
