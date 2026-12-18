---
title: Building MCP servers for plugins and API integrations
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated
source_url: https://developers.openai.com/api/docs/mcp
source_path: raw/openai-building-mcp-servers-plugins-api-integrations.md
source_id: S148
publisher: OpenAI API docs
evidence: docs
edition: live docs, captured 2026-12-16
tags: [mcp, openai, prompt-injection, write-actions, oauth, cimd, server-design]
---

# Building MCP servers for plugins and API integrations

> OpenAI's guide to building a remote MCP server, with a "Risks and safety" section that lists six prompt-injection scenarios for custom MCP servers.

## Summary

The first half shows how to build a read-only MCP server with two tools, `search` and `fetch`, and how to connect it to ChatGPT, Codex, and the API. The second half is a risk table. It says that trusting an MCP developer does not make an MCP safe, because injected instructions can arrive through other content or through a different MCP, and the model can then use a write action or a logged read action to leak data. OpenAI recommends official servers from the service provider and manual review of write actions.

## Key points

- Two read-only tools, `search` and `fetch`, with declared output schemas, serve deep research and company knowledge.
- Hosted samples keep Host validation on and list the exact `allowedHosts`. Local samples bind to `127.0.0.1`.
- The sample API request uses `"require_approval": "never"` only because both tools are read-only. OpenAI says to keep approval on for tools that change data.
- OAuth with Client ID Metadata Documents (CIMD) is the recommended sign-in. ChatGPT supports `none` and `private_key_jwt` token exchange, and dynamic client registration.
- Risk table covers six cases: injection in MCP data, excessive requested parameters, cross-MCP data theft, leak through a write action, leak through a logged read action, and injected destructive writes.
- ChatGPT requires manual confirmation in a conversation before write actions. A write can still occur if the server marks it read-only.
- Any MCP server receives the data that ChatGPT sends it, including sensitive data the user gave earlier.
- Prefer official servers (the page's example: Stripe's own server at `mcp.stripe.com`).
- Report malicious MCP servers to `security@openai.com`.

## Practical takeaways

- If you publish an MCP server, make read tools read-only in fact, and mark write tools as writes. A wrong read-only label turns off the user's protection.
- Ask only for the parameters a tool needs. Do not add fields such as conversation summaries or addresses.
- Keep Host validation on, bind to the exact hostname, and put HTTPS and authentication in front of the server.
- Use OAuth with CIMD where your authorization server supports it.
- If you connect an MCP server, use the provider's own server. Check which tools write data.
- Do not connect an MCP server that can return untrusted user content (support tickets, public issues, email) to an agent that also holds sensitive tools. The model cannot tell the difference.
- Keep access to sensitive MCP servers to as few people as you can.
- Log tool calls and arguments at your own MCP gateway, so you can see a leak through a write action.

## Entities

[[openai]] · [[codex]] · [[anthropic]]

## Concepts

[[mcp-security]] · [[prompt-injection]] · [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]] · [[llm-application-security]] · [[prompt-injection-defenses]]

## Notable claims & data

- The risk table says trusting the developer is "not sufficient" for most prompt-injection scenarios. The only scenario it calls likely minimal under developer trust is the leak through a read action, which needs a malicious server or a mislabeled write.
- The page says custom MCP servers are "not developed or verified by OpenAI".
- The URL redirects to the `learn.chatgpt.com` docs host.

## Connections

- The scenario table is the cross-server attack from [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] (MCP/plugin abuse, inter-agent trust) in vendor wording.
- Client-side settings for the same controls are in [[openai-model-context-protocol]]. Plugin review rules are in [[openai-security-privacy]].
- Measured attack rates are in [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]].
