---
title: "Mitigating the risk of prompt injections in browser use"
type: source
created: 2026-12-16
updated: 2026-12-16
author: unknown
date: 2025-11-24
source_url: https://www.anthropic.com/research/prompt-injection-defenses
source_path: raw/anthropic-prompt-injection-defenses-browser.md
source_id: H08
publisher: Anthropic (Research)
evidence: vendor-measured
edition: Claude for Chrome beta, published with the Claude Opus 4.5 launch (2025-11-24)
models: ["Claude Sonnet 4", "Claude Sonnet 4.5", "Claude Haiku 4.5", "Claude Opus 4.5"]
as_of: 2025-11-24
status:
superseded_by: []
tags: [prompt-injection, browser-agent, claude-for-chrome, red-teaming, attack-success-rate]
---

# Mitigating the risk of prompt injections in browser use

> Anthropic reports attack success rates for Claude browser agents under an adaptive attacker, with and without new safeguards, and says prompt injection is far from solved.

## Summary

Anthropic says Claude Opus 4.5 is more robust to prompt injection than earlier models, and that new safeguards improve safety for all Claude models. Browser use raises the risk in two ways: a vast attack surface (every page, document, ad, and script) and a wide action space (navigate, fill forms, click, download).

Anthropic tested an internal adaptive "Best-of-N" attacker that combines known-effective injection techniques. The attacker had 100 attempts per environment. The attack success rate (ASR) is the share of attacks encountered. Lower is better. The figures below were read from a chart image in the article.

## Key points

| Model | Model only | Model plus old safeguards | Model plus improved safeguards |
|---|---|---|---|
| Sonnet 4 | 13.8% (N=2734) | 10.7% (N=2459) | 2.0% (N=2870) |
| Sonnet 4.5 | 13.8% (N=2878) | 10.8% (N=2634) | 1.9% (N=2373) |
| Haiku 4.5 | 12.0% (N=3157) | 11.1% (N=2948) | 2.4% (N=2248) |
| Opus 4.5 | 8.0% (N=3073) | 7.6% (N=3003) | 1.4% (N=2782) |

- Anthropic calls a 1% success rate a real improvement that still carries meaningful risk. No browser agent is immune.
- Three areas of work: (1) reinforcement learning with injections placed in simulated web content, rewarding the model for refusing even authoritative or urgent-looking instructions; (2) classifiers that scan all untrusted content entering the context (hidden text, manipulated images, deceptive UI elements) and change Claude's behavior on detection; (3) expert human red teaming, internal and in external Arena-style challenges, because human researchers beat automated systems at creative attacks.
- Example attack: a fake vendor email with white-text instructions to forward "confidential" emails to an outside address.
- The improvements moved the Claude for Chrome extension from research preview to beta for all Max-plan users.

## Practical takeaways

- Treat every web page, email, and document an agent reads as untrusted input.
- Give a browser agent narrow tasks and minimal logged-in access. Add a confirmation step before it sends email, buys, or downloads.
- Do not rely on a model's own robustness figure. Anthropic's best number is 1.4%, not zero.
- Test your own agent with an adaptive attacker, not only fixed attack lists.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[ai-security-benchmarks]], [[coding-agent-security]]

## Notable claims & data

- The ASR values are Anthropic's own measurements on its own attacker. They are model-specific and dated 2025-11-24. Newer models need newer figures: see [[anthropic-auto-mode-default]] and [[anthropic-securing-coding-agents-enterprise]].
- The text of the article cites "a 1% attack success rate"; the chart's best value is 1.4%.

## Connections

- OpenAI makes a similar argument that injection will not be fully solved: [[openai-hardening-atlas-prompt-injection]] and [[openai-understanding-prompt-injections]].
- Later Anthropic injection data for coding agents: [[anthropic-auto-mode-default]].
