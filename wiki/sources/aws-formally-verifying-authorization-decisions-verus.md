---
title: Formally verifying authorization decisions with Verus
type: source
created: 2026-12-16
updated: 2026-12-16
author: Bryan Parno
date: 2026-12-10
source_url: https://www.amazon.science/blog/formally-verifying-authorization-decisions-with-verus
source_path: raw/aws-formally-verifying-authorization-decisions-verus.md
source_id: S369
publisher: Amazon Science
evidence: vendor-claim
edition: Verus version not stated
tags: [verus, aws, iam, authorization, rust, differential-testing, ci]
---

# Formally verifying authorization decisions with Verus

> An AWS post on three IAM components that now carry Verus proofs: the authorization engine, the request-context builder, and a policy analysis service.

## Summary

AWS reports that its IAM authorization engine, written in Rust, has Verus proofs that connect the code to a formal model. The model says what a correct decision is. A proved property: an explicit Deny always beats any Allow. A second component builds the request context from a Smithy API description, and is proved to match an abstract model. A third, an abstract interpreter, answers questions about partial requests and is proved consistent with the engine. AWS reports a 3 times efficiency gain from optimizations, 2 times more from Java to Rust, and zero discrepancies against the old engine on trillions of production requests. No outside party can check these numbers.

## Key points

- Scale: IAM makes over a billion decisions per second. The engine runs "trillions of times a day" (post).
- Proof structure: Verus proofs link the Rust code to a model. "Dozens" of proofs state properties of the model.
- Example property: an explicit Deny from a trusted issuer's matching statement always yields Deny.
- Context builder: fewer than two proof lines per executable line. Verification runs faster than compilation, so it runs in CI.
- Abstract interpreter: partial requests with wildcards; proved to agree with the engine for all of them.
- The model was checked against the previous engine by fuzzing on billions of samples, differential testing, human and AI review, and a comparison on trillions of production requests with zero discrepancies.
- Unverified dependencies stay as assumptions. The post says the checks above build confidence in them.

## Practical takeaways

- Write a short formal spec of "who may do what" for your authorization code. Prove or test the one rule that matters most (deny beats allow).
- Before you replace an authorization engine, run old and new side by side on real traffic and require zero differences. AWS did this at trillions of requests.
- Put proof checks in CI. The post says Verus runs faster than the compiler on the context builder.
- Treat proofs as a safety net that lets you optimize. AWS reports it optimized 3 times after proving.

## Entities

[[aws]], [[verus]], [[cedar]]

## Concepts

[[formal-verification]], [[rust-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Vendor claim: 3 times efficiency from optimization, about 2 times more from Java to Rust, zero discrepancies on trillions of production requests. The post gives no method details or raw data.
- The post names no Verus version, no proof size in lines, and no list of assumptions about unverified dependencies.
- The proof covers the model and the Rust code as stated by the spec. Whether the spec matches customer intent is not proved.
- The related 2019 work is cited in the post as the start of AWS's verification effort.

## Connections

- Extends [[aws-formally-verified-cloud-scale-authorization]], the 2019-era effort that this post updates.
- Confirms the Verus approach in [[acm-verus-practical-foundation-systems-verification]] and [[verus-tutorial-reference]].
- Related to [[github-cedar-spec-cedar-definitional-model-proofs-differential]] and [[arxiv-built-cedar-verification-guided-approach]], the Lean-based Cedar work with the same model-plus-differential-testing pattern.
