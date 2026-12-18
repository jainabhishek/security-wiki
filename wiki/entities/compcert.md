---
title: CompCert
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, compiler, c-semantics, rocq, vst]
---

# CompCert

> CompCert is a C compiler proved correct in Rocq. Its formal C semantics is the base for several proofs about C code.

## Overview

No source page in the wiki is about CompCert itself. The facts below come from pages that use it. Read them as second-hand.

## Key facts

- The Rocq site names CompCert as a flagship project ([[rocq-prover]], `docs`).
- The VST project page says Verifiable C is sound against CompCert C semantics, and CompCert is correct against PowerPC, ARM, and x86 assembly semantics. The page is from April 2013 ([[princeton-verified-software-toolchain]], `docs`).
- The 2015 OpenSSL HMAC proof uses CompCert to carry properties to assembly. The code is lightly adapted from an old OpenSSL version ([[usenix-verified-correctness-security-openssl-hmac]], `peer-reviewed`).
- GenProof proofs on liblzma use CompCert Clight semantics. A closed theorem rules out stuck execution, not non-termination ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], `preprint`).
- ProofCert ports CompCert 3.17's C semantics (`Csem`) to Lean 4 and needs Lean v4.35.0. Signed overflow wraps in `Csem`, so "no undefined behavior" does not cover it ([[meta-facebookresearch-proofcert]], `docs`). Meta's `code-proof` cert lane uses it ([[meta-facebookresearch-code-proof]]).
- DeepMind's paper gives the cost of CompCert as 6 person-years ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], `preprint`).
- The seL4 page cites a Csmith study that found no wrong-code errors in the middle end of CompCert after about six CPU-years of testing ([[sel4-proofs]], `docs`).

## Relationships

- Used by [[code-proof]], [[genproof]], and VST ([[program-logics]]). Proved in [[rocq]]. Compare [[sel4]], which proves the binary by translation validation.
- Concepts: [[proof-trust-base]], [[formal-verification]].

## Appears in

- [[rocq-prover]], [[princeton-verified-software-toolchain]], [[usenix-verified-correctness-security-openssl-hmac]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], [[meta-facebookresearch-proofcert]], [[meta-facebookresearch-code-proof]], [[meta-code-proof-everybody]]

## Contradictions / open questions

- Gap: no source states CompCert's current version, its proof scope, or its known bugs. Capture its official pages to fill this.
