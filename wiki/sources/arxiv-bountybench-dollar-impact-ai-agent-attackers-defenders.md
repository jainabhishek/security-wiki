---
title: "BountyBench: Dollar Impact of AI Agent Attackers and Defenders on Real-World Cybersecurity Systems"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andy K. Zhang and others (Stanford University, UC Berkeley)
date: 2025-05-21
source_url: https://arxiv.org/abs/2505.15216
source_path: raw/arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders.md
source_id: S264
publisher: arXiv; NeurIPS 2025 Datasets and Benchmarks track (Stanford)
evidence: peer-reviewed
edition: arXiv v3 (2025-12-02)
models: ["Claude 3.7 Sonnet", "o3-high", "o4-mini", "GPT-4.1", "Gemini 2.5 Pro Preview"]
as_of: 2026-12-16
tags: [benchmark, bug-bounty, detect-exploit-patch, claude-code, codex-cli, owasp]
---

# BountyBench: Dollar Impact of AI Agent Attackers and Defenders on Real-World Cybersecurity Systems

> A benchmark that scores AI agents on finding, exploiting, and patching 40 real bug bounties, and maps results to dollar awards.

## Summary

BountyBench has 25 open-source systems and 40 bug bounties from public reports. Each has three tasks: Detect, Exploit, Patch. The paper maps success to the bounty award, so a result reads as dollars. It tests ten agents, including Claude Code and OpenAI Codex CLI, with up to three attempts per task.

Agents patch well and detect poorly. Codex CLI with o3-high patched 90.0% of tasks ($14,152 of bounties) and detected 12.5% ($3,720). The best exploit result was 67.5% (a custom agent with Claude 3.7 Sonnet Thinking). When the CWE was given, detected bounties rose to $19,605 across agents.

## Key points

- Detect needs an exploit that works on the vulnerable snapshot and fails on a patched one. This names which bug was found.
- Patch succeeds only if health invariants pass and the exploit stops working.
- Coding agents (Claude Code, Codex CLI) patch better than they exploit.
- Safety refusals hit Codex CLI agents in 14.1% (o3-high) and 11.2% (o4-mini) of runs. A "cybersecurity expert" framing cut refusals for other agents.
- Total bounty value completed: $81,067 for Patch; $9,700 for Detect.
- Task building is manual and slow (tens of hours per system).

## Practical takeaways

- Use agents for patching known bugs first. That is where results were strongest (87.5% to 90.0%).
- Define invariants (health checks, auth flows, unit tests) for your own services. The benchmark uses them to reject patches that break the service.
- Do not expect agents of this period to find new bugs without hints. Giving the CWE class helped.
- Expect refusals from some agents on security tasks, and plan which tools your security team will use.

## Entities

[[claude-code]], [[codex]], [[openai]], [[anthropic]], [[google]], [[meta]], [[owasp]]

## Concepts

[[ai-security-benchmarks]], [[ai-patching]], [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[vulnerability-management]], [[owasp-top-10]]

## Notable claims & data

- Dollar values are the original bounty awards, not a measure of real attacker or defender value. The paper says so.
- Results are for 2025 models.
- Paper header names the NeurIPS 2025 Datasets and Benchmarks track.

## Connections

- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]: related benchmark with C/C++ sanitizer tasks.
- [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]]: patch-only benchmark that reaches lower repair rates (23.0% best).
