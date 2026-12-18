---
title: How we're securing the AI frontier
type: source
created: 2026-12-16
updated: 2026-12-16
author: Evan Kotsovinos and Four Flynn (Google)
date: 2025-10-06
source_url: https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/
source_path: raw/google-re-securing-ai-frontier.md
source_id: S115
publisher: Google
evidence: vendor-claim
edition: SAIF 2.0 announcement, October 2025
models: []
as_of:
status:
superseded_by: []
tags: [saif, codemender, ai-vrp, agent-security, google]
---

# How we're securing the AI frontier

> Google announces CodeMender, a new AI Vulnerability Reward Program, and SAIF 2.0 with three principles for secure agents.

## Summary

This is a strategy and announcement post. Google says AI helps attackers and also gives defenders an edge. It announces CodeMender, an AI agent that finds root causes and writes patches that critique agents review before a human signs off. It launches an AI Vulnerability Reward Program and says its existing programs paid over USD 430,000 for AI-related issues. It expands the Secure AI Framework to SAIF 2.0 with an agent risk map.

The post gives no measurements of CodeMender. Every claim comes from Google and nobody outside Google can check them from this post, so the label is `vendor-claim`.

## Key points

- CodeMender: root cause analysis with fuzzing and theorem provers; "self-validated patching" with critique agents as automated peer reviewers; human sign-off before the final patch.
- AI VRP: one scope and reward table for AI issues. Content-based safety concerns go through in-product feedback.
- SAIF 2.0 adds: an agent risk map, security capabilities across Google agents, and a donation of risk map data to the CoSAI Risk Map.
- The three agent principles: agents have well-defined human controllers, their powers are carefully limited, and their actions and planning are observable.

## Practical takeaways

1. Use the three SAIF 2.0 agent principles as a design review checklist: name the human controller, list and limit each tool power, and log actions and plans.
2. For AI-written patches, copy the pattern: a separate reviewer agent checks correctness and security, and a human approves the merge.
3. If you ship AI features, publish a clear scope for vulnerability reports, as in the AI VRP model.

## Entities

[[google]], [[google-deepmind]], [[saif]], [[codemender]], [[big-sleep]], [[oss-fuzz]], [[darpa]]

## Concepts

[[ai-patching]], [[ai-vulnerability-discovery]], [[coding-agent-security]], [[agent-permissions-and-approvals]], [[coordinated-vulnerability-disclosure]], [[secure-by-design]], [[fuzzing]]

## Notable claims & data

- Google VRPs paid over USD 430,000 for AI-related issues (Google figure, as of the post date).
- The post names Big Sleep and OSS-Fuzz as examples of AI finding zero-days in well-tested software. It gives no counts.

## Connections

[[google-architecting-security-agentic-capabilities-chrome]] applies the "limited powers, observable actions" principles to a browser agent. [[google-gtig-ai-threat-tracker-agentic-threat-activity]] (2026-11-16) lists CodeMender and Big Sleep as part of Google's defenses against the threats it reports.
