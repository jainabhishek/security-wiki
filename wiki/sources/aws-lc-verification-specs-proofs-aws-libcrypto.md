---
title: "aws-lc-verification: specs and proofs for AWS libcrypto"
type: source
created: 2026-12-16
updated: 2026-12-16
author: AWS (awslabs contributors)
date: unknown
source_url: https://github.com/awslabs/aws-lc-verification
source_path: raw/aws-lc-verification-specs-proofs-aws-libcrypto.md
source_id: S338
publisher: AWS (awslabs, GitHub)
evidence: docs
edition: master branch at capture time; SAW, NSym, Coq, and Clang 10/14 versions as in the README
tags: [aws-lc, cryptography, saw, cryptol, nsym, coq, caveats, assumptions]
---

# aws-lc-verification: specs and proofs for AWS libcrypto

> The proof repository for AWS-LC. Its caveat table is a model of how to state what a crypto proof covers and what it assumes.

## Summary

The README says only a subset of AWS-LC algorithms is formally verified, and only on some platforms. Verified items: SHA-2 (384, 512), HMAC with SHA-384, AES-KW(P) 256, and AES-GCM 256. Proofs use SAW with Cryptol specs for C and x86_64, NSym for AArch64, and Coq to check some specs. The README says the team now moves to newer tools: `s2n-bignum` (HOL Light) for assembly and CBMC for C, in `mlkem-native` and `mldsa-native`. The repository keeps its proofs in CI. Each row of the verified-code table carries named caveats, and the README defines each one.

## Key points

- Verified subset: SHA-2 (384, 512), HMAC with SHA-384, AES-KW(P) 256, AES-GCM 256 (README, "Verified Code").
- Compiler: proofs run on Clang 10 output (C) and Clang 10 or 14 output (assembly). Results apply to any compiler that gives semantically equivalent code.
- AES-GCM caveats: whole 16-byte blocks only (`GcmMultipleOf16`), additional data not verified (`GcmADNotVerified`), 12-byte IV and 16-byte tag only (`GcmIV12Tag16`).
- `MemCorrect`: `OPENSSL_malloc` and `OPENSSL_free` are assumed correct. `NoEngine`: only a null `ENGINE*` is verified.
- `ToolGap`: results from two tools are assumed to compose, with parameters flowing correctly between them.
- `ArmSpecGap`: the NSym spec and the SAW spec differ at the top-level loop.
- `SAWBreakpoint` and `GcmWellFoundedInduction`: SAW assumes inductive hypotheses without a well-foundedness check.
- Move to `s2n-bignum` (HOL Light) and CBMC: the new work covers elliptic curves, RSA, and parts of ML-KEM and ML-DSA.

## Practical takeaways

- When you buy or pick a crypto library, ask for a table like this one: algorithm, platform, compiler, and a named caveat for each assumption.
- Check that your build matches the verified build. Here the proofs cover Clang 10 or 14 output on named CPU platforms. A different compiler or flags put you outside the stated scope unless the code is equivalent.
- Do not read "verified" as "all of the library". Here the verified subset is 4 algorithm families of many in AWS-LC.
- Keep proofs in CI, as this repository does. Re-run them on every library change.
- Track the `noinline` and `optnone` patches. The proof depends on how the compiler treats those functions.

## Entities

[[aws]], [[saw-and-cryptol]], [[galois]], [[rocq]], [[cbmc]]

## Concepts

[[verified-cryptography]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Only a subset is verified, on named platforms: SandyBridge+, SandyBridge-Skylake, neoverse-n1, neoverse-v1.
- The repository states that new proof work moved away from SAW and NSym. The old proofs stay in CI.
- The `EC_Fiat_Crypto` caveat says the overall result holds only if `s2n-bignum` also matches the Fiat-Crypto spec. A Fiat-Crypto-only build removes the gap.
- The `ec_scalar_is_zero` override (always returns 0) is a modelling choice. It avoids an infinite loop in SAW and relies on random input in real use.
- This capture read only the README, not `SPEC.md` or the proofs, so it does not check the claims.

## Connections

- Related to [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]], the Lean counterpart of NSym.
- Related to [[hacl-evercrypt-manual]] and [[project-everest]], other verified-crypto projects.
- Related to [[usenix-verified-correctness-security-openssl-hmac]] and [[link-continuous-formal-verification-amazon-s2n]], earlier verification work on HMAC and s2n.
- Related to [[galois-cryptol]], the Cryptol language that supplies the specs.
