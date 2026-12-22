---
title: AWS
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
tags: [vendor, formal-verification, cedar, lean, rust]
---

# AWS

> Amazon Web Services. In this wiki it is the main industry user of proofs on production code: authorization, crypto, and the Rust standard library.

## Overview

AWS publishes both peer-reviewed papers and vendor posts. Its proof claims name Dafny, Lean, Verus, CBMC, SAW, and HOL Light. Each claim covers a model, not all of the running service, unless the source says otherwise.

## Key facts

- Cedar: a Dafny model proved "forbid overrides permit" and caught a bug in `isAuthorized`. The proof covers the Dafny model. The link to the Rust code is testing evidence ([[aws-built-cedar-automated-reasoning-differential-testing]]).
- Cedar later moved to Lean. AWS reports a Lean test input takes 5 microseconds on average, Rust 7 ([[aws-lean-verified-software-development]]).
- Authorization in Dafny: 52 lemmas on the specification and 15,878 lines of Dafny. Shadow testing found 7 mismatches, all in the specification ([[aws-formally-verified-cloud-scale-authorization]]).
- IAM engine, Verus (2026-12-10): AWS reports over a billion decisions per second. Verus proofs link the Rust code to a model ([[aws-formally-verifying-authorization-decisions-verus]]).
- CBMC on the Encryption SDK for C found 83 issues, 57 of them null-pointer dereferences ([[aws-code-level-model-checking-software-development-workflow]]).
- s2n proofs ran in CI 956 times and needed 3 manual updates ([[link-continuous-formal-verification-amazon-s2n]]).
- AWS-LC proves a subset of algorithms. It moves toward `s2n-bignum` (HOL Light) and CBMC ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- Rust standard library: AWS reports 57 soundness issues and 20 CVEs in three years ([[aws-verify-safety-rust-standard-library]]).
- Project C2 (2026-11-30): AWS reports over 800 bugs in 22 open-source projects. They are reliability and concurrency bugs, not security vulnerabilities ([[aws-project-c2-new-aws-technique-spots-rare]]).
- Amazon funds the Lean FRO and calls it the largest donation in FRO history. It gives no amount ([[aws-amazon-investing-lean-focused-research-organization]]).

## Relationships

- Tools: [[cedar]], [[verus]], [[cbmc]], [[saw-and-cryptol]], [[dafny]], [[lean]], [[kani]].
- Concepts: [[formal-verification]], [[rust-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]].
- Partners: [[galois]], [[lean-fro]]. Peers: [[microsoft]], [[google]].

## Appears in

- [[aws-built-cedar-automated-reasoning-differential-testing]]
- [[aws-formally-verified-cloud-scale-authorization]]
- [[aws-formally-verifying-authorization-decisions-verus]]
- [[aws-code-level-model-checking-software-development-workflow]]
- [[aws-lean-verified-software-development]]
- [[aws-lc-verification-specs-proofs-aws-libcrypto]]
- [[aws-verify-safety-rust-standard-library]]
- [[aws-project-c2-new-aws-technique-spots-rare]]
- [[aws-project-c2-product-page]]
- [[aws-amazon-investing-lean-focused-research-organization]]
- [[github-cedar-spec-cedar-definitional-model-proofs-differential]]

## Contradictions / open questions

- Rust standard library counts: the AWS post says 57 soundness issues and 20 CVEs. A 2026 paper says over 74 and 18. The periods differ ([[aws-verify-safety-rust-standard-library]], [[arxiv-verifying-rust-standard-library]]).
- Cedar differential-test timing: 5 and 7 microseconds in the Lean page, medians 6 and 10 in the FSE paper ([[aws-lean-verified-software-development]]).
- "Verified with SAW" needs scope, because AWS-LC moved part of its proofs to other tools ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- Project C2 uses "proof" with no Lean version, property, or assumptions stated ([[aws-project-c2-new-aws-technique-spots-rare]]).
