---
title: Verified Correctness and Security of OpenSSL HMAC
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lennart Beringer, Adam Petcher, Katherine Q. Ye, Andrew W. Appel
date: 2015-08
source_url: https://www.usenix.org/system/files/conference/usenixsecurity15/sec15-paper-beringer.pdf
source_path: raw/usenix-verified-correctness-security-openssl-hmac.md
source_id: S328
publisher: USENIX Security 2015 (Princeton University; Harvard and MIT Lincoln Laboratory)
evidence: peer-reviewed
edition: OpenSSL 0.9.1c HMAC and SHA-256 (lightly adapted C code)
tags: [coq, vst, compcert, hmac, openssl, verified-cryptography]
---

# Verified Correctness and Security of OpenSSL HMAC

> A 2015 paper that proves, in Coq, that a version of OpenSSL's HMAC with SHA-256 matches the FIPS specs and that the HMAC spec is a pseudorandom function.

## Summary

The authors join three proofs inside Coq. The Foundational Cryptography Framework proves HMAC is a PRF under stated assumptions about the SHA-256 compression function. The Verified Software Toolchain proves the C programs meet API specs derived from FIPS 198-1 and FIPS 180-4. CompCert carries the properties to assembly. Equivalence proofs connect the specs. The authors call it the first machine-checked proof that joins implementation, compiler, and cryptographic security without gaps at the spec interfaces. It does not prove that SHA-256 compression is a PRF, and it excludes side channels. The code is lightly adapted from OpenSSL, not the shipping library as is.

## Key points

- Assumption: the SHA-256 compression function has the PRF property. The paper states it formally and does not prove it.
- Proof size: SHA-256 6,574 Coq lines for 248 C lines; HMAC 2,832 Coq lines for 134 C lines; the PRF proof 472 lines; the glue between the VST and FCF proofs 4,010 lines.
- Not covered: timing and other side channels, fault injection, leaks through dead memory.
- The claim covers functional correctness, which implies no buffer overruns in the proved code.
- The proof covers a specific old OpenSSL version and adapted code, compiled with CompCert for the compiler step.

## Practical takeaways

When you cite "verified crypto", name the artifact: the code version, the compiler, the spec, and what is assumed. Do not read this paper as proof that today's OpenSSL is secure.

## Entities

[[rocq]], [[verified-cryptography]]

## Concepts

[[verified-cryptography]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Tool versions (Coq, VST, CompCert) are not printed in the parts read. The paper predates Coq's rename to Rocq.

## Connections

The s2n proof reuses this security result: [[link-continuous-formal-verification-amazon-s2n]]. Same toolchain: [[princeton-verified-software-toolchain]]. A recent AI effort on OpenSSL proofs: [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]].
