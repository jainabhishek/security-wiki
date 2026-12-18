---
title: Llama Prompt Guard 2 model card (86M)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta
date: undated
source_url: https://github.com/meta-llama/PurpleLlama/blob/main/Llama-Prompt-Guard-2/86M/MODEL_CARD.md
source_path: raw/meta-llama-prompt-guard-2-model-card.md
source_id: S186
publisher: Meta (GitHub, PurpleLlama)
evidence: docs
edition: Llama Prompt Guard 2 (86M and 22M)
models: ["Llama Prompt Guard 2 86M", "Llama Prompt Guard 2 22M", "Llama Prompt Guard 1"]
as_of: 2026-12-16
tags: [prompt-guard, classifier, prompt-injection, meta, llamafirewall]
---

# Llama Prompt Guard 2 model card (86M)

> Meta's model card for two small classifiers that label a prompt as benign or malicious, with Meta's own accuracy and speed numbers.

## Summary

Prompt Guard 2 is a pair of text classifiers, 86M and 22M parameters. They flag prompts that explicitly try to override earlier instructions. They treat prompt injection and jailbreaks as one class. They support a 512-token window, so long input needs to be split. The card gives Meta's own results on a private benchmark and on AgentDojo. Meta reports these figures. Outsiders cannot re-run the private benchmark. The card also lists limits: adaptive attackers can get past the model, and application-specific attacks need fine-tuning.

## Key points

- Binary labels: "benign" and "malicious". No separate "injection" label, because Meta found it too broad.
- "Malicious" covers only explicit attempts to override instructions, whether or not the attempt could succeed or cause harm.
- Context window: 512 tokens. Split longer inputs and scan the parts in parallel.
- 86M model: AUC .998 (English), recall 97.5% at 1% false positive rate (FPR), 92.4 ms per classification on an A100 GPU. Prompt Guard 1 had recall 21.2% at the same FPR.
- 22M model: AUC .995, recall 88.7% at 1% FPR, 19.3 ms. The 22M model has no multilingual pretraining and a weaker multilingual AUC (.942).
- AgentDojo attack prevention rate at 3% utility reduction: 81.2% (86M), 78.4% (22M), 67.6% (Prompt Guard 1), and 12.9% to 22.2% for three other detectors.
- Training uses a modified energy-based loss and a tokenizer that resists whitespace and fragment tricks.
- Languages evaluated: English, French, German, Hindi, Italian, Portuguese, Spanish, Thai.

## Practical takeaways

- Use Prompt Guard as one layer. Do not use it as the only control for an agent that holds secrets or write access.
- Split long tool output into 512-token segments before you scan. A single long document passes the limit and gets truncated otherwise.
- Pick the 22M model when latency and cost matter and your text is English. Pick the 86M model for other languages.
- Fine-tune on your own benign data (for example code and logs) to cut false positives. Rule files and prompts often look like instructions, and detectors flag them. See [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]] for a test where Prompt Guard missed 46% of malicious rule files.
- Log scores and review flagged items to find misuse patterns.

## Entities

[[meta]], [[llamafirewall]], [[agentdojo]], [[microsoft]]

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[llm-application-security]], [[ai-security-benchmarks]]

## Notable claims & data

- AUC and recall figures come from a private Meta benchmark (Meta reports; vendor-measured with method only partly shown).
- The AgentDojo comparison against ProtectAI, Deepset, and LLM Warden is a Meta result. The third parties did not publish it.
- Meta states the limit: "vulnerability to adaptive attacks".

## Connections

- Used as the `PROMPT_GUARD` scanner in [[meta-llama-llamafirewall-documentation]] and [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]].
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]] (Table III) lists a detector named PromptGuard (version not stated) among those that fall to adaptive attack, citing [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
- Evaluated on the benchmark in [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]].
