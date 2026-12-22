---
title: Math Inc Brings AI-Driven Formal Verification to Critical Software
type: source
created: 2026-12-16
updated: 2026-12-16
author: Math, Inc.
date: unknown
source_url: https://www.math.inc/release
source_path: raw/math-inc-brings-ai-driven-formal-verification.md
source_id: S382
publisher: Math, Inc.
evidence: vendor-claim
tags: [formal-verification, lean, c, wireguard, cerberus, linux-kernel, ai-prover]
---

# Math Inc Brings AI-Driven Formal Verification to Critical Software

> Math Inc announces a project with Galois and Oath to prove the Linux kernel's WireGuard handshake correct, with two Lean milestones so far and no finished proof.

## Summary

Math Inc says it is building AI-driven proof tools for real-world C. The first target is the WireGuard handshake code in the Linux kernel. Math Inc contributes to the Cerberus project, which gives C a mathematical model based on ISO C. It released an executable Lean model of the handshake that runs a two-peer handshake and matches an independent reference implementation. It also released a Lean formalisation of Cerberus's Core semantics with a refinement proof to the interpreter. The page gives no date. It does not claim that the handshake is proved.

## Key points

- Partners: Galois and Oath; funding support from RAND.
- AI system: Gauss (proof generation). Proof language: [[lean]].
- Milestone 1: executable Cerberus-Lean model of the WireGuard handshake, derived from the C source through Cerberus Core.
- Milestone 2: a Core semantics formalisation linked to the interpreter by a refinement proof.
- Long-term goal stated by Math Inc: scale to the whole Linux kernel and billions of lines of C.
- The page names no proof counts, no run times, and no bugs found.

## Practical takeaways

- None that you can apply yet. The page is a progress announcement. The Cerberus-Lean model is open (GitHub), so a team that verifies C protocol code can study how it models kernel services.
- When you read a "proof of a handshake" claim later, ask which semantics of C the proof uses. Cerberus models ISO C and exposes undefined behavior.

## Entities

[[math-inc]], [[galois]], [[lean]]

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[protocol-verification]], [[memory-safety]]

## Notable claims & data

- Math Inc reports that "verification infrastructure for real-world C code can be built rapidly in Lean". This is a vendor claim with no measurement on the page.
- Tailscale's 2.5 million active devices figure is Tailscale's, quoted by Math Inc.

## Connections

- Extended by [[math-inc-abstraction-considered-helpful]] and [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]].
- Same toolchain family as [[lean-fro]] and [[axiom-formally-verifying-openssl-technical-report]].
