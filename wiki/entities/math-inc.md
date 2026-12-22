---
title: Math Inc
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, c-semantics, wireguard]
---

# Math Inc

> A company that builds AI proof tools (the Gauss system) and uses them on real C code, starting with the WireGuard handshake in the Linux kernel.

## Overview

Math Inc works with Galois and Oath, with support from RAND, to prove correctness of C software with AI ([[math-inc-brings-ai-driven-formal-verification]]). The page has no date. It reports two milestones and does not claim a proof of the handshake ([[math-inc-brings-ai-driven-formal-verification]]).

## Key facts

- AI system: Gauss. Proof language: [[lean]] ([[math-inc-brings-ai-driven-formal-verification]]).
- Milestone 1: an executable Lean model of about 1.2K lines of handshake C code, built through the Cerberus Core representation ([[math-inc-abstraction-considered-helpful]]).
- Milestone 1 found one undefined-behavior case: a cast from `u8*` (alignment 1) to `__be64*` (alignment 8). It also found almost 40 gaps in Cerberus or its Lean port ([[math-inc-abstraction-considered-helpful]]).
- Milestone 2: a Lean formalisation of Cerberus Core semantics with a refinement proof to the interpreter. It found a design bug in Core label jumping ([[math-inc-abstraction-considered-helpful]]).
- Position: Math Inc argues against proving compiled binaries first, because the proof then still needs a trusted account of the binary ([[math-inc-abstraction-considered-helpful]]). [[axiom-math]] takes the opposite route (a Wasm binary).
- Galois reports the combined project (called HighVoltage) took three months, against 1 to 3 years by manual methods. RAND CAST conceived and funded it ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- Stated long-term goal: the whole Linux kernel, billions of lines of C ([[math-inc-brings-ai-driven-formal-verification]]).
- The page gives no proof counts, run times, or bugs in WireGuard ([[math-inc-brings-ai-driven-formal-verification]]).

## Relationships

- Partner: [[galois]]. Tool base: [[lean]]; funder context in [[lean-fro]].
- Concepts: [[ai-assisted-formal-verification]], [[formal-verification]], [[specification-gap]], [[protocol-verification]].
- Peers: [[axiom-math]], [[harmonic]], [[genproof]].

## Appears in

- [[math-inc-brings-ai-driven-formal-verification]]
- [[math-inc-abstraction-considered-helpful]]
- [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]
- [[lean-fro]]

## Contradictions / open questions

- The capture report notes that the Math Inc page lists no pricing, no proof counts, and no finished WireGuard proof. Do not cite it as a security result.
