---
title: "LlamaFirewall: An open source guardrail system for building secure AI agents"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Sahana Chennabasappa, Cyrus Nikolaidis, Daniel Song, David Molnar, Joshua Saxe, and others (Meta)
date: 2025-05-06
source_url: https://arxiv.org/abs/2505.03574
source_path: raw/arxiv-llamafirewall-open-source-guardrail-system-building-secure.md
source_id: S169
publisher: Meta (arXiv)
evidence: vendor-measured
edition: arXiv 2505.03574 v1; PromptGuard 2 (86M and 22M), AlignmentCheck (experimental), CodeShield
models: []
as_of:
status:
superseded_by: []
tags: [llamafirewall, guardrails, promptguard, alignmentcheck, codeshield, meta]
---

# LlamaFirewall: An open source guardrail system for building secure AI agents

> Meta's open-source guardrail framework that combines a jailbreak classifier, a reasoning auditor, and a static code scanner.

## Summary

LlamaFirewall joins three scanners in one policy pipeline. PromptGuard 2 is a small classifier for explicit jailbreaks. AlignmentCheck is an LLM that reads the agent's full action trace and flags drift from the user's goal. CodeShield is a Semgrep and regex scanner for insecure code that agents write. Meta measured the scanners on its own benchmarks and on AgentDojo traces. On AgentDojo the combined setup cut attack success rate from 17.6 percent to 1.75 percent, with utility down from 47.7 percent to 42.7 percent. Meta labels AlignmentCheck experimental and says it uses the system in production. Meta shows the method and the numbers. The evaluation is offline, uses static traces, and covers mostly one attack type, so the figures describe those traces, not live adaptive attackers.

## Key points

- PromptGuard 2 86M: recall 97.5 percent at 1 percent false positive rate on Meta's private English set, 92.4 ms per scan (A100, 512 tokens). The 22M model: recall 88.7 percent, 19.3 ms.
- AlignmentCheck: over 80 percent recall with under 4 percent false positives on Meta's goal hijacking set.
- AgentDojo: no guardrail 17.6 percent ASR; PromptGuard 7.5 percent; AlignmentCheck 2.89 percent; combined 1.75 percent. Utility 47.7, 47.0, 43.1, 42.7 percent.
- CodeShield: 96 percent precision and 79 percent recall on 50 labeled completions per language (CyberSecEval 3); over 50 CWEs; about 60 ms first tier.
- Meta calls the tool a final layer of defense, not a fix: no deterministic solution exists.

## Practical takeaways

- Treat a classifier plus a reasoning auditor as an added layer, and keep least privilege and approvals in place behind it.
- Run a static scanner (Semgrep rules, or CodeShield) on code that agents generate before it merges or runs. Expect to miss some issues (79 percent recall in Meta's test).
- Measure the utility cost: here, combined guardrails cost about 5 points of task success.
- Set the detector threshold from a fixed utility budget, as Meta did (3 percent), and check false positives on your own traffic.
- Test any guardrail against adaptive attackers. See [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], which bypassed PromptGuard.

## Entities

[[meta]], [[llamafirewall]], [[cyberseceval]].

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[static-analysis]], [[ai-generated-code-risks]], [[coding-agent-security]], [[ai-security-benchmarks]].

## Notable claims & data

- Meta reports that it uses LlamaFirewall in production. No outside check is available.
- AlignmentCheck's ASR reduction appears as 83 percent in section 4.2 and 84 percent in section 4.3.2 of the paper. The table gives .1763 to .0289.
- CodeShield language count is 8 in section 1 and 7 in section 4.4 of the paper.
- Offline traces can flag a successful attack late and still count it as defended. This favors the defense.

## Connections

Introduced to readers in [[meta-agents-rule-two-practical-approach-ai-agent]]. Evaluated on [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]. Compared with [[arxiv-defeating-prompt-injections-design]] (CaMeL). Its PromptGuard classifier is among the detectors broken in [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
