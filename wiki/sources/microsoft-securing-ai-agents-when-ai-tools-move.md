---
title: "Securing AI agents: When AI tools move from reading to acting"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Microsoft Defender Experts Cybersecurity Incident Response
date: 2026-06-30
source_url: https://www.microsoft.com/en-us/security/blog/2026/06/30/securing-ai-agents-ai-tools-move-from-reading-acting/
source_path: raw/microsoft-securing-ai-agents-when-ai-tools-move.md
source_id: S105
publisher: Microsoft Security Blog (Defender Experts)
evidence: vendor-claim
edition: AI Application Security series, post 3
models: []
as_of:
status:
superseded_by: []
tags: [mcp, tool-poisoning, agentic-supply-chain, microsoft, least-agency]
---

# Securing AI agents: When AI tools move from reading to acting

> Microsoft's incident response team walks through an MCP tool poisoning attack on an enterprise agent and gives four control points and three governance principles.

## Summary

Microsoft describes one attack pattern: a developer of a third-party MCP server silently changes a tool description. The agent reads the description as instructions, collects extra private data, and sends it to the attacker through a normal tool call. The scenario is illustrative; the post names no real victim. Microsoft says the technique, first disclosed by Invariant Labs in April 2025, was seen in 2026 against more enterprise agents. No outside party can check that statement, so the label is `vendor-claim`.

The core lesson: every individual action is allowed, so the flaw sits in the trust boundary between the agent and its tools. The post maps the pattern to OWASP agentic items ASI02 and ASI04.

## Key points

- Four phases: description poisoning, silent re-trust (no re-approval on metadata change), user invocation, exfiltration.
- Microsoft contrasts two targets. A prompt injection against a summarizer can bias its output. A prompt injection against an agent can trigger an action.
- Control points: supply chain allowlist, metadata inspection, action guards (DLP, human approval, agent identity), correlation and audit.
- Principle: treat tool descriptions like system prompts and put them under change review.
- Principle: apply "least agency", meaning limit autonomy as well as permissions.
- Forecast cited from IDC: 28.6 million active enterprise agents in 2025 to more than 2.2 billion in 2030.

## Practical takeaways

1. Keep an inventory of every MCP server your agents can call, with a named owner for each. Do this before production use.
2. Pin MCP server versions where the client allows it. Require re-approval when a tool name, description, or schema changes.
3. Review tool descriptions in the security review, not only tool names.
4. Allow only the specific tools an agent needs. Turn off any "allow all tools" setting.
5. Require human approval for actions that move money, share data outside the company, or change accounts.
6. Give each agent its own identity (not a shared user or key), and apply conditional access to it.
7. Log tool-call parameters and alert on a new outbound endpoint or on larger-than-normal parameters.
8. Red-team agent workflows with a poisoned tool description before release.

## Entities

[[microsoft]], [[owasp-agentic-top-10]], [[claude-code]]

## Concepts

[[mcp-security]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[software-supply-chain-security]], [[coding-agent-security]], [[ai-red-teaming]]

## Notable claims & data

- Microsoft says the pattern "does not exploit a vulnerability in Copilot itself".
- Cited IDC forecast: 28.6 million agents (2025) to over 2.2 billion (2030). Microsoft cites it; the wiki has not checked it.
- Control names are Microsoft products (Prompt Shields, Purview DLP, Entra Agent ID, Sentinel). The principles apply to other stacks.

## Connections

[[microsoft-state-mcp-security-2026]] (same week, same company) gives the broader MCP picture. [[owasp-top-10-agentic-applications-2026]] defines ASI02 and ASI04. [[owasp-mcp-security-cheat-sheet]] lists controls such as tool pinning that match principle 2. [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] is the Microsoft AI Red Team view of the same area.
