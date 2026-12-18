---
title: Dafny
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, dafny, smt, aws, authorization]
---

# Dafny

> Dafny is a language with built-in specifications. Its verifier uses Boogie and the Z3 solver. AWS uses it for authorization code.

## Overview

A Dafny program carries preconditions, postconditions, loop invariants, and termination measures. It compiles to C#, Java, JavaScript, Go, or Python. `dafny build` and `dafny run` verify first unless `--no-verify` is set ([[dafny-dafny-reference-manual]], `docs`).

## Key facts

- The manual names Dafny 4.0 (February 2023) as the latest major version. The site serves "latest" ([[dafny-dafny-reference-manual]]).
- Places where a "verified" Dafny program may rest on an unchecked claim: `assume`, `{:axiom}`, `{:extern}`, `{:verify false}`, a lemma with no body, and `expect` placed before the matching `assert` ([[dafny-dafny-reference-manual]]).
- AWS AuthV2 (a pseudonym) is an authorization engine invoked 1 billion times per second. It is Dafny compiled to Java: 15,878 Dafny lines, 3,303 Java lines, 52 lemmas about the specification ([[aws-formally-verified-cloud-scale-authorization]], `peer-reviewed`).
- AuthV2 deployed in early 2024. AWS reports average latency down 65% across services. Shadow testing found 7 mismatches, all in the specification, none in tools or proofs ([[aws-formally-verified-cloud-scale-authorization]]).
- Proof brittleness delayed deployments by up to 14 days ([[aws-formally-verified-cloud-scale-authorization]]).
- Cedar began as a Dafny model of the authorizer. The 2023 post says the proof covers the Dafny model, and testing links it to Rust ([[aws-built-cedar-automated-reasoning-differential-testing]], `vendor-measured`). Later Cedar work moved to [[lean]].
- The SampCert deployment path goes from Lean to Dafny to Python ([[arxiv-verified-foundations-differential-privacy]], `peer-reviewed`).
- The Vero benchmark builds repositories from Dafny, Verus, Python, and Coq sources ([[arxiv-vero-can-ai-agents-build-formally-verified]], `preprint`).

## Relationships

- Used by [[aws]] and [[cedar]]. Alternatives: [[lean]], [[verus]].
- Concepts: [[formal-verification]], [[proof-trust-base]], [[specification-gap]].

## Appears in

- [[dafny-dafny-reference-manual]], [[aws-formally-verified-cloud-scale-authorization]], [[arxiv-verified-foundations-differential-privacy]], [[arxiv-vero-can-ai-agents-build-formally-verified]]

## Contradictions / open questions

- The manual is dated 2023. The wiki has no source on Dafny releases after 4.0.
