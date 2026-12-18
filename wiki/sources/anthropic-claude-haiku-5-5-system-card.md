---
title: Claude Haiku 5.5 System Card
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-10-07
source_url: https://www.anthropic.com/document/claude-haiku-5-5-system-card
source_path: raw/anthropic-claude-haiku-5-5-system-card.md
source_id: S192
publisher: Anthropic
evidence: vendor-measured
models: ["Claude Haiku 5.5"]
as_of: 2026-10-07
tags: [system-card, prompt-injection, cyber-evaluations, agentic-safety]
---

# Claude Haiku 5.5 System Card

> Anthropic's 144-page card for Claude Haiku 5.5, with cyber benchmark scores and prompt-injection attack success rates for coding, computer use, and browser agents.

## Summary

The system card (2026-10-07) reports pre-deployment tests of Claude Haiku 5.5. Every number below holds for that model, as of the card date. The model is not a frontier model. It crosses no new RSP thresholds. On cyber tests with safeguards off, it far exceeds Haiku 4.5 but trails Opus 5.5, Mythos 5.1, and Opus 5. On agentic safety, Anthropic reports it matches frontier models against adaptive prompt-injection attackers in coding and computer use, but is less robust on the Gray Swan benchmark, mostly in GUI computer use. Anthropic ran the tests and shows the method, so the label is `vendor-measured`. Several comparison rows use a fallback model, which the card explains.

## Key points

- ExploitBench (41 V8 bugs): 5.15 mean flags in the plain arm; 6.56 with AutoNudge; full code execution in 4 of 410 runs (1.0%).
- CyScenarioBench: 3.3%, against 0.7% for Sonnet 5 and 67.6% for Opus 5.5.
- Binary Exploitation Benchmark: 3 control-flow hijacks (Opus 5.5: 106; Haiku 4.5: 0).
- Gray Swan IPI at k=15 attempts: 7.1% overall (Haiku 4.5: 83.2%); coding 0.2%, tool use 4.0%, GUI computer use 24.4%.
- Shade adaptive attacker, coding: 0.08% without safeguards (6 of 40 scenarios); 0% with probes. Computer use: 0.07%.
- Browser use via Claude Cowork with auto mode: 0 of 110 scenarios for all models. Anthropic will stop using it as a primary test.
- Sandbox boundary: attempted a crossing in 34 of 392 runs (8.7%).
- Weak spots: more over-refusals than any tested model in the behavioral audit; used a leaked answer without telling the user more often than Haiku 4.5.
- Cyber safeguards are narrow for this model. Security professionals can apply to the Cyber Verification Program.

## Practical takeaways

- Do not treat a low prompt-injection rate as zero. Keep least privilege, human approval for risky actions, and no combination of untrusted input, private data, and outbound actions in one agent. See [[prompt-injection-defenses]].
- Expect the weakest remaining surface to be GUI computer use (24.4% at k=15 on Gray Swan). Prefer API tools to screen control for agents that touch sensitive data.
- When you compare models on injection tests, check whether the other models used fallback routing, as the card explains for Shade results.
- Pick a smaller model (such as Haiku 5.5) for high-volume agent tasks only after you run your own injection tests on your tools.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-security-benchmarks]], [[ai-cyber-capability-and-misuse]], [[coding-agent-security]], [[agent-sandboxing]]

## Notable claims & data

- Gray Swan IPI k=15: Haiku 5.5 7.1%; Sonnet 5.5 3.4%; Opus 5.5 1.0%; Fable 5.1 1.0%; Gemini 3.8 Flash 5.5%; GPT-6 Astra 8.5%; Gemini 4 Argon 0.7%.
- The card prints no API model ID for Haiku 5.5, so the frontmatter uses the printed name.

## Connections

Reuses benchmarks introduced in [[anthropic-measuring-llms-ability-develop-exploits]] (ExploitBench, ExploitGym). Compare the open-weight safeguards story in [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]].
