---
title: Lean comparator (trusted judge for Lean proofs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: undated
source_url: https://github.com/leanprover/comparator
source_path: raw/lean-comparator.md
source_id: S330
publisher: Lean FRO (GitHub, archived 2026-10-20)
evidence: docs
edition: Merged into Lean v4.35.0 as `lake comparator`
tags: [lean, comparator, proof-checking, sandbox, landrun, trust]
---

# Lean comparator (trusted judge for Lean proofs)

> The README of the Lean FRO tool that checks a claimed Lean proof against a trusted challenge file, in a sandbox, with optional independent kernels. It is now deprecated.

## Summary

A challenger writes `Challenge.lean` with a theorem marked `sorry`. A solver supplies `Solution.lean`. Comparator builds both in a `landrun` sandbox, exports them with `lean4export`, compares the theorem statements, checks that the solution uses only `permitted_axioms`, and replays the solution through the Lean kernel and optional external kernels such as `nanoda`. If it succeeds, the solution proves the same statement with no extra axioms and is kernel-accepted. The README lists assumptions: trusted imports, a clean build environment, a correct sandbox, a correct kernel (or at least one correct of several), and no privileged user. Since Lean v4.35.0 the function lives in core as `lake comparator` and `lake check`.

## Key points

- Config keys: `challenge_module`, `solution_module`, `theorem_names`, `permitted_axioms`, `definition_names`, `external_kernels`.
- Policy: do not load `.olean` files, because they are memory-mapped and dereferenced and are a possible attack path.
- Definition holes can be gamed (for example defining the answer as the conjecture), so they need an extra verifier, possibly a human.
- The `systemd-run` wrapper guards against a `landrun` vulnerability the README says Linux 7.1 will fix.
- Built with feedback from the AIMO team, to give trustworthy evaluation of LLM-written Lean proofs.
- The repository was archived on 2026-10-20. Migrate to `lake comparator` and `lake check`.

## Practical takeaways

- When an AI or a contractor hands you a Lean proof, run it through `lake comparator` (Lean v4.35.0 or later): keep your own statement file, list permitted axioms, build in a sandbox on a clean machine, and use a second kernel for high-stakes claims.
- Do not build the untrusted `Solution` before the check on the same machine.

## Entities

[[lean]], [[lean-fro]]

## Concepts

[[proof-trust-base]], [[specification-gap]], [[ai-assisted-formal-verification]], [[agent-sandboxing]]

## Notable claims & data

- Edition: this page describes the standalone tool; the maintained version is `lake comparator` in Lean v4.35.0 or later. The Lean kernel soundness bug of 2026 (fixed after v4.31.0) is why the kernel assumption matters.

## Connections

Part of the trust stack in [[lean-scalable-software-verification-lean-4]]. Siblings: [[lean4checker]], [[lean-kernel-arena]]. Official guide: [[lean-validating-lean-proof]]. Kernel bug: [[lean-postmortem-kernel-soundness-bug-14576]], [[oss-security-lean-4-kernel-soundness-bug]].
