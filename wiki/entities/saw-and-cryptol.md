---
title: SAW and Cryptol
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, cryptography, symbolic-execution, galois, aws]
---

# SAW and Cryptol

> Cryptol is a language for executable crypto specifications. SAW proves that C, Java, or Rust code equals such a specification.

## Overview

Galois builds both tools ([[galois]]). SAW runs code on symbolic inputs, unrolls loops, and sends the result to SAT and SMT solvers. Galois says this suits code with bounded loops ([[galois-saw-software-analysis-workbench]], `docs`). SAWScript scripts the proofs ([[galois-cryptol]], `docs`).

## Key facts

- Supported languages: C, Java, Rust, and Cryptol. The pages show no version numbers or proof statistics ([[galois-cryptol]]).
- Galois reports use on AES, SHA, ECDSA, libgcrypt, Bouncy Castle, and the s2n HMAC with Amazon ([[galois-saw-software-analysis-workbench]], `vendor-claim`).
- s2n (CAV 2018): the HMAC proof chains a Coq PRF proof, a Cryptol spec, and a SAW proof. The proofs ran 956 times in CI since November 2016 and needed 3 manual updates. They assume the hash functions are correct and sample large message sizes ([[link-continuous-formal-verification-amazon-s2n]], `peer-reviewed`).
- AWS-LC verifies SHA-2 (384, 512), HMAC with SHA-384, AES-KW(P) 256, and AES-GCM 256, using SAW with Cryptol specs. The README lists named caveats such as `GcmADNotVerified` and `ToolGap`. It says the team is moving to `s2n-bignum` and [[cbmc]] ([[aws-lc-verification-specs-proofs-aws-libcrypto]], `docs`).
- AWS-LC proofs run on Clang 10 output (C) and Clang 10 or 14 output (assembly) ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- The AArch64 proofs in AWS-LC use LNSym, a Lean model of Armv8 ([[lean-lnsym-armv8-native-code-symbolic-simulator-lean]], `docs`).

## Relationships

- Org: [[galois]], [[aws]]. Used with [[rocq]] in s2n.
- Peers: [[cbmc]], [[lean]] (LNSym).
- Concepts: [[verified-cryptography]], [[formal-verification]], [[specification-gap]].

## Appears in

- [[galois-saw-software-analysis-workbench]], [[galois-cryptol]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[link-continuous-formal-verification-amazon-s2n]], [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]]

## Contradictions / open questions

- The AWS-LC README says its team is moving away from SAW toward other tools ([[aws-lc-verification-specs-proofs-aws-libcrypto]]). The Galois pages do not mention this ([[galois-saw-software-analysis-workbench]]).
