---
title: Isabelle (site)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Isabelle development team (TU Munich, Cambridge)
date: unknown
source_url: https://isabelle.in.tum.de/
source_path: raw/isabelle.md
source_id: S342
publisher: Isabelle (TU Munich, Cambridge)
evidence: docs
edition: Isabelle2026 (October 2026)
tags: [isabelle, proof-assistant, hol, lcf, sledgehammer, afp]
---

# Isabelle (site)

> The home and overview pages of the Isabelle proof assistant. They state the current release, the hardware needs, and the LCF design that protects its soundness.

## Summary

Isabelle is a proof assistant. Most users work in Isabelle/HOL, a higher-order logic with a structured proof language, Isar. Automation includes Sledgehammer, which calls external provers. The current release is Isabelle2026 (October 2026). It adds cvc5 proof reconstruction and a larger ML heap in 64_32 mode. The overview page says Isabelle uses the LCF approach: all theorems come from a small kernel. Users may add arbitrary ML proof procedures without breaking soundness. The pages give no security analysis and no list of verified software.

## Key points

- Release: Isabelle2026, October 2026. Platforms: Linux, Linux (ARM), Windows, macOS (ARM), macOS (Intel).
- Hardware: 4 GB and 2 cores for small work; 8 GB and 4 cores for medium; 16 to 32 GB and 8 cores for large projects.
- Isabelle2026 lists "minor improvements of kernel integrity", with no detail.
- SMT: improved support, with cvc5 proof reconstruction. Proofs from external solvers are rebuilt inside the kernel, not trusted as such.
- Code generation: SML, OCaml, Haskell, Scala (overview).
- Soundness: LCF approach. Proof procedures written in ML cannot create a theorem the kernel does not accept (overview).
- Library: the Archive of Formal Proofs holds mathematics and software verification work.

## Practical takeaways

- If your team already uses Isabelle, plan hardware from the page: 16 to 32 GB and 8 cores for large proof projects.
- Pin the Isabelle release (for example Isabelle2026) in CI and record it next to each proof claim.
- For a first project, other tools in this wiki (Lean, Rocq, F*, Dafny) have more material on verifying production code. Isabelle's strength on the page is mathematics and language semantics.

## Entities

[[isabelle]]

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- The LCF design claim is the project's own. The pages give no kernel size and no audit.
- The overview page states "Last updated: 2024-02-29". The home page states "Last updated: 2026-10-05". Use the home page for the release.
- This capture did not read the release notes ("cumulative NEWS"), so the list of changes is as the home page summarizes it.

## Connections

- Related to [[sel4-proofs]] and [[sel4-formal-verification-os-kernel]]. The seL4 proofs are written in Isabelle/HOL, per those sources, not per this page.
- Related to [[arxiv-much-can-you-trust-lean-4-hardware]] and [[lean-postmortem-kernel-soundness-bug-14576]], on kernel trust in another prover.
