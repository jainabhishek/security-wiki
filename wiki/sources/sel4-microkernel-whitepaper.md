---
title: "The seL4 Microkernel: An Introduction (whitepaper)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Gernot Heiser
date: 2026-07-17
source_url: https://sel4.systems/About/seL4-whitepaper.pdf
source_path: raw/sel4-microkernel-whitepaper.md
source_id: S349
publisher: seL4 Foundation
evidence: vendor-claim
edition: Revision 1.4.1 of 2026-07-17
tags: [sel4, microkernel, formal-verification, capabilities, isabelle]
---

# The seL4 Microkernel: An Introduction (whitepaper)

> The seL4 Foundation's whitepaper explains what the seL4 proofs cover, the three assumptions they rest on, and how to retrofit legacy systems onto seL4.

## Summary

Gernot Heiser describes seL4, a microkernel and hypervisor of about 10,000 lines of kernel code. The foundation claims a machine-checked proof that the C code refines its HOL specification (Isabelle/HOL), a translation-validation proof that the compiled binary matches the C, and proofs that a correctly configured system enforces confidentiality, integrity, and availability. The paper states what the proofs exclude: covert timing channels and timeliness. It names three assumptions: correct hardware, a specification that matches expectations, and a correct theorem prover. The text is written by the project's own lead and includes strong claims such as "world's most secure OS", so the label is `vendor-claim`. The proofs themselves are described, not checked here.

## Key points

- Scope of the functional-correctness proof: the C implementation refines the abstract HOL model, for a restricted subset of C. Tool: Isabelle/HOL. The paper gives no prover version.
- Binary: translation validation uses ISA models (L3 RISC-V and Arm), a HOL4 disassembler, and SMT solvers to show the GCC binary matches the C.
- Proved properties cover confidentiality (excluding covert timing channels), integrity, and availability in a correctly configured system.
- Three assumptions: hardware, specification meaning, theorem prover core.
- Verification status varies by architecture (Arm, x86, RISC-V). The proofs about Microkit and CapDL were incomplete in this revision.
- Microkit: static system built from protection domains and channels, described in an SDF file and translated to CapDL.
- Cited result: Biggs et al. (2018) estimate that 29% of critical Linux compromises would disappear under a microkernel and 55% more would be mitigated.
- HACMS case: a Boeing helicopter system was hacked by DARPA testers before the retrofit and held after it.

## Practical takeaways

- Use the "incremental retrofit" order for hard-to-secure legacy systems: first wrap the whole stack in a VM or container, then split untrusted parts (cameras, parsers, network stacks) into separate isolated components.
- Apply capability-style least privilege inside your own services: pass narrow tokens, not ambient access.
- When a vendor says "verified", ask for the tool and version, the property proved, the code covered, and the assumptions, as this paper lists them.
- seL4 itself suits embedded and safety-critical products. Most 20-to-200-person software companies will not use it directly.

## Entities

[[sel4]], [[isabelle]], [[darpa]]

## Concepts

[[formal-verification]], [[specification-gap]], [[proof-trust-base]], [[memory-safety]], [[agent-sandboxing]]

## Notable claims & data

- Linux kernel about 20 million lines versus seL4 about 10,000 lines (the paper's figures).
- Biggs et al. 2018: 29% of critical Linux compromises eliminated by a microkernel design; 55% mitigated.
- The paper says seL4 is the only OS that is both capability-based and formally verified (`vendor-claim`).

## Connections

Compare the runtime-monitoring route to closing the model-to-code gap in [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]].
