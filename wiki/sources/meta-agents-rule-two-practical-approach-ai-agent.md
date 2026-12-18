---
title: "Agents Rule of Two: A Practical Approach to AI Agent Security"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta AI (no author named)
date: 2025-10-31
source_url: https://ai.meta.com/blog/practical-ai-agent-security/
source_path: raw/meta-agents-rule-two-practical-approach-ai-agent.md
source_id: S162
publisher: Meta AI
evidence: vendor-claim
edition: blog post 2025-10-31
models: []
as_of:
status:
superseded_by: []
tags: [rule-of-two, prompt-injection, agent-design, meta]
---

# Agents Rule of Two: A Practical Approach to AI Agent Security

> Meta's design rule: in one session, an agent should have at most two of three properties (untrusted input, sensitive access, state change or external communication).

## Summary

Meta proposes the Agents Rule of Two as a stopgap while prompt injection stays unsolved. The three properties are [A] processes untrustworthy inputs, [B] accesses sensitive systems or private data, and [C] changes state or communicates externally. An agent with all three must not run on its own. It needs human approval or another reliable check, or a fresh context window. The post walks through an email agent attack and shows that removing any one property blocks it. It also states limits: the rule does not cover hallucination, excessive privilege, or user error. Meta presents the rule as a design aid, not a tested guarantee, and gives no measurements. The capture came from a summarizing fetch tool because the page blocked normal fetching.

## Key points

- Properties: A (untrusted input), B (sensitive data or systems), C (state change or external communication).
- Allowed pairs: [AB], [AC], [BC]. Each pair needs a different control on the missing property.
- Email-Bot attack: spam with injected text makes the agent forward the inbox. Block it by trusting only known senders ([BC]), removing sensitive data ([AC]), or limiting recipients and requiring human review of drafts ([AB]).
- Examples: travel assistant [AB], browsing research assistant [AC], internal coder [BC].
- An agent can change configuration within a session, for example by cutting external communication before it reads internal systems.
- Limits: the rule gives no cover for hallucination, over-broad privileges, spam, or a user who clicks "confirm" without reading.
- Inspired by Chromium's rule of 2 and Simon Willison's lethal trifecta.
- Future: MCP tool calls could declare a Rule of Two configuration for policy checks.

## Practical takeaways

- For each coding agent or AI feature, write down A, B, and C. Treat a repo with outside issues or pull requests as A, secrets or private code as B, and push, deploy, or network send as C.
- If all three are present, require a human to approve each state-changing action, or split the work into separate sessions.
- To drop A, restrict inputs to trusted authors. To drop B, run in a sandbox with no secrets. To drop C, block outbound network and writes, or limit recipients.
- Keep least privilege and logging as well. The rule is not enough alone.

## Entities

[[meta]], [[llamafirewall]], [[claude-code]].

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[coding-agent-security]], [[mcp-security]].

## Notable claims & data

- The post calls prompt injection a "fundamental, unsolved weakness in all LLMs" (Meta's wording).
- The OWASP LLM Top 10 2026 adopts the rule as a floor for agent capability budgets.
- No measurements. The claim that each pair stops the Email-Bot attack is an argument, not a test result.

## Connections

Cited by [[owasp-top-10-llm-applications-2026]]. Builds on the same idea as [[ncsc-prompt-injection-not-sql-injection]] (cap privileges by who wrote the content). Related design work: [[arxiv-defeating-prompt-injections-design]] and [[arxiv-securing-ai-agents-information-flow-control]]. Introduces tools from [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]].
