---
title: "Expanding Daybreak as the Cyber Defense Window Narrows"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-08-10
source_url: https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/
source_path: raw/openai-expanding-daybreak-as-cyber-defense-window-narrows.md
source_id: S244
publisher: OpenAI
evidence: vendor-claim
models: ["GPT-5.6-Cyber", "GPT-5.6 Sol", "GPT-5.5-Cyber"]
as_of: 2026-12-16
tags: [daybreak, ai-cyber-capability, safeguards, openai, access-tiers]
---

# Expanding Daybreak as the Cyber Defense Window Narrows

> OpenAI introduces the Daybreak Blue and Red access tiers and GPT-5.6-Cyber, and reports its refusal rate, benchmark results, and real bugs found.

## Summary

OpenAI argues that defenders have a short window before attackers use AI at scale. It splits Daybreak into two tiers. Daybreak Blue gives approved defenders GPT-5.6 Sol without the system-level cyber guardrails. Daybreak Red gives GPT-5.6-Cyber, which is trained to refuse less on dual-use tasks. OpenAI reports that GPT-5.6-Cyber completes 95.0% of advanced cyber requests, against 1.5% for GPT-5.6 Sol. It reports a chained V8 sandbox escape (CVE-2026-15903) and over 400 kernel privilege-escalation bugs. The model is rated High, not Critical.

## Key points

- Advanced Cybersecurity Completion Rate (internal): GPT-5.6-Cyber 95.0%, GPT-5.5-Cyber 57.3%, GPT-5.6 Sol with Daybreak Blue 2.0%, GPT-5.6 Sol 1.5%.
- GPT-5.6 Sol (Daybreak Blue) beats GPT-5.6-Cyber on ExploitBench in the standard 300-turn setting. The gap narrows at 600 turns.
- GPT-5.6-Cyber scores below GPT-5.6 Sol on report writing, because its reports are shorter.
- Found: two chained V8 bugs (CVE-2026-15903 and a heap-sandbox escape), 5 or more mobile OS bugs, 3 critical database bugs, and over 400 kernel privilege-escalation bugs.
- Preparedness rating: High, below Critical, for both GPT-5.6 Sol and GPT-5.6-Cyber. OpenAI promises a system card later.
- Hardware security keys required for individual Daybreak accounts from 2026-09-01.
- OpenAI urges Codex users to leave full-access mode for auto-review mode.
- Best practices: sandbox and isolate, monitor with auto-review, define scope with permission profiles.

## Practical takeaways

- Run security agents in a sandbox with no access to production systems and no open internet. Test the sandbox boundary on a schedule.
- Use an approval or auto-review mode for any agent that can run commands. Do not use full-access mode.
- Give each security agent a written scope: which systems and which actions. Enforce it with a permission profile.
- Require hardware security keys for anyone who holds access to a cyber-capable model.
- Treat refusal rates as a fit question. If your approved defenders hit refusals on authorized work, ask about the right access tier first.
- Keep human oversight on higher-risk workflows.

## Entities

[[openai]], [[codex]], [[google]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[coordinated-vulnerability-disclosure]], [[coding-agent-security]]

## Notable claims & data

- OpenAI reports every number. The benchmarks are OpenAI's internal ones, and OpenAI states that its reasoning level choice favors the highest public level for each model.
- The post reports that the model that is more permissive is not the best on all tasks. GPT-5.6 Sol (Daybreak Blue) leads on ExploitBench at 300 turns.
- OpenAI's GPT-6 Cyber post (2026-11-05) later presents GPT-6 Cyber as the newest Daybreak Red model and says GPT-5.6 Cyber stays available. This page carries no `status` flag, because the manifest holds no vendor retirement notice for GPT-5.6-Cyber. Recheck the model list before you rely on these claims.
- OpenAI did not publish counts for several evaluations (ExploitGym, the zero-day dataset).

## Connections

- Followed by [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]] and [[openai-gpt-6-cyber-system-card]], which report GPT-6 Cyber against GPT-5.6 Cyber.
- Same program: [[openai-scaling-cyber-defenders-daybreak]] and [[openai-patch-planet-daybreak-initiative-support-open-source]].
- The Preparedness rating here (High) precedes [[openai-responding-next-frontier-critical-cyber-capabilities]], published three days earlier about Astra.
- The window argument matches [[google-vulnerability-discovery-exploitation-trends-ai-era]], which shows faster exploitation in 2026.
