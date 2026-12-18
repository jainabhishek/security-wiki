---
title: Formally verified cloud-scale authorization (Dafny, AWS)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Aleks Chakarov, Jaco Geldenhuys, Matthew Heck, Mike Hicks, Rustan Leino, Emina Torlak, Neha Rungta, and others
date: 2025
source_url: https://www.amazon.science/publications/formally-verified-cloud-scale-authorization
source_path: raw/aws-formally-verified-cloud-scale-authorization.md
source_id: S288
publisher: Amazon Science; ICSE 2025
evidence: peer-reviewed
edition: AuthV2 (pseudonym), deployed early 2024
models: []
as_of:
status:
superseded_by: []
tags: [dafny, aws, authorization, shadow-testing, java]
---

# Formally verified cloud-scale authorization (Dafny, AWS)

> An ICSE 2025 paper on how AWS replaced its authorization engine with a Dafny-proved version that matches the old engine's behavior and runs faster.

## Summary

AWS rewrote its authorization engine, invoked 1 billion times per second, in Dafny and proved it correct against an executable specification. A custom compiler turns the Dafny into readable Java. The team tested the specification against the old engine with differential tests and with shadow testing on production traffic. AWS deployed AuthV2 in early 2024 and reports average latency down 65% across all services (69% on four high-traffic services). The paper shows what a proof effort needs beyond a verifier: a trustworthy spec, a compiler people accept, and stable proofs.

## Key points

- Four phases: specification, proved implementation, idiomatic Java generation, validation under deployment conditions. Effort split evenly across three areas.
- 52 lemmas proved about the specification, including "Deny Trumps Allow". Dafny size: 15,878 lines (11,570 specification and proofs; 2,751 implementation); generated Java 3,303 lines.
- Shadow testing found 7 mismatches, all in the specification. None came from the tools or the proofs.
- Proof brittleness delayed deployments by up to 14 days. Fixes: central cloud verification (30 minutes to under 10), CI brittleness checks, and proof refactoring.
- Performance on four services: average latency down 69%, P99 down 83%, P99.9 down 85%.

## Practical takeaways

- Before you trust a proof, test the specification against the real system. AWS found 13 spec differences with differential testing before any proof work mattered, and 7 more in shadow mode.
- Run a candidate replacement as a shadow next to the old system on production traffic, and compare outputs. Raise the sample rate in steps (AWS went from 0.1% to 100%). Keep the old system as a shadow for a month after launch.
- If you use SMT-based provers, add a CI check for proof stability and review the report in pull requests.
- Keep generated code readable, so that people who do not know the proof language can review it.

## Entities

[[aws]], [[dafny]], [[cedar]].

## Concepts

[[formal-verification]], [[specification-gap]], [[proof-trust-base]], [[secure-code-review]].

## Notable claims & data

- Scope of the proof (Dafny, version not stated in the text read): the Dafny implementation meets the Dafny specification, under the assumptions of about 1,500 lines of axiomatized Java library models. It does not prove that the specification matches AuthV1. It does not prove the DafnyLite compiler correct. The authors cover those gaps with testing and review.
- Shadow-test volume: "1015" production samples in the extracted text; probably 10^15 with a lost superscript. Check the PDF before quoting.
- Absolute performance figures are not published.

## Connections

Compare [[arxiv-built-cedar-verification-guided-approach]]: Cedar proves a Lean model and tests the Rust code, while AuthV2 proves the implementation and compiles it. The paper says its approach gives higher assurance, with the compiler as an extra assumption. See also [[lean-powers-secure-software-aws-cedar-s]] and [[aws-amazon-investing-lean-focused-research-organization]].
