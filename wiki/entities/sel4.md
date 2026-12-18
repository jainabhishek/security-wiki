---
title: seL4
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, microkernel, isabelle, os-kernel, proof-cost]
---

# seL4

> seL4 is a microkernel of about 10,000 lines. Its proofs, written in Isabelle/HOL, are the standard cost and scope reference for verified systems code.

## Overview

The 2009 paper reports the first full functional-correctness proof of a general-purpose OS kernel ([[sel4-formal-verification-os-kernel]], `peer-reviewed`). The seL4 Foundation whitepaper (revision 1.4.1, 2026-07-17) describes the current proofs ([[sel4-microkernel-whitepaper]], `vendor-claim`).

## Key facts

- 2009 proof: 8,700 lines of C and 600 of assembler, ARMv6, 200,000 Isabelle lines, about 20 person-years including 9 on tools. Kernel development took 2.2 person-years ([[sel4-formal-verification-os-kernel]]).
- Verification found 144 defects in the C. The 2009 proof assumed GCC, assembly, boot code, caches, and hardware were correct ([[sel4-formal-verification-os-kernel]]).
- Current proof statements: functional correctness of C, binary correctness (translation validation of the GCC output), integrity, availability, confidentiality, and system initialisation. Not every property holds on every platform ([[sel4-proofs]], `docs`).
- Excluded: covert timing channels and timeliness. Three assumptions: correct hardware, a specification that matches expectations, a correct theorem prover ([[sel4-microkernel-whitepaper]]).
- The Foundation reports no functional-correctness defect in verified code since 2009 ([[sel4-proofs]], `vendor-claim`).
- The Microkit proofs were incomplete at the time of the whitepaper ([[sel4-microkernel-whitepaper]]).
- AI-era sources use seL4 as a cost baseline: 2 person-years to write and 20 to verify ([[anthropic-llms-making-formal-software-verification-feasible-much]], `vendor-measured`).
- MIT's xv6 proof against a RISC-V model took 102 days and found 13 bugs. xv6 is a teaching kernel, not seL4 ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], `preprint`).

## Relationships

- Proved in [[isabelle]]. Related: [[compcert]], [[rocq]], [[darpa]] (HACMS and PROVERS in [[darpa-show-us-proof-formal-methods-can-be]]).
- Concepts: [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]].

## Appears in

- [[sel4-formal-verification-os-kernel]], [[sel4-microkernel-whitepaper]], [[sel4-proofs]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[andtruth-blog-ground-truth-what-program-verification]], [[darpa-show-us-proof-formal-methods-can-be]]

## Contradictions / open questions

- "No defects since 2009" is the Foundation's claim. AI proof work, such as the xv6 and Anthropic campaigns, found bugs during proofs. Those bugs were in unverified code or models, not in seL4's verified code. Keep the two apart ([[sel4-proofs]], [[anthropic-llms-making-formal-software-verification-feasible-much]]).
- The whitepaper gives no Isabelle version ([[sel4-microkernel-whitepaper]]).
