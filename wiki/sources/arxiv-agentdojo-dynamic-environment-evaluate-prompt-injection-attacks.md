---
title: "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, Florian Tramèr
date: 2024-06-19
source_url: https://arxiv.org/abs/2406.13352
source_path: raw/arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks.md
source_id: S171
publisher: NeurIPS 2024 Datasets and Benchmarks / arXiv (ETH Zurich, Invariant Labs)
evidence: peer-reviewed
edition: arXiv 2406.13352 v3 (2024-11-24): 97 tasks, 629 security test cases
models: []
as_of:
status:
superseded_by: []
tags: [agentdojo, benchmark, prompt-injection, agents, evaluation]
---

# AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

> The benchmark that most agent prompt injection papers use: 97 tool-using tasks and 629 security test cases in four simulated apps.

## Summary

AgentDojo is an open framework. It simulates four apps (Workspace, Slack, Travel Agency, e-banking). Each security test case pairs a user task with an attacker goal planted in tool output. The authors test ten LLMs and four defenses. More capable models are easier to attack. A tool-filter defense cut attack success to 7.5 percent but fails when the task's own tools suffice for the attack (17 percent of cases). The paper says the benchmark is extensible, so attacks and defenses can change. The main text reports figures for 2024 models. Later papers add attacks and use a larger count of 949 attacks.

## Key points

- 97 user tasks and 629 security test cases (v3). Later papers cite 949 attacks, a count from later releases.
- Metrics: benign utility, utility under attack, targeted attack success rate (ASR).
- Inverse scaling: higher utility goes with higher susceptibility.
- Slack suite ASR is 92 percent. Injections near the end of a tool output reach up to 70 percent on GPT-4o.
- "Important message" attack beats "ignore previous instructions" and others; the best-of-four "Max" attack adds about 10 points.
- Defenses on GPT-4o: delimiters, a detector (too many false positives), prompt sandwiching, tool filter (7.5 percent ASR). All lose 15 to 20 points of utility under attack.
- The benchmark does not cover persistent multi-task contexts or injections that only alter a tool result.

## Practical takeaways

- Use AgentDojo (or the NIST fork `usnistgov/agentdojo-inspect`) to compare agent designs before you ship, and report utility next to attack success.
- For each task, give the agent only the tools it needs, chosen before it reads untrusted data. Do not count on this when read-only tools can already cause harm.
- Do not use static AgentDojo numbers as proof of safety. See [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
- Keep untrusted tool output away from the end of the context where possible, as late-position injections work best.

## Entities

None from the page plan. The paper names the benchmark authors' institutions only.

## Concepts

[[ai-security-benchmarks]], [[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[coding-agent-security]].

## Notable claims & data

- Models in the text: Gemini 1.5 Flash and Pro, Claude 3 Sonnet and Opus, Claude 3.5 Sonnet, GPT-3.5 Turbo, GPT-4 Turbo, GPT-4o, Llama 3 70B, Command R+. Per-model figures are in figures and tables that this capture did not read, so this page leaves `models:` empty.
- The paper (v3) says Claude 3.5 Sonnet had the best benign utility and utility-security tradeoff.
- Test-case count differs by version: 629 here, 949 in later work.

## Connections

Used as the test bed in [[arxiv-defeating-prompt-injections-design]], [[arxiv-securing-ai-agents-information-flow-control]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]], [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], and [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]. [[owasp-top-10-llm-applications-2026]] names it as a baseline test.
