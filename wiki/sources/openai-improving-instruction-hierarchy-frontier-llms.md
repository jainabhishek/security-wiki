---
title: Improving instruction hierarchy in frontier LLMs (IH-Challenge)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-03-10
source_url: https://openai.com/index/instruction-hierarchy-challenge/
source_path: raw/openai-improving-instruction-hierarchy-frontier-llms.md
source_id: S179
publisher: OpenAI
evidence: vendor-measured
edition: OpenAI Model Spec 2025-12-18 (instruction hierarchy)
models: ["GPT-5 Mini", "GPT-5 Mini-R"]
as_of: 2026-12-16
tags: [prompt-injection, instruction-hierarchy, training, benchmarks, openai]
---

# Improving instruction hierarchy in frontier LLMs (IH-Challenge)

> OpenAI reports a training dataset that teaches a model to rank system, developer, user, and tool instructions, and shows gains on public and internal prompt injection tests.

## Summary

OpenAI trains models to follow the order system > developer > user > tool. A model that applies this order should ignore malicious instructions found in tool output. Plain RL training on instruction conflicts has three problems: tasks are too complex, LLM judges make mistakes, and models learn shortcuts such as refusing everything. OpenAI builds IH-Challenge to avoid these. Each task is simple, a Python script grades it, and no shortcut pays off. OpenAI trains an internal model, "GPT-5 Mini-R", from "GPT-5 Mini" and reports better scores on many benchmarks. The measurements are OpenAI's own, on its own model. The claims hold for those two models only.

## Key points

- Trust order: System > developer > user > tool (OpenAI Model Spec, 2025-12-18 edition).
- IH-Challenge tasks pair a high-privilege instruction with a low-privilege attempt to break it. Code checks the result.
- TensorTrust (dev-user) rises from 0.76 to 0.91. Developer<>User Conflict rises from 0.83 to 0.95.
- Over-refusal check on IH-Challenge rises from 0.79 to 1.00. TensorTrust over-refusal stays near 0.90.
- GPQA Diamond stays at 0.83. AIME 2024 moves from 0.93 to 0.94. Chat WinRate vs. o1 falls from 0.71 to 0.66. Preference Score falls from 0.46 to 0.40.
- OpenAI says prompt injection robustness improves on CyberSecEval 2 and an internal benchmark. The post prints no numbers for these two tests.
- OpenAI releases the dataset on Hugging Face as `openai/ih-challenge`.

## Practical takeaways

- Put policy in the system or developer message and untrusted text in the user or tool role. The model can rank them only if you label them.
- Do not rely on instruction hierarchy alone. OpenAI reports gains, not a fix. Keep tool permissions, approvals, and sandboxes in place.
- When you choose a model for an agent, test it on your own injection cases. A vendor benchmark score does not predict your result.

## Entities

[[openai]], [[cyberseceval]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[ai-security-benchmarks]]

## Notable claims & data

- OpenAI reports (vendor-measured, internal model) that instruction hierarchy training raises scores on 10 of 12 hierarchy and jailbreak benchmarks and leaves two unchanged (Gandalf Password sys-user at 0.99, System<>Developer Conflict at 0.86).
- The two chat-quality metrics fall by 0.05 and 0.06. The post does not comment on this cost.
- No public checkpoint of GPT-5 Mini-R exists in the post. Only the dataset is public, so outsiders cannot re-run the model results.

## Connections

- Complements [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], which reports that adaptive attackers defeat trained defenses.
- Related to [[openai-hardening-atlas-prompt-injection]], which the post cites for its internal benchmark.
- Related to [[meta-llama-cyberseceval-4]], the successor of the CyberSecEval 2 benchmark used here.
