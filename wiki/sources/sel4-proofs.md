---
title: seL4 Proofs
type: source
created: 2026-12-16
updated: 2026-12-21
author: seL4 Foundation
date: unknown
source_url: https://sel4.systems/Verification/proofs.html
source_path: raw/sel4-proofs.md
source_id: S307
publisher: seL4 Foundation
evidence: docs
edition: undated page; the defect claim counts "more than 15 years" since the 2009 functional correctness proof
status:
superseded_by: []
tags: [sel4, formal-verification, isabelle, microkernel, proof-assumptions]
---

# seL4 Proofs

> The seL4 Foundation's own page on what the seL4 proofs state, what they assume, and why the project claims they are strong.

## Summary

The page lists four proof statements for the seL4 microkernel: functional correctness of the C code, binary correctness of the machine code, security (integrity, availability, confidentiality), and correct system initialisation. Proofs exist for Arm, RISC-V, and Intel, but not every property holds on every platform or configuration. The page claims "the world's highest level of assurance for an operating system kernel". It argues from four points: proof beats testing, the proofs reach the binary, the properties are strong, and Isabelle/HOL has a small trusted base. It reports no functional correctness defect in verified code since 2009 and keeps test suites for the parts that proofs do not cover.

## Key points

- **Four statements.** Functional correctness; binary correctness; security (integrity, availability, confidentiality); system initialisation with the `capDL` language and a user-level initialiser.
- **Proofs hold "when used correctly".** Integrity needs setup rules, such as no write access between isolated components. Confidentiality holds between security domains of the domain scheduler, not between arbitrary threads.
- **Implied properties.** The proofs rule out buffer overflows, null pointer dereferences, memory leaks, arithmetic exceptions, and undefined behavior in verified code.
- **Prover.** Isabelle/HOL.
- **Compiler analogy.** The page quotes a 2011 PLDI study (Csmith) that found no middle-end wrong-code bugs in verified CompCert after about six CPU-years.
- **Tests continue.** `sel4bench` and `sel4test` cover assumed machine interfaces, unverified configurations, and the specification against developer intent. Hundreds of tests run per code change.
- **Defect record (project claim).** No functional correctness or integrity defects in verified code since the proofs finished. Unverified configurations (SMP, x64 VT-x) did have defects. Small defects appeared in unverified parts of verified configurations: hardware assumptions, compiler assumptions, and boot code.
- **Size.** The verified code is about 10,000 lines.

## Practical takeaways

- Use this page as a model for a "what we proved" statement. List each property, the configurations where it holds, and the assumptions.
- Keep running tests on verified or proved code. seL4 does, for the assumed parts and for specification usability.
- When a vendor says "formally verified", ask which configurations are verified and which parts (boot code, hardware interface, compiler) sit outside the proof.
- For a company of 20 to 200 people, seL4 matters only if you build or choose a high-assurance OS or hypervisor base. Check the verified-configurations list first, because a platform or option that is not on it has no proof.

## Entities

[[sel4]], [[isabelle]].

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]].

## Notable claims & data

- The project claims no functional correctness defects in verified code since 2009. This is a project claim, with no list of reports to check on this page.
- Edition: no seL4 version number or verified-configuration table appears on this page.
- Other sources in this wiki cite the cost of the seL4 proof: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] says 20 person-years to verify, and [[anthropic-llms-making-formal-software-verification-feasible-much]] says 2 person-years to implement and 20 to verify.

## Connections

- Companion sources: [[sel4-formal-verification-os-kernel]], [[sel4-microkernel-whitepaper]].
- [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]] verifies a different kernel (xv6) against a RISC-V hardware model and gives the same kind of limits list.
- [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]] pursues proof tooling for non-experts, which would lower the cost that seL4 paid.
