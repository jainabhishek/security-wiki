---
title: Verus
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-21
models: ["GPT-4o"]
as_of: 2026-12-16
tags: [formal-verification, rust, verus, smt, systems]
---

# Verus

> Verus is a static verifier for Rust. You write specifications and proofs in Rust syntax, and the Z3 solver checks them.

## Overview

Verus turns code and specs into verification conditions for Z3 and adds no run-time checks. Rust's ownership types keep the solver work small. Its main goal is full functional correctness of low-level systems code ([[verus-tutorial-reference]], `docs`).

## Key facts

- The guide gives no version. The tool was evaluated in a SOSP 2024 paper ([[acm-verus-practical-foundation-systems-verification]], `peer-reviewed`).
- Trusted base per the authors: top-level specifications, the Verus verifier, the solvers, and the Rust compiler. The guide lists the verifier, rustc, and LLVM as unverified ([[acm-verus-practical-foundation-systems-verification]], [[verus-tutorial-reference]]).
- SOSP results: 6.1K lines of implementation and 31K lines of proof across five case studies. The page table has 400 code lines and 5,329 proof lines ([[acm-verus-practical-foundation-systems-verification]]).
- AutoVerus proved 137 of 150 small tasks (91.3%) with GPT-4o. The spec is an input ([[arxiv-autoverus-automated-proof-generation-rust-code]], `peer-reviewed`).
- CryptoProver used a coding agent to write Verus proofs for `curve25519-dalek` and RustCrypto `chacha20` v0.10.1. It proves functional correctness against supplied contracts, not constant-time behavior. For `chacha20`, only the portable backend is covered ([[arxiv-ai-approach-verified-production-cryptographic-libraries]], `preprint`).
- An early run with rules only in the prompt claimed 97.1% closed. An audit found 11 proofs resting on invented axioms ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]).
- AWS reports Verus proofs for three IAM components, including "explicit Deny beats Allow". The post gives no Verus version ([[aws-formally-verifying-authorization-decisions-verus]], `vendor-claim`).

## Relationships

- Peers for Rust: [[kani]], [[aeneas]], and Anneal ([[google-anneal-formal-verifier-rust-built-lean-4]]). Used at [[aws]] with [[cedar]].
- Concepts: [[rust-verification]], [[formal-verification]], [[ai-assisted-formal-verification]], [[verified-cryptography]].

## Appears in

- [[verus-tutorial-reference]], [[acm-verus-practical-foundation-systems-verification]], [[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[aws-formally-verifying-authorization-decisions-verus]]

## Contradictions / open questions

- No source ties a Verus result to a Verus or Z3 version, except "pinned release" in CryptoProver without a number.
