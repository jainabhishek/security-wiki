---
title: Verifying Rust cryptography in SymCrypt, from standards to code
type: source
created: 2026-12-16
updated: 2026-12-16
author: Son Ho, Cedric Fournet, Antoine Delignat-Lavaud, Samuel Lee, Jason Fisher, Jessica Krynitsky
date: 2026-07-13
source_url: https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/
source_path: raw/microsoft-verifying-rust-cryptography-symcrypt-standards-code.md
source_id: S286
publisher: Microsoft Research
evidence: vendor-claim
edition: SymCrypt branch with SHA-3 and ML-KEM proofs, July 2026
models: []
as_of:
status:
superseded_by: []
tags: [symcrypt, rust, aeneas, lean, ml-kem, sha3, agents]
---

# Verifying Rust cryptography in SymCrypt, from standards to code

> Microsoft reports how it proves new Rust code in SymCrypt correct against Lean specifications of NIST standards, with AI agents writing the proofs.

## Summary

Microsoft Research describes a workflow for SymCrypt, the crypto library in Windows and Azure. Engineers write Rust. Aeneas translates the Rust to a pure Lean model. Lean specifications follow the standards (for example the ML-KEM number-theoretic transform) and run against official test vectors. Theorems state that each Rust function refines its specification. AI agents write and repair proofs, and Lean checks them. The first release covers SHA-3 and ML-KEM, and Microsoft reports the proved code ships in Windows Insider builds.

## Key points

- Proof scope: functional correctness against a Lean spec, plus memory safety from Rust. The post names the x86-64 and aarch64 targets and says each compiled target is modeled.
- Trusted surface: small Lean models for raw-pointer wrappers and platform instructions, which reviewers must check.
- The standard-to-Lean spec is the human review point. Agents draft it, but it is executable and tested on official vectors.
- Dashboards show preconditions, postconditions, trusted models, and remaining assumptions to developers.
- More algorithms are planned: AES-GCM, FrodoKEM, ML-DSA.
- Microsoft gives no effort numbers or proof sizes.

## Practical takeaways

- If you write crypto-adjacent Rust, test your Lean or reference spec against the official test vectors first. This catches spec mistakes before proof work.
- When agents write proofs, accept the result only if the proof checker passes and the final theorem is reviewed for added assumptions. See [[lean-validating-lean-proof]] for the checks.
- Regenerate and replay proofs in CI on every Rust change, as the post describes.
- Publish a list of trusted models (intrinsics, wrappers) with each proof release.

## Entities

[[microsoft]], [[aeneas]], [[lean]], [[verified-cryptography]].

## Concepts

[[verified-cryptography]], [[rust-verification]], [[ai-assisted-formal-verification]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]].

## Notable claims & data

- All claims are Microsoft's own (`vendor-claim`). The post names no Lean or Aeneas version and no proof checker beyond "Lean". Under the wiki's "verified" rule, scope is: Rust code of the SymCrypt branch for ML-KEM and SHA3, Lean models of the stated targets, assumptions in the trusted models.
- "Months of specialist effort ... accelerated dramatically" has no numbers.
- Microsoft says the proved ML-KEM and SHA3 code is in Windows Insider builds today (July 2026).

## Connections

Builds on [[arxiv-aeneas-rust-verification-functional-translation]] and [[aeneas-verification-framework-rust-github-repo]]. Compare Cedar's different choice in [[arxiv-built-cedar-verification-guided-approach]]. Checking agent proofs: [[lean-validating-lean-proof]].
