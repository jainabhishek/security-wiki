---
title: AlphaProof Code
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, signal, google-deepmind, agents]
---

# AlphaProof Code

> AlphaProof Code is Google DeepMind's multi-agent framework. It proved security properties of a compiled build of Signal's `libsignal` in Lean.

## Overview

Humans and AI write Lean specifications. Prover agents then write proofs. Lean's kernel checks them ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], `preprint`). DeepMind announced it on 2026-11-10 ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], `vendor-claim`). The paper names no Lean version.

## Key facts

- Target: `libsignal` v0.105.4 with `spqr` v1.6.0, one-to-one sessions only. The authors wrap the unmodified Rust crates in `libsignal-cli`, compile with stock `rustc` to AArch64, and prove theorems about runs of that binary ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Size: about 6.5 million lines of Lean proof rest on about 26,000 trusted lines of specification and semantics. Team of five, four weeks ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Machine-code semantics: 467 AArch64 instructions and 31 system calls in 7,532 lines of Lean. It is tested against Unicorn, the Sail model, and `qemu-aarch64`, and cannot be proved sound against real hardware ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Symbolic result: ten theorems, including forward secrecy and post-compromise security, with perfect cryptography assumed. The computational bound is vacuous for single sessions of about 25,000 messages ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Gatekeeper: a script runs Lean `comparator`, allows only standard axioms, and rejects `sorry` and `native_decide` ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Not covered: group messaging, multi-device state, side channels, quantum attackers in the computational model ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Two fixed bugs re-injected: Lean proofs show the symbolic theorem fails on both binaries ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Signal Shot says the 26 kLOC trusted base was only differentially tested, and results need replication on x86-64 ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], `vendor-claim`).

## Relationships

- Org: [[google-deepmind]]. Proved in [[lean]]. Models also in [[proverif]]. Compare [[aristotle]], [[lean-openssl]].
- Concepts: [[protocol-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]], [[ai-assisted-formal-verification]].

## Appears in

- [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[lean-scalable-software-verification-lean-4]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]

## Contradictions / open questions

- The blog says the system proved "code runs correctly without flaws" and calls it the first verification of a widely deployed protocol implementation "by any method". The paper lists a trusted base, assumptions, and uncovered cases. Cite "one AArch64 build, one-to-one sessions, under listed assumptions". Do not write "Signal is verified" ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
