---
title: "Aeneas: Rust Verification by Functional Translation"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Son Ho, Jonathan Protzenko
date: 2022-06-14
source_url: https://arxiv.org/abs/2206.07185
source_path: raw/arxiv-aeneas-rust-verification-functional-translation.md
source_id: S293
publisher: arXiv; ICFP 2022
evidence: peer-reviewed
edition: arXiv v2 (September 2022), F* backend
models: []
as_of:
status:
superseded_by: []
tags: [rust, aeneas, verification, borrow-checker, fstar]
---

# Aeneas: Rust Verification by Functional Translation

> The ICFP 2022 paper that introduces Aeneas: it turns safe Rust into pure functional code so a prover can reason about values instead of memory.

## Summary

Ho and Protzenko show that Rust's ownership rules let a tool translate safe Rust into a pure functional program. The translation covers shared, mutable, two-phase, and re-borrows. A new device, backward functions, models the end of a borrow. The prover then reasons about functional behavior only. The paper's backend is F* (Coq was planned). Later Aeneas work adds Lean, and Microsoft uses it for SymCrypt (see Connections). The paper excludes `unsafe` code, interior mutability, and concurrency.

## Key points

- Core idea: Rust references mostly serve performance or layout, so safe Rust has a pure functional equivalent.
- No annotation language is added to the Rust code. Proofs are separate lemmas ("extrinsic" proofs).
- Case study: a resizing hash table proved to behave like a map, in 4 person-days for a 201-line implementation. Authors call it the first verified Rust hash table.
- Implementation size: Rust about 10,000 lines and OCaml about 14,000 lines (introduction); Aeneas itself 13.5k lines (section 5).
- The semantic borrow check accepts a program that the Rust borrow checker of 2022 rejected.

## Practical takeaways

None directly: this is a research paper on a 2022 tool. For a team that writes safe Rust and wants proofs of functional correctness, it explains why Aeneas can verify code as written. See [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]] for a 2026 production use.

## Entities

[[aeneas]], [[lean]], [[fstar-and-hacl-star]], [[microsoft]].

## Concepts

[[rust-verification]], [[formal-verification]], [[memory-safety]], [[proof-trust-base]].

## Notable claims & data

- Scope: this version proves properties of the translated pure program. The translator and the Rust compiler front end (Charon) are trusted. The paper adds run-time invariant checks to the translator to raise trust.
- The 4-person-day figure and the comparisons with VST (3 days), CFML (a week), and Low* (several weeks) are the authors' own estimates of other tools' effort; other tool authors gave them.
- Termination is the user's job: Aeneas emits a `decreases` annotation that refers to a lemma the user writes.
- Limits: no `unsafe`, no interior mutability, no concurrency.

## Connections

Used by [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]. Compared with Kani and Verus in [[aws-verify-safety-rust-standard-library]] and [[arxiv-verifying-rust-standard-library]]. Project site: [[aeneas-verification-framework-rust-github-repo]]. Cedar's authors chose not to use Aeneas in 2024: [[arxiv-built-cedar-verification-guided-approach]].
