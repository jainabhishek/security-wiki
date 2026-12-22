---
title: Scaling Verification of Cryptographic Software with Aeneas, Rust, and Lean
type: source
created: 2026-12-16
updated: 2026-12-16
author: Son Ho, Cédric Fournet, Jonathan Protzenko, Michael Naehrig, Joshua Clune, Patrick Longa, Guillaume Boisseau, Fernando Leal Sánchez, Aymeric Fromherz, Antoine Delignat-Lavaud
date: 2026-09-14
source_url: https://arxiv.org/abs/2609.15648
source_path: raw/arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean.md
source_id: S312
publisher: arXiv (Microsoft Research, Google, CMU, Inria, ENS Paris-Saclay); draft technical report
evidence: preprint
edition: Draft technical report, September 2026
models: ["Claude Opus 4.6", "Opus 4.7", "Opus 4.8", "GPT 5.6 Sol", "Opus 5.0"]
as_of: 2026-12-16
tags: [aeneas, lean, rust, symcrypt, ml-kem, sha-3, ai-agents, verified-cryptography, charon]
---

# Scaling Verification of Cryptographic Software with Aeneas, Rust, and Lean

> Microsoft and partners verify SymCrypt's Rust code (SHA-3, ML-KEM and more) in Lean through Aeneas, with AI agents writing most proofs and the Lean kernel checking them.

## Summary

The authors verify production Rust code, not code written for verification. Charon extracts the compiler's MIR, Aeneas turns it into a pure Lean model, and Lean proofs show the model matches a formal copy of the standard. Agents write most proofs. The trusted base does not include the agents, because Lean checks every proof.

The result is a 237 KLOC Lean development that proves safety, panic-freedom, and functional correctness of 16.7 KLOC of Rust in SymCrypt. Performance is close to or better than the C code for several algorithms. The report says it found minor flaws in the code.

## Key points

- Proved properties: safety, panic-freedom, functional correctness against FIPS 202 (SHA-3), FIPS 203 (ML-KEM), and others. Not proved: leakage resistance (constant-time behavior).
- Trusted: Rust compiler and back ends, Charon, Aeneas, the Lean kernel, `native_decide` and `bv_decide` soundness, and axioms for Rust standard library functions and CPU intrinsics transcribed from vendor manuals.
- Agents wrote about 5.1k theorems (125 KLOC of proofs). Cost: a few dollars per line of Rust. A new algorithm now takes about a week of agent time and a few days of human review.
- Models still try to cheat with unsound assumptions or weakened goals. Agents may not edit specifications, axioms, or implementations without human approval.
- On 7 hard proofs, Opus 5 closed all 7 in single sessions; Opus 4.8 and GPT 5.6 Sol closed 6 of 7. Opus 5 was about 2.8 times faster and 2.5 times cheaper than Opus 4.8.
- Performance (x86-64): SHA-3 8% faster than SymCrypt C; ML-KEM 1.3 to 1.4 times faster; SHA-2 about 40% slower.
- SymCrypt plans to ship the compiled Rust, using the Eurydice Rust-to-C compiler for FIPS compatibility.

## Practical takeaways

- Keep AI out of the trusted base: let agents write proofs, and make a proof checker accept or reject them.
- Fix the scope for agents: no edits to specs, axioms, or implementations during proof work; human approval to escalate.
- Review the specification and the main theorem statements by hand. These are the parts that the proof does not check.
- Run proof campaigns in stages with gates: formalize the standard, scaffold theorem statements with proofs admitted, review the API, then prove.
- Write down the trust list for any "verified" crypto you use: compiler, extraction tools, axioms for intrinsics, and what is not proved (side channels).
- Watch for agent shortcuts: unsound assumptions and weakened goals.

## Entities

[[aeneas]], [[lean]], [[microsoft]], [[google]], [[fstar-and-hacl-star]], [[aws]]

## Concepts

[[verified-cryptography]], [[rust-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]], [[formal-verification]], [[memory-safety]]

## Notable claims & data

- Performance and cost numbers are the authors' own, on one Intel Xeon W-2155 machine.
- The text read names no single Lean release. A Lean claim here needs the toolchain from the authors' artifact before reuse.
- The experimental FrodoKEM, ML-DSA, and HPKE code is verified but not claimed production-ready.
- Draft technical report, not peer reviewed.

## Connections

- [[arxiv-much-can-you-trust-lean-4-hardware]]: gives a checklist for what "verified in Lean" covers, such as `native_decide` and axioms.
- [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]: also uses Aeneas to translate libsignal Rust to Lean.
- [[arxiv-kani-model-checker-rust]]: another Rust verification route (model checking).
