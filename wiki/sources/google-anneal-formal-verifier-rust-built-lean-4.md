---
title: "Anneal: formal verifier for Rust (including unsafe) built on Lean 4"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google (google/anneal contributors)
date: unknown
source_url: https://github.com/google/anneal
source_path: raw/google-anneal-formal-verifier-rust-built-lean-4.md
source_id: S302
publisher: Google
evidence: docs
edition: live README, alpha (Lean v4.35.0+ for external-kernel replay)
models: []
as_of:
status:
superseded_by: []
tags: [anneal, rust, lean, unsafe, trusted-computing-base]
---

# Anneal: formal verifier for Rust (including unsafe) built on Lean 4

> The README of Google's alpha-stage Rust verifier, which states its trust model, its current limits, and the checks that guard its trusted base.

## Summary

Anneal checks Rust programs, including `unsafe` code, against specifications and proofs written in Lean 4. It writes a receipt that lists what is proved, what is assumed, and what is not correct. The README warns that Anneal is alpha software and "not yet a trustworthy oracle" for correctness, although useful for finding bugs. Its trust model keeps a small trusted computing base (TCB) in `trusted/` and relies on the Lean kernel to reject false proofs.

## Key points

- Command: `cargo anneal verify` plays the role of `cargo check` for specifications.
- Guarantee (conditional): if the TCB audit log is correct, assumptions hold, and Anneal reports no errors in an uncompromised environment, the code is UB-free and meets its stated specifications.
- Unchecked boundary: FFI and inline assembly must be axiomatized.
- The TCB has four parts: MIR capture, boundary and specification auditing, receipt integrity, and a mechanized MIR semantics.
- Semantics checks: refinement proofs against `lean-miri` (only Profile v1, pointer-free scalars, is universally proved) and `MiniRust`; differential tests against `rustc` and Miri.
- Proof replay on independent kernels (`nanoda`, `con-ron`) exists for Lean `v4.35.0+`, as an opt-in flag.
- Lean elaboration runs in an OS sandbox (`bwrap` or Landlock plus seccomp) on Linux.

## Practical takeaways

- Do not use Anneal's output as proof of correctness for production code yet. The README itself says it is alpha. Use it to find bugs.
- If you try it, read the receipt and the TCB audit log, not only the pass or fail result.
- A pattern worth copying: run proof replay on a second, independent checker, as Anneal does with `nanoda` and `con-ron`.

## Entities

[[google]], [[lean]], [[verus]], [[kani]].

## Concepts

[[rust-verification]], [[proof-trust-base]], [[specification-gap]], [[formal-verification]], [[agent-sandboxing]].

## Notable claims & data

- All statements are Google's own README claims (`docs`), with no outside evaluation read here. The README gives the project size (1,213 commits) but no results on real code.
- Scope: specifications live out-of-line in Lean today. Inline Rust syntax is future work.
- The README also uses an AI-agent red-teaming harness to test the TCB, and ships agent skills for spec writing and proof scaling.

## Connections

Compare other Rust tools: [[kani-rust-verifier]], [[acm-verus-practical-foundation-systems-verification]], [[aeneas-verification-framework-rust-github-repo]]. The multi-kernel replay idea relates to [[lean-validating-lean-proof]].
