---
title: "SVIL 2026 Fall: Software Verification in Lean (course)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Beneficial AI Foundation and Lean FRO (organizers)
date: unknown
source_url: https://beneficial-ai-foundation.github.io/SVIL2026_Fall/
source_path: raw/beneficial-ai-foundation-svil-2026-fall-software-verification-lean.md
source_id: S335
publisher: Beneficial AI Foundation
evidence: vendor-claim
edition: event on 2026-11-07 (Stanford)
tags: [lean, formal-verification, event, secure-stack, sel4, ai-assisted-verification]
---

# SVIL 2026 Fall: Software Verification in Lean (course)

> The event page for a one-day Lean software-verification meeting on 2026-11-07. It states the aims of BAIF's Secure Stack and the Lean FRO's scaling work. The manifest calls it a course. The page is an event program.

## Summary

The page lists speakers, a timetable, and abstracts for two talks. The first abstract says AI finds vulnerabilities faster than before, so defenders must "raise the bar" with proofs. It introduces Secure Stack, a plan for a verified software stack on the seL4 microkernel. The second abstract, by Leonardo de Moura, says Lean proofs grew by three orders of magnitude in twelve months. It says AI agents write much of that code. It names build time, memory use, cache storage, and proof-check cost as the new bottlenecks. The page holds no results, data, or proofs. All claims are the organizers' and speakers' own.

## Key points

- Date and place: 2026-11-07, Stanford. This is the second SVIL event; the first was in Paris in 2026.
- Secure Stack: BAIF's "moonshot" to build a verified stack on seL4. Signal Shot launched in April 2026 (abstract of the 9:30 talk).
- de Moura's abstract claims a growth of "three orders of magnitude" in Lean proofs in twelve months. The page gives no data for this.
- The same abstract names planned work: faster builds, proofs that are cheap to check, and "verified kernels that can check all of Mathlib in minutes".
- Other talk titles: "Formal Verification & AI: What Now?" (Protzenko), "Predicate Transformer Semantics" (Erbsen), "Specification Seems Hard" (Dodds). They have no abstracts on the page.

## Practical takeaways

None. This is an event page. Use it to find the people and projects (Secure Stack, Signal Shot, Lean scaling work) and to look for the talks later.

## Entities

[[lean]], [[lean-fro]], [[sel4]], [[google]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- Claim (de Moura abstract): Lean proof volume grew about 1000 times in twelve months, and AI agents write much of it. No measurement is shown.
- Claim (Tegmark abstract): AI finds vulnerabilities faster than before. No measurement is shown.
- The title "Specification Seems Hard" matches the wiki's concern about the gap between proved and intended; the page gives no abstract to confirm the content.

## Connections

- Related to [[lean-scalable-software-verification-lean-4]] and [[lean-theorem-proving-industry-lean]], Lean FRO posts on scale and industry use.
- Related to [[lean-fro-year-4-part-1-roadmap]], the Lean FRO roadmap that holds the kernel and scaling plans.
- Related to [[sel4-formal-verification-os-kernel]] and [[sel4-proofs]], the seL4 proofs that Secure Stack builds on.
- Related to [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], a Signal verification effort.
