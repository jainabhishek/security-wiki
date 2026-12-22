---
title: "How Anthropic's cybersecurity team built a threat detection platform with Claude Code"
type: source
created: 2026-12-16
updated: 2026-12-16
author: unknown (subject: Jackie Bow, technical lead, Detection Platform Engineering)
date: 2026-05-12
source_url: https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity
source_path: raw/anthropic-cybersecurity-triage-agents.md
source_id: H04
publisher: Anthropic (claude.com articles)
evidence: vendor-claim
edition: CLUE platform, as described on 2026-05-12
models: ["Claude Sonnet (unspecified version)", "Claude Opus (unspecified version)"]
as_of: 2026-05-12
status:
superseded_by: []
tags: [security-operations, alert-triage, claude-code, case-study, detection-engineering]
---

# How Anthropic's cybersecurity team built a threat detection platform with Claude Code

> An internal case study of CLUE ("Claude Looks Up Evidence"), a natural-language alert triage and investigation platform that Anthropic's detection team built with Claude Code.

## Summary

Anthropic's Detection Platform Engineering team built CLUE to cut the work of alert triage and log investigation. Analysts used five or six tools, each with its own query language. Simple investigations took hours and complex ones took days. CLUE gives Claude tool access to internal systems (Slack, internal docs, code repositories, data warehouses) so it can enrich alerts with context.

The page footnote says the results came from Claude Sonnet and Opus models. All figures are self-reported by Anthropic.

## Key points

- Built with Claude Code over several months alongside normal work. A proof of concept took a day. Design docs, development steps, and implementation took about a week.
- **CLUE Triage** runs a first pass before a human sees an alert. It enriches the alert from Slack, docs, repositories, and warehouses. It assigns a disposition (false positive, true positive, malicious, or expected behavior) and a confidence score.
- **CLUE Investigate** lets analysts ask in natural language. Claude writes and runs the SQL. An orchestrator sends commands to sub-agents that query in parallel and synthesize a summary. Hours of correlation become 3 to 4 minutes. Averages per investigation: 25 tool calls and nearly 11 queries.
- A data governance demo (did three contractors access documents they should not have, over two months?) normally takes at least half a day. CLUE finished in minutes with every query visible.
- Reported results: false positives fell from about 1 in 3 alerts to 7%. Over 30 days, about 12,000 queries and 27,000 tool calls were automated, an estimated 1,870 hours (234 person-days) of manual work. Anthropic claims 5 to 10x time savings against manual triage.
- Accuracy is not yet measured. The team reviews dispositions and tracks disagreements but is still building feedback loops to learn how often Claude misses what analysts catch, and the reverse. Every investigation transcript is auditable.
- Design stance: set boundaries (which tools, which data) and leave the strategy open. Anthropic observed that, given tools and a goal instead of a fixed playbook, Claude took paths the team would not have prescribed. Planned next steps: proactive hunting, learning from stored transcripts, and running several investigation strategies in parallel.

## Practical takeaways

- Start with alert triage. It is repetitive and each result is easy to review.
- Give the agent read access to the context an analyst uses (chat, docs, repositories, the warehouse). Alerts alone lack the context.
- Store every investigation transcript so a person can audit it.
- Track disagreements between the agent's disposition and the analyst's. Do this before you claim an accuracy figure.
- Limit the agent to named tools and data. Do not write a full playbook for each step.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[incident-response]], [[coding-agent-security]]

## Notable claims & data

- The 7% false-positive rate and the 1,870-hour estimate are Anthropic's own numbers with no outside check.
- The page admits that missed-true-positive rates are unknown.

## Connections

- Related to Anthropic's monitor stage in [[anthropic-securing-ai-native-sdlc]] (alert triage agent with three permissions).
- OpenAI describes a similar triage agent for Codex logs in [[openai-running-codex-safely]].
