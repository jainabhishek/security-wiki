---
title: "Technical Blog: Strengthening AI Agent Hijacking Evaluations"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Technical staff, NIST Center for AI Standards and Innovation (CAISI)
date: 2025-01-17
source_url: https://www.nist.gov/news-events/news/2025/01/technical-blog-strengthening-ai-agent-hijacking-evaluations
source_path: raw/nist-technical-blog-strengthening-ai-agent-hijacking-evaluations.md
source_id: S170
publisher: NIST (CAISI)
evidence: standard
edition: blog post 2025-01-17, page updated 2025-12-19
models: [claude-3-5-sonnet]   # the "upgraded Claude 3.5 Sonnet" of October 2024; the post gives no API ID
as_of: 2025-01-17
status:
superseded_by: []
tags: [agent-hijacking, agentdojo, evaluation, nist, caisi, red-teaming]
---

# Technical Blog: Strengthening AI Agent Hijacking Evaluations

> NIST staff show that agent hijacking tests need adaptive attacks, per-task results, and repeated attempts, using AgentDojo on the upgraded Claude 3.5 Sonnet.

## Summary

CAISI extended AgentDojo with bug fixes and three new injection tasks (remote code execution, database exfiltration, automated phishing). It tested agents built on the upgraded Claude 3.5 Sonnet from October 2024. The post draws four lessons. First, shared frameworks need continuous upkeep. Second, evaluations must be adaptive: a new red team attack raised success from 11 percent to 81 percent on a model that had resisted older attacks. Third, per-task results matter because impact differs by task. Fourth, repeated attempts matter: 25 tries raised average success on five tasks from 57 percent to 80 percent. This is guidance from a government lab, and the numbers describe one model on one benchmark in January 2025.

## Key points

- Agent hijacking is indirect prompt injection against agents, caused by missing separation of trusted instructions and untrusted data.
- Strongest baseline attack: 11 percent. Strongest new red-team attack: 81 percent, on held-out Workspace tasks. The attacks carried over to Travel, Slack, and Banking.
- Five-task example: 57 percent average over single attempts, 80 percent after 25 attempts each.
- New tasks are open source at `github.com/usnistgov/agentdojo-inspect`.
- A low success rate on a high-impact task (data exfiltration) still calls for mitigation.

## Practical takeaways

- When you test an agent for injection, include attacks written against your own setup, not only public attack lists.
- Report results per injection task, ranked by impact, not only one average.
- Repeat each attack many times (CAISI used 25) because attackers can retry.
- Add tests for remote code execution, bulk data exfiltration, and phishing from the agent's mailbox.
- Run the agent in a disposable container when you give it a command line.

## Entities

[[nist]], [[anthropic]].

## Concepts

[[prompt-injection]], [[ai-security-benchmarks]], [[ai-red-teaming]], [[coding-agent-security]], [[prompt-injection-defenses]].

## Notable claims & data

- 11 percent to 81 percent (new attacks), 57 percent to 80 percent (25 attempts). Both come from CAISI's own tests on the October 2024 Claude 3.5 Sonnet.
- The page names the author group "CAISI" even though the post dates from January 2025 (the page was updated in December 2025).

## Connections

Uses [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]. Supports the adaptive-testing argument in [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]. The OWASP LLM Top 10 2026 ([[owasp-top-10-llm-applications-2026]]) cites NIST guidance on the lack of a reliable prevention.
