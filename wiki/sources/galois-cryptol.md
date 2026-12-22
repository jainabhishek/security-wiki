---
title: Cryptol (Galois docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Galois
date: unknown
source_url: https://tools.galois.com/cryptol
source_path: raw/galois-cryptol.md
source_id: S346
publisher: Galois
evidence: docs
edition: docs site at capture time; no Cryptol or SAW version shown
tags: [cryptol, saw, galois, cryptography, executable-specification, equivalence]
---

# Cryptol (Galois docs)

> Documentation home for Cryptol, a language for executable crypto specifications, and for its partner tool SAW, which proves C, Java, or Rust code equal to such a spec.

## Summary

Cryptol lets you write a crypto algorithm as an executable mathematical spec. You can test it, generate test vectors, and prove theorems about it. SAW (Software Analysis Workbench) uses symbolic execution and SAT or SMT solvers to prove that a C, Java, or Rust implementation matches the spec. Galois reports use on AES, SHA, and ECDSA, on libgcrypto and Bouncy Castle, and on the s2n HMAC with Amazon. The pages give no version numbers and no proof statistics. The claims are Galois's own.

## Key points

- Cryptol specs are executable, testable, and provable (Cryptol page, "How does it work?").
- SAW proves equivalence between a Cryptol spec and an implementation in C or Java. It also lists Rust (SAW page).
- SAW runs code on symbolic inputs and unrolls loops. The page says this suits bounded loops such as those in crypto.
- SAWScript scripts the proofs. An RPC API and a Python library (`saw-client`) exist.
- Reported uses: AES, SHA, ECDSA; libgcrypt; Bouncy Castle; HMAC in s2n with Amazon.
- Open source: first fully public Cryptol version in 2014; a `cryptol-specs` repository holds traditional and post-quantum specs.

## Practical takeaways

- If you maintain crypto code, write the algorithm as a Cryptol spec, and check your implementation against it with SAW in CI. Bounded loops make this tractable.
- Reuse specs from `cryptol-specs` instead of writing your own. A wrong spec gives a meaningless proof.
- State the scope with each result: the SAW version, the compiler output that was analyzed, the input lengths covered, and the assumptions. The AWS-LC repository shows how.

## Entities

[[saw-and-cryptol]], [[galois]], [[aws]]

## Concepts

[[verified-cryptography]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- The pages state "Cryptol and SAW have been used in national security, fintech, and cloud computing" with no named case besides s2n HMAC. Treat as a vendor claim.
- SAW lists Rust support. The page gives no scope for it. This capture did not test it.
- The Cryptol page says "Last updated 1 year ago", so it may lag the tool.

## Connections

- Used by [[aws-lc-verification-specs-proofs-aws-libcrypto]], which records caveats for each SAW proof.
- Extends [[link-continuous-formal-verification-amazon-s2n]], the s2n verification work.
- Related to [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], another Galois verification effort.
