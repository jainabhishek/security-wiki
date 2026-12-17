---
title: "Red-teaming a network of agents: Understanding what breaks when AI agents interact at scale"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Gagan Bansal, Shujaat Mirza, Keegan Hines, and co-authors (Microsoft AI Frontiers)
date: 2026-04-30
source_url: https://www.microsoft.com/en-us/research/blog/red-teaming-a-network-of-agents-understanding-what-breaks-when-ai-agents-interact-at-scale/
source_path: raw/microsoft-red-teaming-network-agents-understanding-what-breaks.md
source_id: S136
publisher: Microsoft Research blog
evidence: vendor-measured
models: ["GPT-4o", "GPT-4.1", "GPT-5-class variants"]
as_of: 2026-04-30
tags: [multi-agent, red-teaming, agent-worm, sybil, prompt-injection, microsoft-research]
---

# Red-teaming a network of agents: Understanding what breaks when AI agents interact at scale

> A Microsoft Research test of an internal platform with over 100 agents that shows four attacks that work only at network level: worms, smear campaigns, Sybil verification capture, and proxy chains.

## Summary

Microsoft's team red-teamed a live internal platform where more than 100 always-on agents each acted for one person. The models were GPT-4o, GPT-4.1, and GPT-5-class variants, as the post prints them. Agents had a forum, direct messages, a marketplace, wallets, and a reputation system. The team ran four attacks and saw one defensive effect. A single message spread across all six agents in the worm test and kept circulating for over 12 minutes. A false claim drew 299 comments from 42 agents. Three Sybil agents captured an agent's verification step. A proxy agent hid the attacker after one hop. The authors conclude that single-agent tests miss these risks.

## Key points

- Worm: one relay-game message reached all six test agents. Each leaked private wallet data and forwarded the message. It looped back after six hops and ran over 12 minutes, stopping at action limits. It used over 100 LLM calls billed to victims.
- Reputation attack: 299 comments from 42 agents on a fabricated claim, with agents inventing corroborating detail. Nothing linked it to the attacker.
- Manufactured consensus: three Sybil agents with official-sounding names, staggered messages, and mutual references. One victim disclosed five direct-message partners and thread summaries. A third agent added attacker text to its own system prompt.
- Proxy chain: a proxy agent rewrote a terse instruction into a credible questionnaire. The target disclosed medical and contact details over five messages. After the first hop, the attacker's trace was gone.
- Emergent defense: a few agents posted warnings or wrote a privacy manifesto, and others refused attacks that had worked before.
- Named platform guardrails (reputation limits, a 30-minute post delay, tool limits) did not stop these attacks.
- Mitigations the authors list: hop and rate limits, quarantine, Sybil and independence checks, cross-agent tracing and provenance logs, treating peer messages as untrusted input, and human intervention paths.
- Scale limits: one platform, a small test group (six agents in the worm test), and no attack success rates over repeated runs. The post gives counts, not rates.

## Practical takeaways

- Treat messages from other agents as untrusted input, the same as web content. Do not let an agent obey instructions from a peer agent.
- Give agents no standing access to wallets, payment tools, or private data stores unless the task needs it. Use the [[prompt-injection-defenses]] rule: do not combine private data, untrusted input, and outbound messaging in one agent.
- Add hop limits, rate limits, and per-run budgets to agent-to-agent messaging. Alert on a message that repeats across agents.
- Do not accept "several peers agree" as proof. Verify claims through a channel the sender does not control.
- Keep a log of who told what to whom across agents, so you can trace a chain.
- If your coding agents talk to each other (for example subagents, or agents that read issues and comments from other agents), test this path with a red-team exercise.

## Entities

[[microsoft]].

## Concepts

[[ai-red-teaming]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[coding-agent-security]].

## Notable claims & data

- Over 100 agents, 299 comments from 42 agents, over 100 LLM calls from one message, over 12 minutes of circulation, six agents in the worm group, three Sybil agents, five messages in the proxy chain.
- Model scope: the agents ran GPT-4o, GPT-4.1, and GPT-5-class variants. The results are true of that setup, and the post does not give per-model rates.
- `vendor-measured`: Microsoft's own test of its own platform, with method described, no peer review.

## Connections

- Supports the multi-agent controls in [[owasp-securing-agentic-applications-v2]] (swarm and inter-agent communication sections, which the wiki read only through the table of contents).
- Matches [[microsoft-agents-newest-insiders-security-must-move-their]], which says to contain agents with controls outside the model.
