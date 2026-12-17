---
title: When AI Writes the World's Software, Who Verifies It?
type: source
created: 2026-12-16
updated: 2026-12-16
author: Leonardo de Moura
date: 2026-02-28
source_url: https://leodemoura.github.io/blog/2026-2-28-when-ai-writes-the-worlds-software-who-verifies-it/
source_path: raw/lean-when-ai-writes-world-s-software-who.md
source_id: S316
publisher: Leonardo de Moura (personal blog)
evidence: vendor-claim
tags: [lean, formal-verification, ai-code, position-paper, zlib]
---

# When AI Writes the World's Software, Who Verifies It?

> An essay by the Lean FRO chief architect. It argues that AI-written code needs machine-checked proof, and it describes the zlib-to-Lean experiment as early evidence.

## Summary

De Moura argues that AI writes software faster than people can review it, and that tests and review missed bugs such as Heartbleed even at human speed. He proposes proof as "mathematical friction": let AI write fast but require it to prove its work against a human-owned spec. He lists what a platform needs: a small trusted kernel with independent reimplementations, a verifier that is separate from the AI vendor, one language for code and proofs, and rich feedback for AI. He says Lean meets these. As evidence he describes Kim Morrison's experiment, where Claude converted zlib to Lean, passed the test suite, and proved a round trip theorem. He admits zlib is simple and that "the gap between this result and a verified software stack is real." The essay is an advocacy piece by a Lean co-creator who works at AWS.

## Key points

- Argument: a verifier owned by the same vendor as the AI is a conflict of interest. "Independent verification is not a philosophical preference. It is a security architecture requirement."
- Argument: an AI that optimizes for tests can overfit them. The essay claims the Claude C Compiler hard-codes values to satisfy tests. A proof covers all inputs.
- Example: a constant-time property for a TLS library. A timing side channel passes tests and review, but a constant-time proof catches it.
- zlib steps: readable Lean implementation, passes the zlib test suite, theorems proved, optimized version in progress. The capstone theorem needs `hsize : data.size < 1024 * 1024 * 1024`, which the author calls a proof-engineering artifact.
- Veil (Ilya Sergey): a Lean-based distributed protocol verifier with counterexamples and full proofs. It verified Rabia consensus and found an inconsistency in an earlier verification.
- Cited numbers: Google and Microsoft report 25 to 30% of new code is AI generated; a Veracode report that nearly half of AI code fails basic security tests; a $2.41 trillion yearly cost of poor software quality (2022).
- Open question stated: who decides what "correct" means, since a specification encodes values.

## Practical takeaways

- Treat the spec as the asset you review. If AI writes code and proofs, have a human own the statement of what must hold, and review that statement as carefully as security-critical code (see [[specification-gap]]).
- Keep the checker independent of the generator: do not let the same agent write the code, the spec, and the verifier.

## Entities

[[lean-fro]], [[lean]], [[aws]], [[anthropic]], [[claude-code]], [[cedar]], [[microsoft]]

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[ai-generated-code-risks]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- Claude (version not stated) converted zlib to Lean with no special theorem-proving training, per the author. No model ID is printed, so no `models:` field is set.
- The Veracode and 25 to 30% figures are cited from third-party articles, not measured by the author.

## Connections

The zlib result also appears in [[lean-theorem-proving-industry-lean]] and [[lean-scalable-software-verification-lean-4]]. Related AI proof work: [[anthropic-llms-making-formal-software-verification-feasible-much]]. The C compiler claim concerns Anthropic's compiler post, not in this wiki as a source.
