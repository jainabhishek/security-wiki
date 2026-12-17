---
title: Verified Software Toolchain (VST)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrew W. Appel, Lennart Beringer, and others
date: unknown
source_url: https://github.com/PrincetonUniversity/VST
source_path: raw/princeton-verified-software-toolchain.md
source_id: S344
publisher: Princeton (GitHub)
evidence: docs
edition: master branch at capture time; project page last overhauled April 2013
tags: [vst, verifiable-c, compcert, rocq, separation-logic, hmac, sha-256]
---

# Verified Software Toolchain (VST)

> A Rocq library and program logic, Verifiable C, for proving C programs correct against CompCert's C semantics. It has been used on OpenSSL HMAC, mbedTLS HMAC-DRBG, and SHA-256.

## Summary

VST provides Verifiable C, a separation-logic program logic for C. The project page says the logic is proved sound against the operational semantics of CompCert C, and that CompCert is proved correct against the assembly semantics of PowerPC, ARM, and x86. The aim is an end-to-end chain from a proved C program to the machine code that runs. The repository holds the logic (`veric`), proof automation (`floyd`), and verified examples such as `sha`, `hmacdrbg`, `aes`, and `tweetnacl20140427`. The project page is old (April 2013). The repository is active (7,748 commits).

## Key points

- Verifiable C is sound against CompCert C semantics; CompCert is correct against PowerPC, ARM, and x86 assembly semantics (project page, "Rationale").
- Problems the project names: mixed languages, different proof effort per component, the compiler gap, and combining proofs end to end.
- Crypto and security publications listed: OpenSSL HMAC (USENIX Security 2015), mbedTLS HMAC-DRBG (CCS 2017), SHA-256 (TOPLAS 2015), a verified messaging system (OOPSLA 2017).
- Learning path: Software Foundations volume 5, "Verifiable C"; the Verifiable C manual; the 2014 book "Program Logics for Certified Compilers".
- Opam packages in the repository: `coq-vst`, `coq-vst-32`, `coq-vst-iris`, `coq-vst-zlist`.

## Practical takeaways

- If you must prove C code against the compiler, VST is a candidate. It needs Rocq expertise and a CompCert build, and the proof covers code compiled with CompCert, not gcc or clang.
- Do not claim a gcc or clang binary is proved because the CompCert source proof passed. The soundness chain names CompCert as the compiler.
- Read the HMAC and HMAC-DRBG papers for what a real proof covered: they state the assumptions and the properties.

## Entities

[[rocq]], [[darpa]]

## Concepts

[[formal-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- The page says the logic is "proved sound" against CompCert C. The page gives no Rocq version and no proof-size numbers.
- Funding named: DARPA, AFOSR (via Kansas State), and NSF.
- The project page states "Last overhaul of this page: April 2013". Its publication list may be incomplete for later years.

## Connections

- Extends [[usenix-verified-correctness-security-openssl-hmac]], the HMAC paper that VST produced.
- Related to [[rocq-prover]], the prover VST runs on.
- Related to [[meta-facebookresearch-proofcert]], which also targets CompCert C semantics but in Lean.
