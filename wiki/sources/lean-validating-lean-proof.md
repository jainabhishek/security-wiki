---
title: Validating a Lean Proof (Lean Language Reference)
type: source
created: 2026-12-16
updated: 2026-12-22
author: Lean FRO
date: unknown
source_url: https://lean-lang.org/doc/reference/latest/ValidatingProofs/
source_path: raw/lean-validating-lean-proof.md
source_id: S295
publisher: Lean FRO
evidence: docs
edition: Lean Language Reference "latest"; the page links to the 4.37.0 reference; the page says the `Lean.trustCompiler` machinery was removed in Lean 4.35.0
models: []
as_of:
status:
superseded_by: []
tags: [lean, proof-checking, trust, comparator, lean4checker]
---

# Validating a Lean Proof (Lean Language Reference)

> The Lean manual's own list of checks, in rising strength, for deciding whether to trust a Lean proof, with what each check does and does not guard against.

## Summary

The page separates honest proof attempts from malicious ones. It names un-reviewed AI-generated proofs as a case that needs the malicious-case checks. It gives four levels: the editor's blue double check marks; `#print axioms`; `lean4checker --fresh`; and the `comparator` tool run with `--paranoid`, which uses several independent kernels and a sandboxed build. It states which assumptions remain after the strongest check. It also explains native evaluation (`Lean.trustCompiler`) and says Lean removed that axiom in version 4.35.0.

## Key points

- Level 1 (blue marks, or `lake build Module`): guards against incomplete proofs and honest tool bugs. It still passes when a dependency uses `sorry`.
- Level 2 (`#print axioms thmName`): expected axioms are `propext`, `Classical.choice`, `Quot.sound`. `sorryAx`, a `_native` axiom, or any custom axiom needs scrutiny.
- Level 3 (`lean4checker --fresh`): replays `.olean` declarations through the kernel. It does not validate the file format, so crafted files can fool it. The page advises it in CI (`lean-action` with `lean4checker: true`).
- Level 4 (`lake comparator --paranoid`): compares a trusted challenge file (statements with `sorry` proofs) against a submitted solution, using several kernels: the official kernel, `con-leche`, `con-ron`, `lean4lean`, `nanoda`.
- Remaining assumptions after level 4: Lean's logic is sound; the `comparator` plumbing and sandbox are correct; no bug hits all checkers at once; the challenge statement is correct.
- Lean cannot say whether a theorem statement is the intended one.

## Practical takeaways

- Add `lean4checker --fresh` to CI for any Lean proof you rely on. From Lean v4.28.0 the tool ships as `leanchecker` ([[lean4checker]]). Use the `lean-action` GitHub Action with `lean4checker: true`.
- After each proof, run `#print axioms` and fail the build on `sorryAx` or on any axiom outside `propext`, `Classical.choice`, `Quot.sound` unless you reviewed it.
- For proofs from an outside party or an AI agent, write the challenge file yourself in a trusted environment and judge the submission with `lake comparator --paranoid`.
- Avoid `decide +native` if you need external checkers to accept the proof.
- Read the theorem statement and its definitions yourself. No tool checks that they mean what you intend.

## Entities

[[lean]], [[lean-fro]].

## Concepts

[[proof-trust-base]], [[specification-gap]], [[formal-verification]], [[ai-assisted-formal-verification]].

## Notable claims & data

- Edition: the page text is undated. It refers to the 4.37.0 reference, Lean 4.28.0, 4.29.0, and 4.35.0. The wiki rule requires a Lean claim to name the version and checker: use "Lean reference page for 4.37.0, checkers `lean4checker` and `comparator`".
- The page lists "un-reviewed AI-generated proofs and programs" as malicious for checking purposes. This supports the checking requirement for AI-written proofs.
- This page does not mention the 2026 Lean kernel bug. See [[proof-trust-base]] for it. The multi-kernel design on this page is the manual's answer to kernel bugs in general.

## Connections

Supports [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]] (agents write proofs; Lean validates them) and [[google-anneal-formal-verifier-rust-built-lean-4]] (replay on independent kernels). Part of the Lean docs set with [[lean-language-reference]], [[lean-4-homepage]].
