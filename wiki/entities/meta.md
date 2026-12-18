---
title: Meta
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [vendor, purple-llama, code-proof, rust, static-analysis]
---

# Meta

> The company behind Purple Llama (LlamaFirewall, CodeShield, CyberSecEval), the Code Proof tools, Zoncolan, and Rust migration work in WhatsApp.

## Overview

Meta's engineering posts are `vendor-claim`. Its Purple Llama docs are `docs`. Nobody outside Meta can check the size, speed, or memory figures in its posts ([[engineering-rust-scale-added-layer-security-whatsapp]]).

## Key facts

- LlamaFirewall combines PromptGuard, AlignmentCheck, and CodeShield. AlignmentCheck needs a `TOGETHER_API_KEY`, so it sends agent traces to an outside API ([[meta-llama-llamafirewall-documentation]]).
- PromptGuard 2 targets explicit jailbreak text and does not claim to catch every injection ([[meta-llama-llamafirewall-documentation]]).
- CodeShield runs in two tiers, under 100 ms and about 300 ms. Meta reports about 90% of inputs resolve in the first tier ([[meta-llama-llamafirewall-documentation]]).
- Agents Rule of Two: Meta names three properties of an agent session: A (untrusted input), B (sensitive data or systems), and C (state change or external communication) ([[meta-agents-rule-two-practical-approach-ai-agent]]).
- AutoPatchBench has 136 fuzzing-found C/C++ samples from ARVO. In the Lite case study, 5 to 11% of patches passed fuzzing and differential testing, while about 60% passed build and crash checks ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]).
- Code Proof (2026-12-14): Meta reports its Flight mode applied to about 62k lines of internal C++ and found "numerous bugs, some high severity". ProofCert uses CompCert's C semantics and works for sequential C only ([[meta-code-proof-everybody]]).
- Meta states that a proof ties an idealized program to an idealized intent, so the semantic gap stays ([[meta-code-proof-everybody]]).
- Meta says most high-severity vulnerabilities it published came from memory safety bugs in C and C++ ([[engineering-rust-scale-added-layer-security-whatsapp]]).
- WhatsApp ran a Rust rewrite of media checks in parallel with the C++ and compared them by differential fuzzing ([[engineering-rust-scale-added-layer-security-whatsapp]]).
- Zoncolan (2019 post) is Meta's static analysis tool for security issues. Its data is from 2018 ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).

## Relationships

- Tools: [[llamafirewall]], [[cyberseceval]], [[code-proof]], [[compcert]].
- Concepts: [[static-analysis]], [[memory-safety]], [[prompt-injection-defenses]], [[ai-assisted-formal-verification]], [[ai-security-benchmarks]], [[program-logics]], [[package-hallucination]].
- Peers: [[google]], [[microsoft]], [[anthropic]], [[openai]].

## Appears in

- [[meta-llama-llamafirewall-documentation]]
- [[meta-llama-prompt-guard-2-model-card]]
- [[meta-codeshield-purple-llama]]
- [[meta-llama-cyberseceval-4]]
- [[meta-purple-llama-repository]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[meta-code-proof-everybody]]
- [[meta-facebookresearch-code-proof]]
- [[meta-facebookresearch-leanified-hoare-logic]]
- [[meta-facebookresearch-proofcert]]
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]
- [[engineering-catching-bugs-before-they-land-jittesting-s]]
- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[engineering-rust-scale-added-layer-security-whatsapp]]

## Contradictions / open questions

- CodeShield: one README says 7 languages, 50+ CWEs, and at least 98% benign traffic ([[meta-codeshield-purple-llama]]). The LlamaFirewall docs say eight languages ([[meta-llama-llamafirewall-documentation]]).
- Detection claims against adaptive attacks: a preprint reports PromptGuard-class detectors fall to over 90% attack success ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], 2025-10-10). Meta reports gains on static traces ([[meta-llama-llamafirewall-documentation]]).
- Patch quality: AutoPatchBench finds most patches that pass build and crash checks fail stronger checks. This matches the DARPA survey result ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
