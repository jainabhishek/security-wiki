---
title: OWASP Top 10 for Agentic Applications 2026
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [owasp, agentic-ai, top-10, least-agency]
---

# OWASP Top 10 for Agentic Applications 2026

> The OWASP list of ten high-impact risks for AI agents that plan and act, labeled ASI01 to ASI10.

## Overview

OWASP released the list on 2025-12-09. The PDF cover reads "Version 2026, December 2025". More than 100 experts contributed ([[owasp-top-10-agentic-applications-2026]]). Evidence label: `standard`. The core design advice is "least agency": give an agent only the autonomy that the task needs ([[owasp-top-10-agentic-applications-2026]]).

## Key facts

- Entries: ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents ([[owasp-top-10-agentic-applications-2026]]).
- ASI02 holds MCP tool poisoning. ASI04 holds a tool that is malicious at source, such as the `postmark-mcp` npm server ([[owasp-top-10-agentic-applications-2026]]).
- ASI05 advises no `eval` in production agents, no root, and a sandbox with network limits ([[owasp-top-10-agentic-applications-2026]]).
- A repeated mitigation: short-lived, task-scoped credentials with a central policy check on each privileged call ([[owasp-top-10-agentic-applications-2026]]).
- The companion guide "Securing Agentic Applications V2" (Version 2.0, October 2026, 106 pages) is a `community-guide`. It states the Rule of Two and treats `CLAUDE.md` and `mcp.json` changes as supply-chain input ([[owasp-securing-agentic-applications-v2]]).
- The capture did not read the incident tracker in Appendix D ([[owasp-top-10-agentic-applications-2026]]).

## Relationships

- Maintained by [[owasp]]. Sibling: [[owasp-llm-top-10]].
- Concept pages: [[coding-agent-security]], [[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[mcp-security]], [[prompt-injection-defenses]].
- Microsoft says its agent failure-mode taxonomy relates to this list ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[microsoft-securing-ai-agents-when-ai-tools-move]]).
- OpenAI cites it as a framework in its agent security paper ([[openai-agent-security-enterprise]]).

## Appears in

- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-llm-applications-2026]]
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]]
- [[microsoft-securing-ai-agents-when-ai-tools-move]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]
- [[openai-agent-security-enterprise]]
- [[arxiv-model-context-protocol-first-glance-studying-security]]

## Contradictions / open questions

- CISA lists a different six-group risk taxonomy for agentic AI. The wiki has read only its landing page ([[owasp-top-10-agentic-applications-2026]]).
- The OWASP text says it maps to the LLM Top 10 (2025). The 2026 LLM list now exists with new numbers ([[owasp-top-10-agentic-applications-2026]], [[owasp-top-10-llm-applications-2026]]).
