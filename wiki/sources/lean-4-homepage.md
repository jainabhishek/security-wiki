---
title: Lean 4 homepage (lean-lang.org)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: unknown
source_url: https://lean-lang.org/
source_path: raw/lean-4-homepage.md
source_id: S296
publisher: Lean FRO
evidence: vendor-claim
edition: live page read 2026-12-16 (news through December 2026)
models: []
as_of:
status:
superseded_by: []
tags: [lean, homepage, news, mathlib]
---

# Lean 4 homepage (lean-lang.org)

> The Lean FRO's front page: how Lean describes itself, its use cases, quotes from users, and a dated list of 2026 news items.

## Summary

The page presents Lean as a programming language and proof assistant for verified software and formal mathematics. It names tactics such as `grind` and `bv_decide`, use cases (Mathlib, Aeneas, Tau Ceti, the Fermat's Last Theorem project), and quotes from Terence Tao, Harmonic, Google DeepMind, and AWS. It lists Lean news from October to December 2026. These are the Lean FRO's own reports. Under the wiki's rules, treat them as `vendor-claim` unless the primary source is read.

## Key points

- The page says Lean's "minimal trusted kernel" gives correctness guarantees. This claim has no scope (no version, no property). See [[lean-validating-lean-proof]] for the scoped version.
- Lean supports both proofs and programs: a proof lives in the same language as the code. The sample theorem `route_closed` proves a property of a tiny HTTP route table.
- Mathlib has over a million lines of formalized mathematics.
- Emina Torlak (AWS) says Lean is the core verification technology behind Cedar.
- News the page reports for late 2026: AWS Project C2 and Greenlight on Lean; &Truth with $70M seed funding for Lean software verification; Signal Shot (Beneficial AI Foundation) at 80% completion; OpenAI, Axiom, and Google DeepMind results in Lean. Lean-verified claims in these items are not checked here.

## Practical takeaways

None directly. For a team: treat the homepage as a map of the ecosystem. Read the Lean reference pages ([[lean-language-reference]], [[lean-validating-lean-proof]]) before you rely on a proof.

## Entities

[[lean]], [[lean-fro]], [[aws]], [[google-deepmind]], [[openai]], [[anthropic]], [[axiom-math]], [[harmonic]], [[aeneas]], [[cedar]].

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]].

## Notable claims & data

- "Verified" claims in the news list (Riemann Hypothesis, Signal verification, quantum circuits) are the Lean FRO's summaries of others' work. None names a Lean version, checker, or specification on this page. Apply the wiki's "verified" rule before reuse.
- The page does not mention the 2026 Lean kernel bug.
- News is time-scoped. The page is a snapshot of 2026-12-16.

## Connections

Funding context: [[aws-amazon-investing-lean-focused-research-organization]]. Cedar: [[lean-powers-secure-software-aws-cedar-s]]. Aeneas: [[aeneas-verification-framework-rust-github-repo]]. Manual: [[lean-language-reference]]. Learning guides: [[lean-theorem-proving-lean-4]], [[lean-functional-programming-lean]], [[lean-verifying-imperative-programs-mvcgen]].
