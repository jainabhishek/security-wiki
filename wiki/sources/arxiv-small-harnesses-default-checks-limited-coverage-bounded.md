---
title: "Small Harnesses, Default Checks, Limited Coverage: Bounded Model Checking in Practice"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Kevin Kolyakov, Ricardo Calvo, James C. Davis, Paschal C. Amusuo
date: 2026-11-14
source_url: https://arxiv.org/abs/2611.19267
source_path: raw/arxiv-small-harnesses-default-checks-limited-coverage-bounded.md
source_id: S310
publisher: arXiv (University of Waterloo, Purdue University)
evidence: preprint
edition: arXiv v1, 2026-11; CBMC v6.x and Kani as studied
tags: [bounded-model-checking, cbmc, kani, harness, specification-errors, empirical-study]
---

# Small Harnesses, Default Checks, Limited Coverage: Bounded Model Checking in Practice

> An empirical study of 2,005 CBMC and Kani verification artifacts in 24 open-source projects: what teams check, how they set bounds, and where the checks fall short.

## Summary

The authors studied how teams use bounded model checking (BMC) on C and Rust code. Harnesses are small (median 7 lines). Teams mostly use the tool's default checks, add custom assertions, and set loop bounds and function models. Most artifacts finish fast, with median coverage of 98% inside their scope. Coverage of the whole repository drops as the project grows.

The key warning: 35 harnesses across ten projects had specification errors, and 34 of them still passed verification. A passing BMC run guarantees only what the properties, bounds, and models say.

## Key points

- Dataset: 2,005 artifacts, 24 projects (12 CBMC with 1,320 artifacts, 12 Kani with 685 artifacts).
- Defaults dominate: 96.9% of CBMC and 100% of Kani default checks are on; non-default checks 52.8% and 0%.
- 12 categories of custom property. All Kani projects and 83% of CBMC projects use custom properties.
- 63% of harnesses set input preconditions, 54% set loop bounds, 31.2% use function models.
- 97.2% of artifacts complete within limits; median artifact coverage 98%.
- FreeRTOS uses CBMC v5.95.1, so it misses defaults added in v6.0.0.
- AI help appears in only 5.2% of artifacts.

## Practical takeaways

- Write down, per harness, the bounds, preconditions, and function models. Each one limits what the proof covers.
- Turn on the non-default checks that fit your code (memory leaks, enum range checks) and keep tool versions current.
- Test every harness for vacuity: check that the assertions can fail (mutation testing) and that the assumptions allow some input.
- Track coverage across the whole repository. Per-harness coverage hides which modules have no proofs.
- Review AI-written harnesses and specifications by hand. A passing run does not show the property is the intended one.

## Entities

[[cbmc]], [[kani]], [[aws]], [[rust-verification]]

## Concepts

[[formal-verification]], [[specification-gap]], [[rust-verification]], [[memory-safety]], [[ai-assisted-formal-verification]], [[verified-cryptography]]

## Notable claims & data

- Results are descriptive, for projects that use CBMC or Kani. They do not prove that the projects are correct.
- LLM-assisted classification of properties and errors may be imperfect, the authors say.
- Preprint, not peer reviewed.

## Connections

- [[arxiv-kani-model-checker-rust]]: the Kani tool paper.
- [[arxiv-much-can-you-trust-lean-4-hardware]]: also shows green results cover less than the headline suggests.
