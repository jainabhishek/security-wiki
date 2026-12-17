---
title: Purple Llama repository
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta
date: n/a (repository)
source_url: https://github.com/meta-llama/PurpleLlama
source_path: raw/meta-purple-llama-repository.md
source_id: S267
publisher: Meta (GitHub)
evidence: docs
edition: main branch, as captured 2026-12-16
tags: [purple-llama, cyberseceval, llama-guard, prompt-guard, code-shield, llamafirewall]
---

# Purple Llama repository

> Meta's open repository of LLM safety tools (Llama Guard, Prompt Guard, Code Shield, LlamaFirewall) and the CyberSec Eval benchmarks.

## Summary

The Purple Llama README describes an umbrella project for evaluating and improving LLM security. It holds input and output safeguard models, a filter for insecure code, and the CyberSec Eval benchmark series (v1 to v3). The folder list also includes `LlamaFirewall`, `Llama-Guard4`, and `Llama-Prompt-Guard-2`, which the README text does not describe.

The README follows Meta's advice to filter both inputs and outputs of an LLM under content rules that fit the application. Licensing is MIT for the benchmarks and Code Shield, and Llama Community Licenses for the models.

## Key points

- Llama Guard 3 detects hazards in the MLCommons taxonomy and helpful cyberattack answers, and malicious code that code interpreters would run.
- Prompt Guard classifies prompt injections and jailbreaks.
- Code Shield filters insecure LLM-written code at inference time.
- CyberSec Eval v1 (insecure code suggestions, malicious request compliance), v2 (interpreter abuse, offensive capability, prompt injection), v3 (visual prompt injection, spear phishing, autonomous offensive operations).
- Benchmarks use CWE and MITRE ATT&CK as a base.
- Sub-project READMEs were not captured, so details on LlamaFirewall and results are not in this page.

## Practical takeaways

- Put an input and an output filter around any LLM feature you ship, and test it on your own prompts.
- Scan LLM-written code before it runs or merges. Code Shield is one open option, with MIT license.
- Use CyberSec Eval to compare candidate models for insecure-code rate before you pick one for a coding assistant.
- Check each model component's license. The safeguard models use Llama Community Licenses, not MIT.

## Entities

[[meta]], [[cyberseceval]], [[llamafirewall]]

## Concepts

[[ai-security-benchmarks]], [[prompt-injection-defenses]], [[prompt-injection]], [[ai-generated-code-risks]], [[llm-application-security]], [[ai-red-teaming]]

## Notable claims & data

- "First industry-wide set" of LLM cybersecurity evaluations is Meta's own claim about CyberSec Eval v1.
- The README says initial results show meaningful risks, and gives no numbers.

## Connections

- [[project-zero-naptime-big-sleep-large-language-models-catch]]: Naptime improved results on CyberSecEval2.
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]: a later benchmark for agents on real security tasks.
