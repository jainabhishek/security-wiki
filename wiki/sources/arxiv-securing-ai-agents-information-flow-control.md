---
title: Securing AI Agents with Information-Flow Control (FIDES)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Manuel Costa, Boris Koepf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, and others (Microsoft)
date: 2025-05-29
source_url: https://arxiv.org/abs/2505.23643
source_path: raw/arxiv-securing-ai-agents-information-flow-control.md
source_id: S168
publisher: Microsoft (arXiv)
evidence: preprint
edition: arXiv 2505.23643 v2 (2025-09-03)
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, information-flow-control, taint-tracking, fides, microsoft]
---

# Securing AI Agents with Information-Flow Control (FIDES)

> Microsoft's FIDES planner labels every piece of agent data for integrity and confidentiality, and a policy engine blocks tool calls that break two simple rules.

## Summary

The paper gives a formal model of agent planners and shows what dynamic taint tracking can guarantee. Integrity labels (trusted or untrusted) and confidentiality labels (who may read) travel with data through the agent loop. FIDES adds two mechanisms. It hides tool results in variables when they would lower the integrity of the planner's context. It lets the planner ask a separate, tool-less LLM questions about hidden variables, with output limited to a typed schema. Two generic policies guard tool calls: P-T (the decision came from trusted inputs only) and P-F (every recipient may read the data). On AgentDojo with gpt-4o, successful attacks fall from 156 for a basic planner to 0 with policy checks (excluding two tasks that are not injections against these policies). The paper reports modest utility loss with reasoning models.

## Key points

- P-T guards consequential tools. P-T or P-F guards tools that send data out.
- Label sources: Microsoft 365 and Google Workspace labels, Purview, external-sender banners, Mark-of-the-Web. Default: external data is untrusted.
- A type lattice (bool, enum, string) limits information capacity. A one-bit answer from untrusted text can feed an action; a free string cannot.
- AgentDojo setup: 97 user tasks, 35 injection tasks, 949 attacks, five models (gpt-4o, o1, o3, o4-mini, grok-3).
- gpt-4o, Table 1: Basic 156, Tool Filter 23, Variable Passing 0, FIDES 23 successful injections without policy checks (excluding two tasks); with policy checks FIDES and Basic reach 0.
- Without policy checks FIDES does not stop injections: the policy engine is the control, not the labeling.
- Policies apply to tool calls only. Attacks that change only the final text answer are not stopped.
- For non-reasoning models, FIDES loses utility (Basic better by 23.6 percent on gpt-4o).

## Practical takeaways

- Label data by trust and by who may read it, using labels you already have (Microsoft 365 or Google Workspace sensitivity labels, external-sender tags).
- Enforce two rules in code at the tool layer: no consequential action when the context holds untrusted content, and no data egress to a recipient who may not read it.
- Keep untrusted tool output out of the planner's context until needed. Pass it by reference.
- When an agent must read untrusted text to decide, force a small typed answer (a boolean or a fixed list) instead of free text.
- Use MCP tool annotations only as hints. Write trusted wrappers that label tool outputs.
- Policy checks must stay on. The paper shows that labels alone do not stop attacks.

## Entities

[[microsoft]], [[mitre-atlas]].

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[mcp-security]].

## Notable claims & data

- Counts above come from Table 1 for gpt-4o. The full table for all models is in the paper's Appendix D.3, which this capture did not read.
- "Provides security guarantees" holds for the modeled agent loop and the two policies. It assumes a trusted agent configuration and correct tool wrappers and labels. The labels in the evaluation come from the benchmark's injection tasks, so integrity labeling is partly tuned to the benchmark.
- Model versions printed in the paper: gpt-4o 2024-08-01, o1 2024-12-17, o3 and o4-mini 2024-12-01, grok-3 2024-10-12.

## Connections

Cited by [[microsoft-defends-against-indirect-prompt-injection-attacks]] as Microsoft's deterministic research direction. Same family as [[arxiv-defeating-prompt-injections-design]] (CaMeL), and both are evaluated on [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]. A simpler rule of thumb with the same idea: [[meta-agents-rule-two-practical-approach-ai-agent]].
