---
title: Harmonic
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, ai-prover, aristotle, vendor]
---

# Harmonic

> The company that makes Aristotle, an AI system that writes and checks proofs about C, Rust, and Verilog code.

## Overview

Harmonic moved Aristotle from mathematics into software verification in 2026. It announced C and Verilog support on 2026-10-27 ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]). It announced Rust support on 2026-11-16 ([[harmonic-aristotle-expands-rust]]). All results on this page are `vendor-claim` unless a source page says otherwise. The posts name no proof assistant or spec language, except the libcrux post, which uses Lean ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]).

## Key facts

- Workflow: Aristotle proposes properties from the code. Engineers review and commit them. Aristotle then runs in CI on every commit ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]).
- Harmonic reports that Aristotle found bugs up to 110,000 cycles deep at Tensordyne ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]).
- On LibTomMath, Harmonic reports 3 fixed bugs and a 31 to 38 percent speed-up of modular exponentiation ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]).
- Rust: Harmonic reports 28 proved results about the Manifest order book on Solana and one rounding bug that the team fixed ([[harmonic-aristotle-expands-rust]]).
- C memory safety: Harmonic reports bugs in four projects (sysstat 12.8.0, libmbus 0.10.4 and earlier, dtc/libfdt 1.7.1 to 1.8.1, cracklib 2.10.0 to 2.10.3). It says each fix was accepted upstream ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- Crypto: Aristotle wrote Lean specs of FIPS 202 and FIPS 203. It proved properties of `encapsulate` and `decapsulate` in `libcrux_ml_kem` for ML-KEM-768 and the `portable` path only ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]).
- The libcrux post names no Lean version, no Rust model, and no checker ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]).
- Harmonic made its first donation to the Lean FRO in February 2026 ([[lean-fro]]).
- A Rust-to-Lean pipeline paper reports experience with AI provers ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]).

## Relationships

- Product: [[aristotle]].
- Proof language: [[lean]]. Funder of [[lean-fro]].
- Concepts: [[ai-assisted-formal-verification]], [[formal-verification]], [[specification-gap]], [[verified-cryptography]], [[rust-verification]].
- Open alternatives for Rust: [[verus]] and [[kani]]. For C: [[cbmc]] and [[frama-c]].
- Peers: [[axiom-math]], [[math-inc]], [[genproof]].

## Appears in

- [[harmonic-aristotle-expands-formal-verification-software-hardware-start]]
- [[harmonic-aristotle-expands-rust]]
- [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]
- [[harmonic-proving-libcrux-ml-kem-against-fips-203]]
- [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]
- [[simonsfoundation-trust-verification-lean-s-impact-mathematics]]
- [[lean-fro]]

## Contradictions / open questions

- A capture report notes that Harmonic says it "found bugs in every one" of the projects it analyzed. It names four and gives no count of projects tried ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- The claim "proved against the same spec" for the faster LibTomMath code has no named spec language ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]]).
