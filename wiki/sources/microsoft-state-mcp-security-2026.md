---
title: The state of MCP security in 2026
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jitesh Thakur and Shalabh Pradhan (Microsoft)
date: 2026-06-26 (updated 2026-06-30)
source_url: https://techcommunity.microsoft.com/blog/microsoft-security-blog/the-state-of-mcp-security-in-2026/4531327
source_path: raw/microsoft-state-mcp-security-2026.md
source_id: S106
publisher: Microsoft Security Community Blog
evidence: vendor-claim
edition: MCP security checkpoint, June 2026
models: []
as_of:
status:
superseded_by: []
tags: [mcp, oauth, confused-deputy, rug-pull, shadow-mcp, microsoft]
---

# The state of MCP security in 2026

> A Microsoft checkpoint that lists six MCP risks for 2026 and the control for each: tool poisoning, confused deputy, over-broad access, rug pulls, shadow MCP, and command injection.

## Summary

Microsoft says MCP is now the default way agents reach tools, so its reach is the attack surface. The post gives six risks. For each it names what the risk is, what happens if an attacker uses it, and the controls that help most.

The post claims the authorization model changed the most: MCP servers are now OAuth 2.0 resource servers, and guidance settled on OAuth 2.1, PKCE, and audience-bound tokens. It also says command injection and path traversal in local servers were among the largest classes of MCP vulnerabilities reported in 2026. The post gives no counts, so these are vendor statements.

## Key points

- The six risks: (1) prompt injection and tool poisoning, (2) authorization and the confused deputy, (3) over-broad access and credential aggregation, (4) supply chain and rug pulls, (5) shadow MCP, (6) command injection and sandbox escape.
- "Approval cannot be a one-time event." Pin tool definitions and alert on drift.
- Put an identity-aware gateway in front of every server. Reject any call without a valid audience-bound token.
- Show the full tool call in the approval step, not a summary.
- Run local stdio servers in containers. Block outbound traffic by default.
- The spec does not enforce security. "We reviewed MCP last year" is out of date.

## Practical takeaways

1. Build an inventory of MCP servers in use, including ones that developers run locally. Make it a rule that unregistered servers are not allowed.
2. Pin each server and tool definition. Alert when a description, schema, or version changes.
3. Use only servers that support OAuth 2.1 with PKCE and audience-bound tokens for remote access. Reject tokens that were issued for another server.
4. Request the narrowest OAuth scopes. Use short-lived tokens. Give each agent its own identity.
5. Run local stdio servers in a container with a read-only or minimal mount and no outbound network by default.
6. Patch MCP servers and SDKs on the same schedule as other dependencies.
7. Keep sensitive MCP servers (finance, customer data) in separate agent sessions from general web-facing tools.

## Entities

[[microsoft]], [[owasp]]

## Concepts

[[mcp-security]], [[prompt-injection]], [[agent-identity-and-credentials]], [[agent-sandboxing]], [[software-supply-chain-security]], [[dependency-management]], [[coding-agent-security]]

## Notable claims & data

- Microsoft says it saw command injection and path traversal as "one of the largest classes of MCP vulnerabilities reported this year". No numbers are given.
- The post links a release-candidate announcement dated 2026-07-28, which is later than the post's own dates (2026-06-26, updated 2026-06-30). The wiki does not confirm the release-candidate details.

## Connections

[[microsoft-securing-ai-agents-when-ai-tools-move]] shows one attack (tool poisoning) in detail. [[owasp-mcp-security-cheat-sheet]] and [[owasp-practical-guide-secure-mcp-server-development]] give vendor-neutral controls that match this list. [[openai-mcp-servers]] gives the OpenAI API view of approvals and trusted servers.
