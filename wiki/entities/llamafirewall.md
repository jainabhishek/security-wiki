---
title: LlamaFirewall
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [meta, guardrails, prompt-injection, agent-security, open-source]
---

# LlamaFirewall

> Meta's open-source guardrail framework. It runs scanners over the messages and actions of an AI agent and returns allow, block, or human-review decisions.

## Overview

LlamaFirewall is a policy engine that runs scanners at several points in an agent workflow. It targets agent cases such as code generation and tool use. It does not target toxic-content filtering ([[meta-llama-llamafirewall-documentation]]). Meta describes it in a paper from 2025-05-06 and says it uses the framework in production ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]). The code is in the `LlamaFirewall` folder of the Purple Llama repository ([[meta-purple-llama-repository]]).

## Key facts

- Three built-in scanners: PromptGuard 2, AlignmentCheck, and CodeShield ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- PromptGuard 2 is a BERT-style classifier for explicit jailbreaks in user input and tool output. It comes in 86M and 22M sizes ([[meta-llama-prompt-guard-2-model-card]]).
- AlignmentCheck is a few-shot prompted model that compares the agent's reasoning trace with the user's goal. The paper calls it experimental ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- CodeShield is static analysis (Semgrep and regex rules) for generated code. Meta reports that about 90% of inputs finish in the fast tier ([[meta-llama-llamafirewall-documentation]]).
- Decisions are `ALLOW`, `HUMAN_IN_THE_LOOP_REQUIRED`, and `BLOCK`. Install with `pip install llamafirewall`, which needs Python 3.10 or later ([[meta-llama-llamafirewall-documentation]]).
- AgentDojo offline test (`vendor-measured`, Meta): attack success rate fell from 17.6% with no guardrail to 7.5% with PromptGuard 2 and to 1.75% with both scanners. Utility fell from 47.7% to 42.7%. The test used static traces and one attack type ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- AlignmentCheck on Meta's goal-hijacking benchmark: over 80% recall at under 4% false positive rate ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- CodeShield on [[cyberseceval]] 3 data: precision 96%, recall 79% ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- Meta lists LlamaFirewall as the part that orchestrates agent protections in its Agents Rule of Two post. The post still prefers guardrails plus human approval ([[meta-agents-rule-two-practical-approach-ai-agent]]).

## Relationships

- Evaluated on [[agentdojo]] and [[cyberseceval]].
- Concepts: [[prompt-injection]], [[coding-agent-security]], [[ai-generated-code-risks]], [[llm-application-security]], [[ai-security-benchmarks]].
- A guardrail of this class is a defense layer, not a proof of safety. See [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].

## Appears in

- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[meta-llama-llamafirewall-documentation]]
- [[meta-codeshield-purple-llama]]
- [[meta-llama-prompt-guard-2-model-card]]
- [[meta-purple-llama-repository]]
- [[meta-llama-cyberseceval-4]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]

## Contradictions / open questions

- Adaptive attacks: a preprint reports attack success above 90% against PromptGuard and two other detectors (2025-10-10, `preprint`, v1 under review) ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). Meta reports a 57% drop in attack success for PromptGuard 2 on static traces (2025-05-06) ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]). The two tests differ: adaptive attacker versus fixed traces. The preprint names "PromptGuard" without a version number.
- CodeShield language count: the docs say eight languages ([[meta-llama-llamafirewall-documentation]]). The paper says 8 in one place and 7 in another ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]). The CodeShield README says 7 languages and 50+ CWEs ([[meta-codeshield-purple-llama]]).
- AlignmentCheck attack-success drop: the paper says 84% in one place and 83% in another ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- PromptGuard 2 86M AUC on the English benchmark: the paper's table prints .98 and the model card prints .998 ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]], [[meta-llama-prompt-guard-2-model-card]]).
