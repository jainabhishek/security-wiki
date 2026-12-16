---
title: "Introducing AlphaProof Code: a breakthrough in verifying complex software at depth"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Pushmeet Kohli and Swarat Chaudhuri (Google DeepMind)
date: 2026-11-10
source_url: https://deepmind.google/blog/introducing-alphaproof-code/
source_path: raw/deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so.md
source_id: S365
publisher: Google DeepMind
evidence: vendor-claim
edition: libsignal as verified in the November 2026 paper (v0.105.4); Lean version not stated
models: [Gemini Carbon]
as_of: 2026-11-10
status:
superseded_by: []
tags: [alphaproof-code, signal, libsignal, lean, deepmind, gemini]
---

# Introducing AlphaProof Code: a breakthrough in verifying complex software at depth

> DeepMind's blog announcement that AI agents proved security properties of the compiled code of the Signal protocol in Lean.

## Summary

DeepMind says it guided AI agents to prove key security properties of the actual code of the Signal protocol, which protects messages in Signal and Google Messages. The tool is AlphaProof Code, a multi-LLM agent framework. Humans and AI write the formal specifications, and human experts review every one. Agents powered by Gemini Carbon then wrote the proofs: over six million lines of Lean. Agents flagged about one percent of the codebase for human review. DeepMind reports the process took four weeks. It tested the setup by putting two previously fixed bugs back into an isolated copy of Signal's code. In both cases, the system produced a machine-checked proof that the buggy version is insecure. The blog calls it the first verification of a widely deployed cryptographic protocol implementation, by any method.

## Key points

- **Claim of firsts.** First time AI formally verified a widely deployed cryptographic protocol at this depth; first verification of the implementation of such a protocol "by any method, with or without AI" (DeepMind's claim).
- **Human role.** Humans decide what to prove. Experts review every specification.
- **Agents.** Powered by Gemini Carbon; over six million lines of Lean.
- **Human review load.** About one percent of the codebase flagged by agents for a second look.
- **Time.** Four weeks.
- **Property example.** Messages stay protected before and after a device is briefly compromised, down to the exact code that runs on devices.
- **Bug check.** Two re-introduced, previously fixed bugs: machine-checked proofs that the buggy versions are insecure.
- **Release.** Verification artifacts open-sourced at `google-deepmind.github.io/code-verification`.
- **Quote.** Signal CTO Ehren Kret welcomes the work and the automatic translation of live code into Lean theorems.

## Practical takeaways

- Use the blog only as a pointer. The paper holds the scope and assumptions ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- For your own protocol code, copy the control: re-inject two old, fixed bugs and check that the proof fails. This tests whether the specification is strong.
- Do not tell customers that Signal or any app is "proved secure" on the basis of this post. The paper limits the result to one build of a command-line harness around `libsignal`, one-to-one sessions, and listed assumptions.

## Entities

[[google-deepmind]], [[google]], [[lean]], [[alphaproof-code]], [[codemender]].

## Concepts

[[ai-assisted-formal-verification]], [[protocol-verification]], [[verified-cryptography]], [[formal-verification]], [[specification-gap]].

## Notable claims & data

- Model-scoped claim: the proofs came from Gemini Carbon agents. The blog gives no API model ID.
- The blog says "mathematically proving code runs correctly without flaws". That wording is stronger than the paper, which lists assumptions, a trusted computing base, and uncovered scenarios. For the exact scope, use the paper.
- "Four weeks" and "one percent" are DeepMind's figures. The paper adds: a team of five, and about 6.5 million lines of proof.

## Connections

- Full technical paper: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]].
- Signal-related sources: [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]].
- Comparable AI-proof results: [[anthropic-llms-making-formal-software-verification-feasible-much]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[meta-code-proof-everybody]].
