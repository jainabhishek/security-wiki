---
title: Google DeepMind
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
models: ["Gemini 3.5 Flash Cyber", "Gemini 3.5 Flash", "Claude Opus 4.6", "Gemini 2.5 Pro"]
as_of: 2026-12-16
tags: [google, ai-lab, codemender, alphaproof-code, prompt-injection]
---

# Google DeepMind

> Google's AI research lab. For this wiki it matters for CodeMender (automatic patching), AlphaProof Code (proofs of real code), and research on prompt-injection defenses.

## Overview

DeepMind builds the models and agents behind several Google security tools. Its blog posts are `vendor-claim` unless a paper backs them. For AlphaProof Code there is a paper (a `preprint`) that lists what the proof does not cover ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).

## Key facts

- CodeMender patches new bugs and rewrites code to use safer APIs. Only patches that fix the root cause, pass tests, and cause no regressions reach human review, per Google ([[deepmind-introducing-codemender-ai-agent-code-security]]).
- Google says `-fbounds-safety` annotations that CodeMender added to libwebp would have made CVE-2023-4863 unexploitable ([[deepmind-introducing-codemender-ai-agent-code-security]]).
- Gemini 3.5 Flash Cyber (2026-07-21): in a V8 test with fixed invocations it found 55 unique confirmed issues. Gemini 3.5 Flash found 47 and Claude Opus 4.6 found 36, per Google ([[deepmind-introducing-gemini-3-5-flash-cyber]]).
- Access to Gemini 3.5 Flash Cyber is a limited pilot through CodeMender for governments and trusted partners ([[deepmind-introducing-gemini-3-5-flash-cyber]]).
- AlphaProof Code (2026-11-10): DeepMind says agents running on Gemini Carbon wrote over six million lines of Lean in four weeks to verify Signal's code at machine-code level. Humans chose what to prove and experts reviewed every specification ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]).
- The paper states its trusted base: the specification and the machine-code semantics (467 instructions, 31 system calls, 7,532 lines of Lean). Lean's kernel checks the proofs ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- The paper does not cover quantum attackers in the computational model, group messaging, multi-device state, or side channels ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- CaMeL (with Google and ETH Zurich) separates control flow from data flow. Without policies, attacks on Gemini 2.5 Pro fall from 300 to 0 of 949 ([[arxiv-defeating-prompt-injections-design]]).
- DeepMind authors co-wrote "The Attacker Moves Second". Adaptive attacks pass 12 published defenses at over 90% success for most ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]).
- Big Sleep, built with Project Zero, runs on DeepMind models ([[project-zero-naptime-big-sleep-large-language-models-catch]]).

## Relationships

- Part of [[google]]. Teams: [[project-zero]].
- Tools: [[codemender]], [[big-sleep]], [[alphaproof-code]].
- Concepts: [[ai-assisted-formal-verification]], [[prompt-injection-defenses]], [[ai-vulnerability-discovery]], [[proof-trust-base]], [[protocol-verification]].
- Partners: [[lean-fro]], [[galois]] (Signal work).

## Appears in

- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]
- [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]
- [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]
- [[arxiv-defeating-prompt-injections-design]]
- [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[google-codemender-overview]]

## Contradictions / open questions

- The blog says AlphaProof Code proves code "runs correctly without flaws". The paper lists a trusted base, assumptions, and uncovered cases. The blog claim is the stronger one ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]] versus [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], both 2026-11-10). Neither names a Lean version.
- Size of the trusted machine-code model: the paper counts 7,532 lines of Lean for the AArch64 semantics ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). The Beneficial AI Foundation status post says about 26 kLOC of Lean is trusted and was only differentially tested ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]). The pages do not say whether the two counts cover the same code.
- CaMeL reports 0 of 949 successful attacks on one benchmark. The adaptive-attack paper reports most other defenses fail ([[arxiv-defeating-prompt-injections-design]], 2025-06-24; [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], 2025-10-10). They test different defenses.
