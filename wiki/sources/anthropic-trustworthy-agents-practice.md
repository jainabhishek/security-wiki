---
title: Trustworthy agents in practice
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic (Frontier Red Team)
date: 2026-04-09
source_url: https://www.anthropic.com/research/trustworthy-agents
source_path: raw/anthropic-trustworthy-agents-practice.md
source_id: S153
publisher: Anthropic
evidence: vendor-claim
tags: [agents, harness, plan-mode, prompt-injection, human-oversight]
---

# Trustworthy agents in practice

> Anthropic's position paper: an agent has four layers (model, harness, tools, environment), and security needs controls at all four.

## Summary

Anthropic defines an agent as a model that plans, acts, observes, and adjusts in a loop. It splits an agent into four parts and says a good model can still fail through a weak harness, a broad tool, or an exposed environment. The post describes Plan Mode and per-action permissions as human-control features. It says prompt injection has no complete defense and asks standards bodies for shared benchmarks.

## Key points

- Four layers: model, harness, tools, environment. Each is both capability and oversight.
- Per-action permissions: always allow, needs approval, block. Plan Mode in Claude Code moves review from each step to the whole plan, to reduce approval fatigue.
- Anthropic reports that on complex tasks Claude's check-in rate roughly doubles while user interruptions rise only slightly. No figures are given in this post.
- Prompt injection: layered defenses (training, traffic monitoring, external red teams) reduce risk but give no guarantee.
- Anthropic asks NIST and industry for independent shared benchmarks, and donated MCP to the Linux Foundation's Agentic AI Foundation.

## Practical takeaways

- Review all four layers when you deploy an agent: instructions and guardrails, tool scopes, and what files, networks, and credentials the environment exposes.
- Grant the least tool permissions that work. Start with "needs approval" for any action that sends or deletes data.
- Prefer plan review for long tasks, so approvals stay meaningful.
- Assume prompt injection can succeed. Limit what a hijacked agent can reach.

## Entities

[[anthropic]], [[claude-code]], [[model-context-protocol]], [[nist]]

## Concepts

[[coding-agent-security]], [[agent-permissions-and-approvals]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-sandboxing]]

## Notable claims & data

- The check-in finding is attributed to Anthropic's separate research on agent autonomy. This post gives no numbers.

## Connections

Feeds the NIST work in [[nist-ai-agent-standards-initiative]] and [[nist-caisi-issues-request-information-securing-ai-agent]]. Related: [[anthropic-choose-permission-mode]].
