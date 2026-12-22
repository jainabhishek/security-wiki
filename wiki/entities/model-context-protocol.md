---
title: Model Context Protocol (MCP)
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-21
tags: [mcp, agent-protocol, tool-poisoning, oauth]
---

# Model Context Protocol (MCP)

> An open protocol that lets an AI client call tools and read data on a server.

## Overview

Anthropic created MCP and donated it to the Linux Foundation's Agentic AI Foundation ([[anthropic-trustworthy-agents-practice]]). Servers run locally over stdio or on a network over HTTP ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]). Microsoft calls MCP the default way agents reach tools ([[microsoft-state-mcp-security-2026]]). The concept page [[mcp-security]] holds the checklist. This page holds the facts about the protocol.

## Key facts

- Spec edition: the sources do not state a current spec revision date. One source names version 2025-06-18 for tool annotations. Microsoft mentions a release candidate with a link dated 2026-07-28 ([[arxiv-securing-ai-agents-information-flow-control]], [[microsoft-state-mcp-security-2026]]).
- Microsoft reports (`vendor-claim`) that MCP servers are now OAuth 2.0 resource servers, with guidance settled on OAuth 2.1, PKCE, and audience-bound tokens ([[microsoft-state-mcp-security-2026]]).
- Tool poisoning hides instructions in a tool description. MCPTox (AAAI 2026) built 1348 cases from 45 live servers and 353 tools. Average attack success over 20 model settings was 36.5%. The best refusal rate was below 3%. Models were older ones ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- A preprint scanned 1,899 open-source servers (data as of 2025-06-01). 7.2% had a general vulnerability and 5.5% of a 73-server sample showed tool poisoning ([[arxiv-model-context-protocol-first-glance-studying-security]]).
- A July 2026 preprint found 640 live servers and audited 414. It reports 91.8% (380 of 414) without OAuth and 68 reportable vulnerabilities ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
- OWASP files MCP tool poisoning under ASI02 and a source-malicious server such as `postmark-mcp` under ASI04 ([[owasp-top-10-agentic-applications-2026]]).
- The OWASP cheat sheet advises pinning the whole tool definition by hash ([[owasp-mcp-security-cheat-sheet]]).
- Claude Code never sends credential variables to a server named by a repo file, and a cloned repo cannot approve its own servers ([[anthropic-connect-claude-code-tools-mcp]]).
- Codex has per-tool `approval_mode` and `enabled_tools` settings, and does not sandbox stdio server start commands ([[openai-model-context-protocol]], [[openai-inside-the-codex-sandbox]]).
- Anthropic proposes presenting servers as code files that the agent calls from a sandbox. It names a sandbox need as the cost ([[anthropic-code-execution-mcp-efficient-agents]]).
- Anthropic's report on an AI-orchestrated espionage campaign says the attacker's tools came often through MCP, such as password crackers and network scanners ([[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]).

## Relationships

- Used by [[claude-code]], [[codex]], and [[gemini-cli]].
- Concept pages: [[mcp-security]], [[agent-identity-and-credentials]], [[prompt-injection]], [[software-supply-chain-security]].
- Lists: [[owasp-agentic-top-10]].

## Appears in

- [[anthropic-code-execution-mcp-efficient-agents]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-trustworthy-agents-practice]]
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]
- [[anthropic-scone-bench]]
- [[arxiv-model-context-protocol-first-glance-studying-security]]
- [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]
- [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]
- [[microsoft-state-mcp-security-2026]]
- [[openai-model-context-protocol]]
- [[openai-building-mcp-servers-plugins-api-integrations]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[github-ai-supported-vulnerability-triage-github-security-lab]]

## Contradictions / open questions

- MCPTox: the abstract says 10 risk categories and the introduction says 11 ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- The 687 shell-capable tool instances are counted over a 640-server pool in one place and a broader set in another ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
- The Microsoft post is dated 2026-06-26 but links a release-candidate post dated 2026-07-28. Treat the release-candidate details as unconfirmed ([[microsoft-state-mcp-security-2026]]).
- The 2025 server data and the 2026 server data differ in method and cannot give a trend ([[arxiv-model-context-protocol-first-glance-studying-security]], [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
