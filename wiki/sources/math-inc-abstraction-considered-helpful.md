---
title: "Abstraction considered helpful (Math, Inc.)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Dhruv Makwana
date: unknown
source_url: https://www.math.inc/position
source_path: raw/math-inc-abstraction-considered-helpful.md
source_id: S386
publisher: Math, Inc.
evidence: vendor-claim
tags: [autoverification, wireguard, cerberus, specification, semantics, math-inc]
---

# Abstraction considered helpful (Math, Inc.)

> A position essay from Math, Inc. that argues AI should prove software correct through source-level semantic models, not by going straight to binaries, and reports two early milestones on the WireGuard handshake.

## Summary

The author argues against proving properties of compiled binaries first. His reasons: abstractions keep structure that agents otherwise spend tokens to rebuild, and a proof about a binary still needs a trusted account of the binary's meaning. Math Inc bets on "specification engineering" with shared semantic models (for example the Cerberus C semantics). The company aims to verify the Linux WireGuard handshake, with Galois and Oath. It reports two milestones: an executable Lean model of about 1.2K lines of C handshake code, and a refinement-linked formalization of Cerberus's Core semantics. The page is a position paper with no date and no proof of the handshake yet. All claims about Math Inc results are vendor reports.

## Key points

- Binary-first proofs push work into the specification: someone must still trust how the binary maps to the intended meaning.
- Four ways to validate a spec: read it, test it, prove implementations against it, prove useful properties from it.
- Milestone 1 found one undefined-behavior case: converting `u8*` (alignment 1) to `__be64*` (alignment 8), C11 6.3.2.3 paragraph 7. It also found almost 40 gaps in Cerberus or its Lean port.
- Milestone 2 found a design bug in Cerberus Core label jumping (hoisted label-map expressions can refer to out-of-scope variables).
- Semantic models should be shared and agreed by stakeholders, as with RISC-V Sail and WebAssembly.
- Open: reasoning about RCU under the Linux memory model; extending C source proofs to binary models.

## Practical takeaways

- When a vendor says it verified a binary or a library, ask for the semantic model that defines the language or machine, and who validated it.
- Prefer verification plans that start with an executable model you can test (differential testing against the real code) before proofs. Math Inc says this finds bugs early and cheaply.
- Do not use WireGuard handshake verification as a security claim yet. The page reports models and tests, not a proof of the handshake.

## Entities

[[math-inc]], [[galois]], [[lean]], [[google-deepmind]].

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]], [[protocol-verification]], [[memory-safety]].

## Notable claims & data

- Counts (about 1.2K lines of C, almost 40 Cerberus issues, one UB instance) are Math Inc's.
- The essay says current models produce "atrocious" abstractions when asked to prove binaries directly. This is the author's opinion with no measurement.
- The essay says Basis's WHILE-semantics demo needs further effort to capture intent. Basis is another group that the essay names.

## Connections

Related to [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]] (the Galois side of the same project) and [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] (machine-code level work). Contrasts with the binary-level approach in [[axiom-openssl-formally-verified]]. Fits the spec-first view in [[genproof-proofs-cheap-now-specs-next]].
