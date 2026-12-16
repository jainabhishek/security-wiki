---
title: HACL* and EverCrypt Manual
type: source
created: 2026-12-16
updated: 2026-12-16
author: HACL*/Project Everest maintainers
date: unknown
source_url: https://hacl-star.github.io/
source_path: raw/hacl-evercrypt-manual.md
source_id: S306
publisher: HACL*/Project Everest
evidence: docs
edition: undated landing page of the manual; no version number
status:
superseded_by: []
tags: [verified-cryptography, f-star, hacl-star, evercrypt, project-everest]
---

# HACL* and EverCrypt Manual

> The landing page of the manual for HACL*, a cryptographic library written in F* and compiled to C. It lists where the code runs in production and warns that the project is still research.

## Summary

HACL* is a cryptographic library that its authors call formally verified. Developers write it in F* and compile it to C. INRIA Paris (Prosecco team), Microsoft Research, and Carnegie Mellon University develop it under Project Everest. EverCrypt is a provider that joins HACL* with ValeCrypt, a set of verified assembly routines. The code ships as C and assembly files. A team can use single components or the whole EverCrypt provider. The page lists production users: Mozilla Firefox's NSS, the Linux kernel, mbedTLS, the Tezos blockchain, the ElectionGuard SDK, and WireGuard. The page also says the projects "remain ongoing research projects".

## Key points

- Source language is F*; output is C plus assembly (Vale). See "A High Assurance Cryptographic Library".
- The page lists six production deployments. It gives no dates, versions, or proof statements for them.
- The manual's table of contents lists these primitives: ChaCha20-Poly1305 (AEAD), SHA-2 and SHA-3, X25519, Ed25519, NaCl Box and SecretBox, HMAC, HKDF, and HMAC-DRBG.
- The manual lists three verified applications: Everest/miTLS, LibSignal*, and MerkleTree.
- This capture covers only the landing page. The sub-pages ("What is verified software?", API pages) were not read.

## Practical takeaways

- If you need a crypto library, check whether your platform already uses HACL* code (NSS, Linux kernel, mbedTLS, WireGuard). Prefer that code over a hand-written routine for the primitives it covers.
- Before you embed HACL* or EverCrypt in a product, contact the maintainers. The page asks integrators to do this.
- Read the "What is verified software?" page of the manual before you claim in a security document that your crypto is verified. State the property, the F* version, and the assumptions (see [[specification-gap]]).

## Entities

[[fstar-and-hacl-star]], [[microsoft]].

## Concepts

[[verified-cryptography]], [[formal-verification]], [[proof-trust-base]].

## Notable claims & data

- The project claims HACL*, Vale, and EverCrypt code is in production in six named systems. This is a project claim; this capture did not check it.
- The page does not say which properties are proved (memory safety, functional correctness, secret independence). The reader must check the manual's sub-pages.

## Connections

- Project-level page: [[project-everest]].
- Same family of work: [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]].
- [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] lists "verified implementations" of crypto primitives as a future way to replace its trusted contracts (section 9). It does not name HACL* in the text that I read.
