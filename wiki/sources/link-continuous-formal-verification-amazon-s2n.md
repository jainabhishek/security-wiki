---
title: Continuous Formal Verification of Amazon s2n
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrey Chudnov and others (AWS, Galois)
date: 2018
source_url: https://link.springer.com/chapter/10.1007/978-3-319-96142-2_26
source_path: raw/link-continuous-formal-verification-amazon-s2n.md
source_id: S327
publisher: CAV 2018 (LNCS, pp. 430-446)
evidence: peer-reviewed
tags: [s2n, saw, cryptol, coq, tls, hmac, continuous-verification]
---

# Continuous Formal Verification of Amazon s2n

> A CAV 2018 case study on proofs of the s2n TLS library that re-run in CI on every change.

## Summary

The authors proved s2n's HMAC, DRBG, and TLS handshake code. For HMAC the proof chains a Coq proof that HMAC is a pseudorandom function, a Cryptol specification, and a SAW proof that the C code matches the Cryptol spec. SAW uses bounded symbolic execution and SAT and SMT solvers. The proofs run in s2n's Travis CI on every push and pull request and gate the build badge. Since November 2016 they ran 956 times and needed three manual updates. HMAC and DRBG each took about 3 months, the handshake 8 months. The handshake proof found a real bug. The proofs assume the hash functions are correct and use bounded sizes, so they stop short of full proof for large inputs.

## Key points

- The proof assumes correct hash implementations (they are replaced by specs). Large message sizes are sampled, not fully proved.
- CI: six hash configurations, three key sizes, six message sizes each; average 10 minutes, kept well under Travis's 60-minute limit.
- Negative tests patch the code with realistic bugs (broken side-channel mitigation, extra cork calls, early CCS, an incomplete-handshake bug) and check the proof fails.
- The TLS proof shows a simulation against a hand-written RFC spec for a subset of TLS 1.2. It assumes the RFC itself is secure.
- Proof updates are needed only when interfaces or state that matters change. Unrelated struct fields do not break proofs.
- Authors say generated verified code (Everest, HACL*) did not meet AWS size and speed limits for the whole TLS stack at the time.

## Practical takeaways

- Make proofs a CI job that blocks merges, keep each run well under your CI time limit, and add negative tests that inject known bugs to prove the proof can fail.
- Track proof metrics (lines covered, number of re-runs) so teams see the value.
- Write down which components your proof assumes (here the hash functions) and review that list.

## Entities

[[aws]], [[galois]], [[saw-and-cryptol]], [[rocq]]

## Concepts

[[formal-verification]], [[verified-cryptography]], [[ci-cd-security]], [[specification-gap]]

## Notable claims & data

- Proof covers the C code compiled through LLVM as modeled. It covers a TLS 1.2 subset, not TLS 1.3.
- The paper treats side channels only through negative tests and assumptions, not through a proof.

## Connections

Tool background: [[galois-saw-software-analysis-workbench]]. The security proof it links to: [[usenix-verified-correctness-security-openssl-hmac]]. Related: [[aws-code-level-model-checking-software-development-workflow]], [[aws-lc-verification-specs-proofs-aws-libcrypto]].
