---
title: Lean Into Verified Software Development
type: source
created: 2026-12-16
updated: 2026-12-16
author: AWS Open Source Blog (Cedar team)
date: 2024-04-08
source_url: https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/
source_path: raw/aws-lean-verified-software-development.md
source_id: S324
publisher: AWS Open Source Blog
evidence: vendor-measured
tags: [lean, cedar, verification-guided-development, differential-testing, aws]
---

# Lean Into Verified Software Development

> An AWS blog post that explains how the Cedar team used Lean to model and prove parts of Cedar and tested the Rust code against the model.

## Summary

AWS reports it built a formal model of Cedar in Lean over 6 months and proved safety and security properties. The method has two parts. First, a readable executable Lean model with proofs. Second, production Rust code that is tested against the model with millions of random inputs, and a release waits until model, proofs, and tests are current. The post gives line counts: 1,673 Lean model lines, 5,714 Lean proof lines, and 24,915 Rust lines. The hardest proof, validator soundness, took 18 person-days and 4,686 lines. AWS says Lean was fast for testing and proof checking, and that its strict termination checking was a hurdle. The numbers are AWS's own and the post is a blog, not a measured study.

## Key points

- Example property: `forbid_trumps_permit`. A satisfied `forbid` policy always gives `deny`.
- Lean evaluates a test input in 5 microseconds on average, Rust in 7. Checking all proofs and compiling models takes 185 seconds; Rust compile and test takes 45 seconds.
- Why Lean, per AWS: fast runtime, libraries, small trusted base.
- Challenge: termination checking forced custom set and map types.
- Tips: expect a steep learning curve, start simple, stay flexible.

## Practical takeaways

- For a small, security-critical component (an authorization engine, a parser), write a short executable model and prove its key properties. Test the production code against the model with random differential tests in nightly CI. Block a release if either is out of date.

## Entities

[[aws]], [[cedar]], [[lean]]

## Concepts

[[formal-verification]], [[specification-gap]], [[secure-development-lifecycle]], [[proof-trust-base]]

## Notable claims & data

- Proofs cover the Lean model. The Rust code is checked by testing, not proof, so Rust-level bugs are not excluded by the proofs.

## Connections

Deeper Cedar sources: [[arxiv-built-cedar-verification-guided-approach]], [[aws-built-cedar-automated-reasoning-differential-testing]], [[lean-powers-secure-software-aws-cedar-s]], [[github-cedar-spec-cedar-definitional-model-proofs-differential]]. Dafny at AWS: [[aws-formally-verified-cloud-scale-authorization]].
