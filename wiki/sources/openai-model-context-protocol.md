---
title: Model Context Protocol (Codex docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated
source_url: https://developers.openai.com/codex/mcp
source_path: raw/openai-model-context-protocol.md
source_id: S147
publisher: OpenAI Developers
evidence: docs
edition: live docs, captured 2026-12-16
tags: [codex, mcp, oauth, config-toml, tool-allowlist, approvals]
---

# Model Context Protocol (Codex docs)

> OpenAI's reference for connecting MCP servers to Codex and ChatGPT: the settings that control authentication, tool allow lists, and approval modes.

## Summary

The page explains how Codex stores MCP server settings in `config.toml` and how the ChatGPT desktop app, Codex CLI, and IDE extension share them. It covers STDIO and Streamable HTTP servers, bearer-token and OAuth sign-in (with CIMD and DCR registration), and enterprise controls in ChatGPT. For security, the useful parts are the per-tool controls: `enabled_tools`, `disabled_tools`, `default_tools_approval_mode`, and per-tool `approval_mode`. The page has no section on tool poisoning or prompt injection. Those controls are the knobs a team can set.

## Key points

- Tool allow and deny lists: `enabled_tools`, then `disabled_tools` (applied after). Approval modes: `auto`, `prompt`, `writes`, `approve`. `writes` prompts for tools not marked read-only.
- Project-scoped MCP settings in `.codex/config.toml` load only in trusted projects.
- `env_vars` forwards only the variable names you list. `bearer_token_env_var` reads a token from the environment, so the token stays out of the file.
- If no credential source resolves for an HTTP server, Codex can connect without authentication.
- A pre-registered OAuth client secret saved with `--oauth-client-secret` is written to `config.toml` in plain form. The page says to keep that file private and out of version control.
- Codex rejects an OAuth response with a mismatched `iss`. It also rejects a missing `iss` when the server advertises issuer support. It does not exchange the code in either case.
- Non-local OAuth callback URLs bind to `0.0.0.0`.
- Enterprise ChatGPT: "Create plugins with MCPs" and "Upload plugins" permissions are off by default. Admins control which plugins and tools are available.
- Admin MCP hooks do not give a complete audit trail through the Compliance API.

## Practical takeaways

- For every MCP server, set `enabled_tools` to the tools you need, and put destructive tools in `disabled_tools`.
- Set `default_tools_approval_mode = "writes"` or `"prompt"` for servers that can change data. Use `approve` only for tools you trust fully.
- Pass tokens with `bearer_token_env_var` or OAuth. Do not write tokens in `http_headers`.
- Add `.codex/config.toml` and `~/.codex/config.toml` to your secret-scan rules, because `oauth.client_secret` lands there in plain text.
- Review `.codex/config.toml` changes in pull requests. A project file can add an MCP server, and it loads when the project is trusted.
- In ChatGPT Enterprise, keep "Create plugins with MCPs" and "Upload plugins" limited to a few owners.
- Do not rely on MCP hooks as your audit log. Send tool-call logs to your own store.

## Entities

[[codex]] · [[openai]] · [[github]]

## Concepts

[[mcp-security]] · [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]] · [[agent-configuration-attacks]] · [[secrets-management]] · [[coding-agent-security]]

## Notable claims & data

- Defaults named on the page: `startup_timeout_sec = 10`, `tool_timeout_sec = 60`, `mcp_optional_startup_grace_ms = 1000`, `auth = oauth`.
- The page says CIMD documents live under `https://chatgpt.com/oauth/codex/`.
- The listed URL redirects to `learn.chatgpt.com/docs/extend/mcp`.

## Connections

- The plugin-side security review is in [[openai-building-mcp-servers-plugins-api-integrations]] and [[openai-security-privacy]].
- The attacks these controls address are measured in [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]] and described in [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]].
- Command-level gating for the same tool is in [[openai-rules]].
