---
title: "A Rust-to-Lean Verification Pipeline with AI Provers: An Experience Report"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Natalia Klaus, Juan Conejero, Palina Tolmach (Runtime Verification, Inc.)
date: 2026-05-28
source_url: https://arxiv.org/abs/2605.30106
source_path: raw/arxiv-rust-lean-verification-pipeline-ai-provers-experience.md
source_id: S352
publisher: arXiv
evidence: preprint
edition: arXiv v2 (2026-07-02); workshop paper at AIMACS, CAV 2026
tags: [rust, lean, aeneas, hax, ai-provers, cryptography, zkvm]
---

# A Rust-to-Lean Verification Pipeline with AI Provers: An Experience Report

> A workshop paper that chains Rust-to-Lean extraction tools, crypto specification libraries, and AI provers to prove properties of Plonky3 and RISC Zero code, and says which proof steps the AI closed.

## Summary

The authors build a four-stage pipeline: extract Rust to Lean 4, write a specification, prove (by hand and with AI provers), and re-check every proof in the Lean kernel. They apply it to eight targets in Plonky3 and RISC Zero. The AI provers are Aristotle (Harmonic) and Aleph (Logical Intelligence). The paper reports that AI closed structural lemmas and simple arithmetic, while humans still did spec design and loop invariants. The data set is small: two Aleph theorems plus informal tries. The authors say so.

## Key points

- Trust boundary: the Lean kernel re-checks all proofs, so an AI prover cannot add an unsound proof (Section 3).
- Aleph proved `arity_respects_max_bound` (PR #1) and `arity_respects_target_distance` (PR #3, merged 2026-02-24). Both bounds held `sorry` before (Section 4).
- AI closed: monad inversion, `if` bounds, enum case splits, linear arithmetic with a named hypothesis, `simp` boilerplate. Humans did: algebraic identities that need Mathlib lemma choice, loop invariants, axioms for external interfaces (Section 5).
- Lean toolchain drift blocked a single project until Aeneas, Hax, ArkLib, CompPoly, and Mathlib agreed on Lean 4.26.0 (Hax work) and 4.28.0 (Aeneas work) (Section 7).
- Aeneas cannot extract generic code with trait bounds, external-crate calls, or `unsafe` code. The workaround is a monomorphic model crate, which the reader must trust is equivalent to the production code (Section 7).

## Practical takeaways

- Pick the property first. A proof of `fold_step` equals `foldNth 2 f β` says nothing about code outside that function.
- Keep an `unsafe` boundary list. The pipeline covers safe Rust only. Pair it with Kani or cargo-anneal for `unsafe` code (see [[rust-verification]]).
- Pin one Lean version across all proof tools in the repo. Record it in the proof README.
- If you use an AI prover, run it in CI on each new `sorry`, as the authors plan. Accept a proof only after the Lean kernel check passes.
- Treat "extract a model" proofs as proofs about the model. Add a differential test between model and production code.

## Entities

[[lean]], [[aeneas]], [[aristotle]], [[harmonic]], [[verus]], [[kani]], [[sel4]].

## Concepts

[[rust-verification]], [[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]], [[verified-cryptography]], [[specification-gap]].

## Notable claims & data

- Aleph reports 99.4% on PutnamBench; Aristotle reports gold-medal-equivalent IMO 2025 performance. These are vendor claims quoted by the authors, not measured in the paper.
- The Lean version numbers (4.26.0, 4.28.0) refer to the authors' pinned toolchains, not to the current Lean release. The 2026 kernel bug fix is not discussed. See [[proof-trust-base]].
- The paper cites an independent analysis that found semantic gaps between Hax output and Rust semantics for some patterns.

## Connections

Extends [[aeneas-charon]] and [[arxiv-aeneas-rust-verification-functional-translation]] with an AI-prover use. Related to [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]] and [[harmonic-aristotle-expands-rust]]. Complements [[arxiv-lessons-learned-so-far-community-effort-verify]] on `unsafe` Rust.
