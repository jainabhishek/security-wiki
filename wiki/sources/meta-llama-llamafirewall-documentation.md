---
title: LlamaFirewall documentation
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta
date: undated (read 2026-12-16)
source_url: https://meta-llama.github.io/PurpleLlama/LlamaFirewall/
source_path: raw/meta-llama-llamafirewall-documentation.md
source_id: S185
publisher: Meta (PurpleLlama)
evidence: docs
edition: PurpleLlama docs site, read 2026-12-16
tags: [llamafirewall, guardrails, prompt-injection, meta, purple-llama]
---

# LlamaFirewall documentation

> Meta's docs for LlamaFirewall, an open-source set of scanners that guard AI agents against jailbreaks, goal hijacking, and insecure generated code.

## Summary

LlamaFirewall runs scanners at the points where an agent takes in or sends out data. PromptGuard 2 is a small classifier for jailbreak text. AlignmentCheck is an LLM auditor that reads the agent's reasoning and compares it to the user's goal. CodeShield is a static analyzer for generated code. Regex rules and custom scanners fill the gaps. Each scan returns `ALLOW`, `HUMAN_IN_THE_LOOP_REQUIRED`, or `BLOCK`, plus a reason and a score. The docs describe behavior. They contain no independent test numbers. The landing page has only marketing text, so this capture also uses nine inner pages.

## Key points

- Install with `pip install llamafirewall`. Run `llamafirewall configure` to fetch the models from Hugging Face. Python 3.10 or later is required.
- Scanner types in the code: `CODE_SHIELD`, `PROMPT_GUARD`, `AGENT_ALIGNMENT`, `HIDDEN_ASCII`, `PII_DETECTION`. Roles: `USER`, `SYSTEM`, `TOOL`, `ASSISTANT`, `MEMORY`.
- You map roles to scanners in a dict, for example `Role.USER: [ScannerType.PROMPT_GUARD]`.
- `scan_replay` checks a full conversation trace, which can show misalignment that no single message shows.
- AlignmentCheck needs the `TOGETHER_API_KEY` environment variable, so it sends agent traces to an outside API.
- PromptGuard 2 targets explicit jailbreak text. It does not claim to catch every injection.
- CodeShield latency, as Meta reports: first tier under 100 ms; second tier about 300 ms; about 90% of inputs resolve in the first tier.
- The docs map each risk to scanners, and say layers cover for each other: PromptGuard catches known phrasing, AlignmentCheck catches behavior drift, CodeShield catches bad code.

## Practical takeaways

- Put a scanner on every role that carries untrusted text: `TOOL` output and `MEMORY` as well as `USER`.
- Treat `HUMAN_IN_THE_LOOP_REQUIRED` as a stop that routes to a person. Decide who gets the request before you ship.
- Before you enable AlignmentCheck, decide whether agent traces may leave your network. It calls a hosted LLM API.
- Test the scanners on your own prompts and tool output. Measure false positives on normal developer text.
- Run CodeShield or a similar static check on agent-written code before merge. This adds to your normal CI scan, not in place of it.

## Entities

[[llamafirewall]], [[meta]], [[cyberseceval]]

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[static-analysis]], [[ai-generated-code-risks]], [[coding-agent-security]]

## Notable claims & data

- The CodeShield pages disagree. The LlamaFirewall docs say eight languages and about 90% of inputs in tier one. The CodeShield README (see [[meta-codeshield-purple-llama]]) says seven languages, more than 50 CWEs, and over 98% benign traffic. Both are Meta claims for different deployments.
- Meta reports "negligible" latency impact. The docs give figures only for CodeShield.

## Connections

- The paper behind this tool is [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]].
- Uses the classifier in [[meta-llama-prompt-guard-2-model-card]] and the scanner in [[meta-codeshield-purple-llama]].
- Compare with [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], which reports adaptive attacks against classifier defenses.
