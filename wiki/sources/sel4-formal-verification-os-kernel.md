---
title: seL4: Formal Verification of an OS Kernel (SOSP 2009)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Gerwin Klein, Kevin Elphinstone, Gernot Heiser, June Andronick, David Cock, Philip Derrin, Dhammika Elkaduwe, Kai Engelhardt, Rafal Kolanski, Michael Norrish, Thomas Sewell, Harvey Tuch, Simon Winwood
date: 2009-10
source_url: https://sel4.systems/Research/pdfs/sel4-formal-verification-os-kernel.pdf
source_path: raw/sel4-formal-verification-os-kernel.md
source_id: S329
publisher: SOSP 2009 (NICTA, UNSW, Open Kernel Labs, ANU)
evidence: peer-reviewed
edition: seL4 verified for ARMv6 (2009)
tags: [sel4, isabelle, microkernel, refinement, proof-effort]
---

# seL4: Formal Verification of an OS Kernel (SOSP 2009)

> The 2009 paper that reports the first full functional-correctness proof of a general-purpose OS kernel, with data on proof cost and the bugs found.

## Summary

The seL4 team proves in Isabelle/HOL that the 8,700-line C kernel refines an abstract specification, via an executable spec derived from a Haskell prototype. The proof covers ARMv6 and assumes the compiler, assembly, boot code, caches, and hardware are correct. The proof has 200,000 Isabelle lines and cost about 20 person-years, including 9 on tools. The seL4-specific part took 11. Verification found 144 defects in the C and about half of 300 first-stage spec changes were real bugs. The authors give the cost of change: local edits are cheap and large cross-cutting changes need years of re-proof. They report this as a proof about functional correctness, not of every security property.

## Key points

- Abstract spec, executable spec, and C code are linked by two refinement proofs. The first took 8 person-years, the second under 3.
- About 80% of the first refinement effort went to invariants.
- Defects: 16 found before verification began in earnest, 144 found by verification, plus 54 changes to help the proof.
- Assumptions: GCC correctness, assembly, boot code, cache and TLB management, hardware. The x86 port had no proof. Access-control security was proved elsewhere and was not yet linked.
- Cost estimates: 2.2 person-years for the kernel; about 8 for kernel plus proof if repeated; the authors compare this to an assumed $87M for an EAL6 rule of thumb.
- Cost of change examples: new system call under 1 person-week of proof; a cross-cutting feature set 1.5 to 2 person-years; reply capabilities about 1 person-year (17% of the original proof effort).
- Performance: 224 cycles one-way IPC (optimized C path not yet in the verified code).

## Practical takeaways

If you plan formal verification, budget for proof maintenance, not only the first proof. Design for it: keep the verified core small, keep an executable spec, and isolate code that changes often.

## Entities

[[sel4]], [[isabelle]]

## Concepts

[[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- The 2009 result is about one release on one architecture. The seL4 project later extended proofs; later work is in [[sel4-proofs]], not this paper.
- Isabelle/HOL version is not printed in the parts read.

## Connections

Current state of the proofs: [[sel4-proofs]]. Another C proof with explicit assumptions: [[usenix-verified-correctness-security-openssl-hmac]]. Proof cost at industry scale: [[aws-code-level-model-checking-software-development-workflow]].
