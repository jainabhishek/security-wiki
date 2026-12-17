---
title: "How we built Cedar with automated reasoning and differential testing"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mike Hicks
date: 2023-05-10
source_url: https://www.amazon.science/blog/how-we-built-cedar-with-automated-reasoning-and-differential-testing
source_path: raw/aws-built-cedar-automated-reasoning-differential-testing.md
source_id: S355
publisher: Amazon Science
evidence: vendor-measured
edition: Cedar as described in May 2023 (Dafny model and Rust implementation)
tags: [cedar, dafny, differential-testing, authorization, aws]
---

# How we built Cedar with automated reasoning and differential testing

> An AWS engineer explains how Cedar's authorization engine is proved correct in a Dafny model and then checked against the Rust code with differential random testing.

## Summary

AWS calls its method verification-guided development. Step one: model the authorization engine and validator in Dafny and prove properties. Step two: feed the same random inputs to the Dafny model and the Rust code, and compare the answers. The post shows one buggy engine version that Dafny rejects, then the fix. It reports test volume (about 100 million tests, 6 hours nightly) and bugs found. AWS reports these results about its own system; the post gives the method but no independent check.

## Key points

- Two proved properties: explicit permit, and forbid overrides permit.
- The buggy `isAuthorized` allowed a request with no applicable permit policy. Dafny failed the lemma `AllowedIfExplicitlyPermitted` until the check `f == {} && p != {}` was added.
- The validator soundness proof found "a number of subtle bugs" in the validator's design.
- The proof covers the Dafny model. The link to the Rust code is evidence from testing, not a proof.
- DRT used `cargo fuzz` with custom generators. It found bugs in the parser, in missing-data handling, in namespace prefixes, and in the external `ipnet` package.
- The authorizer model has about one-sixth of the lines of the production code.

## Practical takeaways

- When a proof covers a model, test the real code against the model with differential tests. Run them nightly in CI, as AWS does.
- Write the key access-control rules as short named properties (for example "deny wins over allow"). Test them first, even if you never use Dafny.
- Build input generators that produce related inputs (a policy that mentions the same names as the request). Plain random input misses core logic.
- Say "proved on the model, tested on the code" in reports. Do not say "the code is verified".

## Entities

[[cedar]], [[aws]].

## Concepts

[[formal-verification]], [[fuzzing]], [[specification-gap]], [[repository-access-control]].

## Notable claims & data

- About 100 million total tests at time of writing (2023). Six hours of DRT each night.
- AWS reports the one-sixth line-count ratio between the Dafny model and the Rust code for the authorizer.
- This post is from 2023 and describes the Dafny-based process. Later Cedar sources may describe changes; see [[lean-powers-secure-software-aws-cedar-s]] and [[arxiv-built-cedar-verification-guided-approach]].

## Connections

The short version of [[arxiv-built-cedar-verification-guided-approach]]. Extended by [[github-cedar-spec-cedar-definitional-model-proofs-differential]] (the spec repo) and [[aws-formally-verified-cloud-scale-authorization]].
