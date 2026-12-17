---
title: Proving libcrux-ml-kem Against FIPS 203 With Aristotle
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harmonic
date: 2026-12-08
source_url: https://www.harmonic.fun/news/libcrux-ml-kem-verification/
source_path: raw/harmonic-proving-libcrux-ml-kem-against-fips-203.md
source_id: S370
publisher: Harmonic
evidence: vendor-claim
edition: FIPS 203 (ML-KEM-768), FIPS 202; libcrux version and Lean version not stated
tags: [aristotle, harmonic, ml-kem, libcrux, fips-203, lean, post-quantum, rust]
---

# Proving libcrux-ml-kem Against FIPS 203 With Aristotle

> A Harmonic post that claims its AI prover Aristotle proved two ML-KEM-768 functions in a Rust library correct against Lean versions of FIPS 203.

## Summary

Harmonic reports that Aristotle wrote Lean specifications of FIPS 202 and FIPS 203 and proved properties of `libcrux_ml_kem::mlkem768::portable::encapsulate` and `decapsulate`. The post states that both functions are safe for all inputs of the stated sizes and return what the Lean spec of Algorithms 17 and 18 returns. It adds a corollary that encapsulate and decapsulate agree on the key, plus lemmas for the SHA3 functions in `libcrux-sha3`. Scope: ML-KEM-768 and the `portable` code path only. The post gives no Lean version, no Rust model, no checker name, and no assumptions. Outside parties can only check the claim by opening the linked Aristotle project.

## Key points

- Property 1: for every 1184-byte `ek` and 32-byte `m`, `encapsulate` is safe and equals Algorithm 17 of FIPS 203.
- Property 2: for every 2400-byte `dk` and 1088-byte `c`, `decapsulate` is safe and equals Algorithm 18, including the implicit-reject key.
- Corollary: for an honest encapsulator, both sides derive the same shared key.
- Lemmas: safety and correctness of `libcrux-sha3` functions (sha256, sha512, shake256, and four shake128 functions).
- Scope: ML-KEM-768 and the `portable` implementation. Other parameter sets and SIMD paths are not covered.
- Motivation: an NSA announcement (December 2026) and a White House executive order (June 2026) on post-quantum migration.

## Practical takeaways

- When a vendor says a crypto function is "proved", ask for: the prover and version, the spec (here FIPS 203 in Lean), the code path (here `portable`, ML-KEM-768), and the assumptions about the Rust semantics. This post gives only the first two partly.
- Do not treat this post as a clearance of `libcrux-ml-kem` for production. Check the library's own verification record (Cryspen) for the full scope.
- If you plan the move to post-quantum crypto, use libraries with named proofs and read the scope table before you rely on a claim.

## Entities

[[harmonic]], [[aristotle]], [[lean]]

## Concepts

[[verified-cryptography]], [[ai-assisted-formal-verification]], [[rust-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Vendor claim: the proofs exist. The post links to an Aristotle project that this capture did not open.
- The "Never describe code as verified" rule applies: the scope is two functions of one parameter set and one code path.
- The post names a Cryspen page as prior verification work on `libcrux-ml-kem`. This capture did not read it.
- No Lean version is given. The 2026 Lean kernel bug means the Lean version and checker matter for this claim.

## Connections

- Extends [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], the announcement that Aristotle moves into software and hardware verification.
- Related to [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]] and [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], other verification of Rust crypto against standards.
- Related to [[lean-postmortem-kernel-soundness-bug-14576]], which explains why the Lean version matters.
