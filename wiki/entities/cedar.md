---
title: Cedar
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, authorization, lean, aws, differential-testing]
---

# Cedar

> Cedar is AWS's open-source authorization policy language. Its team proves a Lean model and tests the Rust code against it.

## Overview

AWS calls the method verification-guided development. The team proves properties of a small Lean model, then runs differential random testing (DRT) to check that the Rust code and the model agree ([[arxiv-built-cedar-verification-guided-approach]], `peer-reviewed`). The proofs cover the model. The link to Rust is evidence from testing, not a proof ([[github-cedar-spec-cedar-definitional-model-proofs-differential]], `docs`).

## Key facts

- Proved properties: forbid trumps permit, default deny, explicit allow, order independence, sound slicing, validation soundness, termination ([[arxiv-built-cedar-verification-guided-approach]]).
- Size: Lean model 1,673 lines, Lean proofs 5,714, Rust production 15,693. Proof checking takes about 3 minutes ([[arxiv-built-cedar-verification-guided-approach]]).
- Bugs: 4 found while writing proofs, 21 by DRT and property tests. Testing missed a non-termination bug that only the termination proof exposed ([[arxiv-built-cedar-verification-guided-approach]]).
- The 2023 version used a Dafny model and about 100 million tests over 6 hours nightly ([[aws-built-cedar-automated-reasoning-differential-testing]], `vendor-measured`).
- The Lean FRO reports that no Cedar version ships unless model, proofs, and tests are current ([[lean-powers-secure-software-aws-cedar-s]], `vendor-claim`).
- Kani checks parts of the Rust code ([[arxiv-kani-model-checker-rust]]). AWS IAM uses [[verus]] proofs for a separate engine ([[aws-formally-verifying-authorization-decisions-verus]]).
- Cedar's Lean model includes a type checker with a soundness proof and a symbolic compiler to SMT ([[github-cedar-spec-cedar-definitional-model-proofs-differential]]).

## Relationships

- Org: [[aws]]. Proved in [[lean]] (earlier [[dafny]]). Checked with [[kani]].
- Concepts: [[formal-verification]], [[specification-gap]], [[fuzzing]].

## Appears in

- [[arxiv-built-cedar-verification-guided-approach]], [[aws-built-cedar-automated-reasoning-differential-testing]], [[aws-lean-verified-software-development]], [[github-cedar-spec-cedar-definitional-model-proofs-differential]], [[lean-powers-secure-software-aws-cedar-s]], [[aws-formally-verified-cloud-scale-authorization]]

## Contradictions / open questions

- Rust size: 15,693 production lines in the paper (2024-07-01) and 24,915 Rust lines in the AWS blog (2024-04-08). The sources do not explain the gap ([[arxiv-built-cedar-verification-guided-approach]], [[aws-lean-verified-software-development]]).
- Test time per case: the Lean FRO page says 5 and 7 microseconds (Lean, Rust). The paper reports medians of 6 and 10 ([[lean-powers-secure-software-aws-cedar-s]], [[arxiv-built-cedar-verification-guided-approach]]). This follows a capture-agent report; the paper's raw text is the one to trust.
