---
title: Security & Privacy (Plugins)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated
source_url: https://developers.openai.com/plugins/guides/security-privacy
source_path: raw/openai-security-privacy.md
source_id: S149
publisher: OpenAI Developers
evidence: docs
edition: live docs, captured 2026-12-16
tags: [plugins, mcp, least-privilege, data-minimization, oauth, csp]
---

# Security & Privacy (Plugins)

> OpenAI's rules for people who build ChatGPT plugins: least privilege, minimal data, server-side input checks, human confirmation for irreversible actions, and OAuth rules.

## Summary

The page treats every MCP server and UI component in a plugin as production software. It states three principles (least privilege, explicit consent, defense in depth) and then gives rules for data handling, prompt injection and write actions, widget network access, authentication, and operations. Most rules limit what a tool asks for and returns, so an injected or malicious server learns less. The page describes what OpenAI requires or expects of plugin builders. It gives no test results.

## Key points

- Input schemas: no full conversation history, no transcripts, no prior-turn arrays, no precise location. A short task-specific intent field is allowed.
- Responses: only data relevant to the request. No session IDs, trace IDs, request IDs, timestamps, or logging metadata unless strictly needed.
- The MCP server must not pull, rebuild, or infer the full chat log.
- Prompt injection: review tool descriptions regularly, validate all inputs server-side even if the model supplied them, and require human confirmation for irreversible operations.
- Widgets run in a sandboxed iframe with a strict Content Security Policy. Allowlists for the widget do not restrict requests inside an embedded page, which has its own CSP.
- OAuth 2.1 authorization-code flow, with CIMD preferred. Check scopes on every tool call. Return `401` for expired or malformed tokens. Avoid long-lived secrets.
- Operations: security review before launch, alerts on repeated errors or failed authentication, and patched dependencies and build tooling.

## Practical takeaways

- Review each MCP tool's input schema. Delete any field that is not needed for the tool's stated purpose.
- Validate every input on the server. The model can pass attacker-chosen values.
- Check the token scope inside each tool handler, not only at login.
- Make irreversible tools ask for human confirmation. Describe them in the tool description.
- Redact PII in logs. Keep correlation IDs, not raw prompts.
- Alert on repeated `401` responses and failed sign-ins on the MCP server.
- Patch the server's dependencies and build tools on a schedule. Pin them.
- Add injection test prompts to your QA suite for every plugin release.

## Entities

[[openai]] · [[codex]]

## Concepts

[[mcp-security]] · [[llm-application-security]] · [[prompt-injection]] · [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]] · [[secure-coding]] · [[dependency-management]]

## Notable claims & data

- The page tells builders to assume prompt injection reaches their server. It does not say how often.
- Widget origins derive from the exact MCP server URL. A change of URL breaks browser storage and may need CORS and `frame-ancestors` updates.

## Connections

- Server-side rules complement the risk table in [[openai-building-mcp-servers-plugins-api-integrations]] and the client settings in [[openai-model-context-protocol]].
- Same least-privilege and approval theme as [[google-saif-components-generative-ai-systems]] and [[github-s-agentic-security-principles-make-ai]].
