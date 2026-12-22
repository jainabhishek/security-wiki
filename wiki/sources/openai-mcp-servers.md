---
title: MCP servers (API guide)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated (page mentions a 2026-09-01 change)
source_url: https://developers.openai.com/api/docs/guides/tools-connectors-mcp
source_path: raw/openai-mcp-servers.md
source_id: S104
publisher: OpenAI API docs
evidence: docs
edition: OpenAI Responses API MCP tool, as read 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [mcp, openai, responses-api, approvals, connectors]
---

# MCP servers (API guide)

> The OpenAI API guide for connecting models to remote and private MCP servers, with a "Risks and safety" section on prompt injection, approvals, and trusted servers.

## Summary

The guide shows how to add an MCP server to a Responses API request. The API lists the server's tools, then the model calls them. A developer can restrict tools with `allowed_tools` and control approvals with `require_approval`. Approval is on by default: OpenAI asks before any data goes to a connector or remote server.

The "Risks and safety" section lists six practices. Treat prompt injection as a main risk. Require approval for sensitive actions. Do not trust URLs in tool output. Use official servers, not aggregators. Log the data you send. Remember that server tool behavior can change without notice.

## Key points

- `require_approval` takes `"always"`, `"never"`, or `{"never": {"tool_names": [...]}}`. The default is to require approval.
- The approval objects are `mcp_approval_request` and `mcp_approval_response`. One approval covers one call.
- `allowed_tools` limits which server tools the model sees.
- Secure MCP Tunnel (`openai/tunnel-client`) connects private servers without public exposure.
- The API does not store the `authorization` value. Send it on every request.
- `connector_id` is deprecated for models released after 2026-09-01. Use `server_url` or `tunnel_id`.
- With `store=true`, the API logs data sent to MCP servers for 30 days unless Zero Data Retention is on.

## Practical takeaways

1. Keep `require_approval` at its default for any server that handles customer or company data. Use `{"never": {"tool_names": [...]}}` only for named read-only tools on servers you trust.
2. Set `allowed_tools` to the smallest list the task needs.
3. Split tasks that mix untrusted web content with private data into two requests. Give the first only web search. Give the second only the internal tool. The guide shows this for CRM data.
4. Connect to the official server run by the service owner (`mcp.stripe.com`, not a copy). Do a data review before you use an aggregator.
5. Keep your own log of data sent to MCP servers, and review it on a schedule.
6. Do not follow or embed URLs from tool output without a domain check.
7. Report a malicious MCP server to `security@openai.com`.

## Entities

[[openai]], [[codex]]

## Concepts

[[mcp-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[coding-agent-security]]

## Notable claims & data

- The page gives an exfiltration example: a page tells the model to put a CRM email address into a URL, and fetching the URL leaks it "even if the CRM tool only allows reads".
- OpenAI says built-in safeguards help detect and block hidden instructions from malicious servers. The page gives no detection rate.

## Connections

[[owasp-mcp-security-cheat-sheet]] and [[owasp-practical-guide-secure-mcp-server-development]] give vendor-neutral controls for the same risks. [[microsoft-state-mcp-security-2026]] reports on the wider MCP threat picture. [[openai-agent-approvals-security]] covers approvals in Codex.
