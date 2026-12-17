---
title: lean4checker
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: undated
source_url: https://github.com/leanprover/lean4checker
source_path: raw/lean4checker.md
source_id: S331
publisher: Lean FRO (GitHub, archived 2026-03-25)
evidence: docs
edition: Built into Lean from v4.28.0 as `leanchecker`
tags: [lean, lean4checker, leanchecker, proof-checking, olean]
---

# lean4checker

> The README of the tool that replays a compiled Lean module through the kernel to catch environment tampering. It is now built into Lean as `leanchecker`.

## Summary

`lean4checker` rechecks `.olean` files by replaying each declaration through the Lean kernel. The README says it is not an external verifier because it uses the Lean kernel itself. Its purpose is to detect "environment hacking": metaprogramming that builds an inconsistent `Environment`. A `--fresh` flag replays all constants into a fresh environment, single-threaded and slower. The repository is archived. Starting with Lean v4.28.0 the tool ships with every toolchain as `leanchecker`, run as `lake env leanchecker`.

## Key points

- Commands: `lake env leanchecker`; `lake env leanchecker Mathlib.Data.Nat.Basic`; `lake env leanchecker --fresh Mathlib`.
- Old form: `lake exe lean4checker <module>`.
- It catches meta-programs that bypass the kernel, but it shares the kernel's correctness assumption.

## Practical takeaways

- Add `lake env leanchecker` to the CI job that builds your Lean proofs, in addition to a normal build. Use Lean v4.28.0 or later.

## Entities

[[lean]], [[lean-fro]]

## Concepts

[[proof-trust-base]], [[formal-verification]], [[ci-cd-security]]

## Notable claims & data

- Not an independent check: a kernel bug would pass here too. The 2026 Lean kernel bug (fixed after v4.31.0) shows why independent kernels matter.

## Connections

Next layer up: [[lean-comparator]]. Independent kernels: [[lean-kernel-arena]]. Official guide: [[lean-validating-lean-proof]]. Slides that place it in the trust stack: [[lean-scalable-software-verification-lean-4]].
