---
title: Connect Claude Code to tools via MCP (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/mcp
source_path: raw/anthropic-connect-claude-code-tools-mcp.md
source_id: S124
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16 (newest version named: v2.1.345)
tags: [claude-code, mcp, oauth, project-scope, connectors, prompt-injection, managed-settings]
---

# Connect Claude Code to tools via MCP (Claude Code docs)

> The Anthropic reference for adding MCP servers to Claude Code, with the controls that decide which servers load, what credentials they receive, and which tool calls need a person.

## Summary

The page covers installing MCP servers (HTTP, SSE, stdio, WebSocket), the three scopes (local, project, user), OAuth sign-in, environment variable expansion, claude.ai connectors, MCP events, MCP skills, and elicitation. It opens with a warning to trust each server, because servers that fetch outside content can enable prompt injection. Many sections describe security controls: project-server approval, a rule that never sends the user's credentials to a remote server named by a repo file, pinned OAuth scopes, per-tool approval flags, and organization controls on connector tools.

## Key points

- Project-scoped servers live in `.mcp.json`. Interactive sessions prompt before using them. `claude -p`, Agent SDK, and cloud sessions cannot prompt, so they load project servers without asking.
- A cloned repository cannot approve its own MCP servers through committed settings (`enableAllProjectMcpServers`, `enabledMcpjsonServers`). They stay "Pending approval" in an untrusted folder.
- To keep a server out of any session: `disabledMcpjsonServers` (every mode), `--strict-mcp-config`, or exclude project settings with `--setting-sources`.
- In a remote server's `url` and `headers`, credential variables (such as `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `AWS_BEARER_TOKEN_BEDROCK`, `HTTPS_PROXY`, `NPM_TOKEN`) always read as empty. Anthropic states the aim: stop a project's `.mcp.json` or a plugin from sending these credentials to a named server.
- `oauth.scopes` pins the scopes requested, which is "the supported way" to limit a server to an approved subset.
- `headersHelper` runs a command at connection time. For project and local servers it runs only after the folder is trusted.
- Organization controls on connector tools: `ask` prompts on every call in every mode; `blocked` removes the tool from Claude's list.
- A tool marked `_meta["anthropic/requiresUserInteraction"]: true` prompts on every call, even in `bypassPermissions`, and `dontAsk` denies it.
- MCP events can carry text that steers Claude. Claude can act on them while the user is away.
- Anthropic scans skills from third-party Directory connectors and, optionally, custom connectors. It does not scan skills from servers added with `claude mcp add`.
- Result size: 25,000 tokens default (`MAX_MCP_OUTPUT_TOKENS`); responses over 16 MiB fail.
- First file upload to each connector (except Google Drive, Gmail, Microsoft 365) needs a prompt in any mode.

## Practical takeaways

- Review every change to `.mcp.json` in code review. Treat it as executable configuration, since a server can run a local command.
- In CI that runs `claude -p` over a repo, pass `--strict-mcp-config` with your own `--mcp-config`, because project servers load without a prompt. `disabledMcpjsonServers` blocks only the server names that you list, so it does not cover a server that a pull request adds.
- Deploy `managed-mcp.json` or `allowedMcpServers` and `deniedMcpServers` in managed settings so only vetted servers load. Use `disableClaudeAiConnectors` if connectors are not approved.
- Pin `oauth.scopes` to the minimum scopes for each server (for example read-only scopes).
- Do not put long-lived tokens in `.mcp.json`. Use `${VAR}` with your own variable name, or a `headersHelper` that returns short-lived tokens.
- Mark destructive tools in servers you build with `_meta["anthropic/requiresUserInteraction"]: true`. Set `readOnlyHint` on read-only tools.
- Do not subscribe to MCP events from servers that relay text written by outsiders (public chat, email, tickets) unless a person reviews it.
- Add `deny` rules such as `Skill(mcp__<server>__*)` for servers whose skills you have not reviewed.

## Entities

[[claude-code]], [[anthropic]].

## Concepts

[[mcp-security]], [[agent-configuration-attacks]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[coding-agent-security]].

## Notable claims & data

- Output limits: warning at 10,000 tokens, default cap 25,000, file spill over 50,000 characters, HTTP and SSE response cap 16 MiB.
- Hook `timeout`: `headersHelper` gives up after 10 seconds.
- `docs` evidence. No measurement of attack rates.

## Connections

- Pairs with [[anthropic-choose-permission-mode]] (modes and MCP approval), [[anthropic-hooks-reference]] (`mcp_tool` hooks and `Elicitation` hooks), and [[anthropic-configure-auto-mode]].
