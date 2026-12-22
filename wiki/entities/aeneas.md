---
title: Aeneas
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, rust, lean, charon, symcrypt]
---

# Aeneas

> Aeneas translates safe Rust into a pure functional model for a proof assistant. Its front end is Charon. Lean is the main back end.

## Overview

Charon turns a Rust crate into an `.llbc` file that holds the compiler's MIR. Aeneas translates that file to F*, Coq, HOL4, or Lean ([[aeneas-verification-framework-rust-github-repo]], `docs`). The ICFP 2022 paper shows that Rust ownership lets the tool drop memory reasoning ([[arxiv-aeneas-rust-verification-functional-translation]], `peer-reviewed`).

## Key facts

- Lean and HOL4 are the most mature back ends. The README says to pin a commit, because updates can break a project ([[aeneas-verification-framework-rust-github-repo]]).
- Limits today: nested-loop `return` and `break`, generics instantiated with `&mut`, unsafe code, concurrency ([[aeneas-verification-framework-rust-github-repo]]).
- Models of external functions are trusted assumptions ([[aeneas-verification-framework-rust-github-repo]]).
- Charon is beta software. Its manual lists a known unsoundness (issue 583) and unsupported features (issue 142) ([[aeneas-charon]], `docs`).
- Microsoft and partners verify 16.7 KLOC of SymCrypt Rust with a 237 KLOC Lean development. Agents wrote about 5.1k theorems. Properties proved: safety, panic-freedom, functional correctness against FIPS 202 and FIPS 203. Leakage resistance is not proved ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], `preprint`).
- The trusted base there includes the Rust compiler, Charon, Aeneas, the Lean kernel, `native_decide` and `bv_decide`, and axioms for standard library functions and CPU intrinsics ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
- Microsoft reports that the proved SHA-3 and ML-KEM code ships in Windows Insider builds ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], `vendor-claim`).
- Signal Shot: Aeneas proofs for PQXDH and SPQR are unfinished ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], `vendor-claim`).
- Toolchain drift blocked one project until Aeneas, Hax, and Mathlib agreed on a Lean version (4.28.0 for the Aeneas side) ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], `preprint`).

## Relationships

- Targets [[lean]], with F* and [[rocq]] back ends. Peers: [[verus]], [[kani]].
- Org: [[microsoft]]. Concepts: [[rust-verification]], [[verified-cryptography]], [[ai-assisted-formal-verification]].

## Appears in

- [[aeneas-charon]], [[aeneas-verification-framework-rust-github-repo]], [[arxiv-aeneas-rust-verification-functional-translation]], [[arxiv-charon-analysis-framework-rust]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]

## Contradictions / open questions

- The 2022 paper covers the F* back end only. Later Lean results rest on later code the paper does not describe ([[arxiv-aeneas-rust-verification-functional-translation]]).
- Microsoft's post gives no proof sizes. The technical report gives them ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
