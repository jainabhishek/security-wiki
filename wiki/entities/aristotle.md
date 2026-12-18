---
title: Aristotle
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, ai-prover, harmonic, lean, c-rust]
---

# Aristotle

> Aristotle is Harmonic's AI prover. In 2026 it moved from mathematics to proofs about C, Rust, and Verilog code.

## Overview

[[harmonic]] announced C and Verilog support on 2026-10-27 and Rust on 2026-11-16 ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[harmonic-aristotle-expands-rust]]). All results are `vendor-claim`. The posts name no proof assistant or spec language, except the libcrux post, which uses Lean.

## Key facts

- Workflow: Aristotle proposes properties, engineers review and commit them, and Aristotle runs in CI on every commit ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]).
- C: Harmonic reports bugs in sysstat 12.8.0, libmbus 0.10.4 and earlier, dtc/libfdt 1.7.1 to 1.8.1, and cracklib 2.10.0 to 2.10.3, each with an accepted upstream fix. The commits are public ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- Crypto: Lean specs of FIPS 202 and FIPS 203, and proofs about `encapsulate` and `decapsulate` in `libcrux_ml_kem` for ML-KEM-768, `portable` path only. No Lean version or checker is named ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]).
- Rust: 28 proved results about the Manifest order book on Solana and one fixed rounding bug ([[harmonic-aristotle-expands-rust]]).
- In an independent workshop paper, Aristotle and Aleph helped with Rust-to-Lean proofs. AI closed structural lemmas and simple arithmetic. Humans did loop invariants and specs ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], `preprint`).
- Lean's kernel checks the output, so an unsound proof cannot pass. Trust still rests on the spec ([[lean-scalable-software-verification-lean-4]]).

## Relationships

- Org: [[harmonic]]. Language: [[lean]]. Open alternatives: [[verus]], [[kani]], [[cbmc]], [[frama-c]]. Peers: [[alphaproof-code]], [[code-proof]], [[lean-openssl]].
- Concepts: [[ai-assisted-formal-verification]], [[specification-gap]], [[verified-cryptography]], [[memory-safety]].

## Appears in

- [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[harmonic-aristotle-expands-rust]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]

## Contradictions / open questions

- The C bug post shows no date and no proof system. Fixes are checkable in public commits; the proofs are not ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
