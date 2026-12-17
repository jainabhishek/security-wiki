---
title: Rocq Prover (site)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Rocq team
date: unknown
source_url: https://rocq-prover.org/
source_path: raw/rocq-prover.md
source_id: S343
publisher: Rocq team
evidence: docs
edition: Rocq Prover 9.3.0; Rocq Platform 2026.07.0
tags: [rocq, coq, proof-assistant, kernel, metarocq, compcert, extraction]
---

# Rocq Prover (site)

> The home and about pages of the Rocq Prover, the new name of Coq. They state the trust design: a small kernel, plus a reference checker proved correct in Rocq.

## Summary

Rocq is a proof assistant based on a dependent type theory (the Polymorphic, Cumulative Calculus of Inductive Constructions). A small kernel in OCaml checks all proofs. The MetaRocq project formalizes the core theory in Rocq. A verified reference checker, proved correct and complete against that formalization, can be extracted, so a user can reduce the trusted base to the theory's specification and the user's own specification. Rocq can extract OCaml, Haskell, or Scheme code. Flagship projects named: CompCert, the Verified Software Toolchain, and Mathematical Components. The releases at capture: Rocq 9.3.0 and Platform 2026.07.0.

## Key points

- Latest releases: Rocq Prover 9.3.0, Rocq Platform 2026.07.0, Platform Starter v1.2.0 (home page).
- Kernel: "well-delimited" and written in OCaml. Its theory has over 40 years of research behind it (home page, "Reliability").
- MetaRocq formalizes the core type theory. A verified reference checker can be extracted to shrink the trusted code base (home page).
- Extraction targets: OCaml, Haskell (home page), and Scheme (about page).
- Named projects: CompCert, Verified Software Toolchain, Mathematical Components (Four-Color and Feit-Thompson), Software Foundations.
- License LGPL 2.1; written in OCaml (about page). Over 200 contributors.

## Practical takeaways

- Pin the Rocq release (9.3.0) or the Platform release (2026.07.0) in CI. Record it with each proof claim.
- To keep the trusted base small, run the extracted MetaRocq reference checker on the final proof files, in addition to the normal Rocq kernel. The page says this checker exists; this capture did not test it.
- Remember that extraction, the OCaml compiler, and the specification stay in your trusted base. The home page says the reference checker removes only the kernel from it.

## Entities

[[rocq]], [[sel4]]

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- Claim (home page): "the highest possible guarantees on mechanised artifacts". This is the project's own wording, with no measurement.
- Claim (home page): a verified reference checker, "proven correct and complete", exists. The page gives no link or version for it in the captured text.
- Rocq was formerly Coq (about page). Older sources use the name Coq. Tools in the wiki that cite Coq (AWS-LC proofs, VST) refer to the same prover.

## Connections

- Extends [[princeton-verified-software-toolchain]], the VST project that builds on Rocq.
- Related to [[aws-lc-verification-specs-proofs-aws-libcrypto]], which uses Coq to check Cryptol specs.
- Related to [[arxiv-much-can-you-trust-lean-4-hardware]] and [[lean-comparator]], which discuss trust in a different prover's kernel.
