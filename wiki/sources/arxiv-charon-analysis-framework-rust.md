---
title: Charon: An Analysis Framework for Rust
type: source
created: 2026-12-16
updated: 2026-12-16
author: Son Ho, Guillaume Boisseau, Lucas Franceschino, Yoann Prak, Aymeric Fromherz, Jonathan Protzenko
date: 2024-10-23
source_url: https://arxiv.org/abs/2410.18042
source_path: raw/arxiv-charon-analysis-framework-rust.md
source_id: S321
publisher: arXiv 2410.18042 (cs.PL), v3 2025-05-30
evidence: preprint
edition: arXiv v3 (marked DRAFT)
tags: [charon, aeneas, rust, mir, static-analysis, crypto]
---

# Charon: An Analysis Framework for Rust

> An arXiv paper that describes Charon, the layer that turns `rustc` output into a clean AST for tools such as Aeneas, Eurydice, and a constant-time taint checker.

## Summary

Rust analysis tools each re-implement the same plumbing to read `rustc` and Cargo output. Charon does it once. It reads MIR and builds two views: ULLBC (a control-flow graph) and LLBC (a structured AST with loops and branches). It hides compiler detail and attaches type and trait information. It is 18 kLoC plus a 9 kLoC front end and took 2 person-years. Case studies: a one-day port of the Rudra memory-safety analyzer, a taint analysis for constant-time violations on 88k lines of crypto code, Aeneas, and the Eurydice Rust-to-C compiler. The taint analysis found no violations in the three tested libraries and re-found the KyberSlash timing attack in an older ML-KEM.

## Key points

- Rust security context: 137 RUSTSEC advisories against crates were filed between 2024-01-01 and 2025-01-01.
- Unsupported features: `dyn Trait`, generic associated types, trait aliases, `async`, and `impl` in return types. Unsupported declarations are marked missing and the rest is still translated.
- Rudra port: 6 popular crates re-analyzed, previous vulnerabilities re-found. Some old crates no longer compile because they had no lock files.
- Constant-time taint analysis ran on RustCrypto, a safe-Rust port of HACL*, and the libcrux ML-KEM code.
- Third parties: Kani added a ULLBC backend; RaRust uses Charon.

## Practical takeaways

If you want custom Rust checks (for example a project-specific taint or `unsafe` pattern checker), build on Charon's LLBC instead of calling `rustc` internals. Commit `Cargo.lock` so old versions of your code still build for re-analysis.

## Entities

[[aeneas]], [[kani]], [[microsoft]], [[fstar-and-hacl-star]]

## Concepts

[[rust-verification]], [[static-analysis]], [[verified-cryptography]], [[memory-safety]], [[formal-verification]]

## Notable claims & data

- Charon is a trusted component for Aeneas proofs: errors in the translation would carry into the Lean model. The Lean FRO slides (S315) list Charon and Aeneas as part of the Signal Shot trusted base.

## Connections

Part of the Aeneas toolchain: [[aeneas-charon]], [[arxiv-aeneas-rust-verification-functional-translation]], [[aeneas-verification-framework-rust-github-repo]]. Used in [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]. Kani backend: [[arxiv-kani-model-checker-rust]].
