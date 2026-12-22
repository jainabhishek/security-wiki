---
title: "Security (Claude Code docs)"
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living (read 2026-12-16)
source_url: https://code.claude.com/docs/en/security
source_path: raw/anthropic-security.md
source_id: S100
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read on 2026-12-16 (auto mode default for interactive terminal and VS Code)
models: []
as_of:
status:
superseded_by: []
tags: [claude-code, permissions, sandboxing, prompt-injection, mcp, managed-settings]
---

# Security (Claude Code docs)

> Anthropic's documentation of Claude Code's permission modes, built-in protections, prompt injection safeguards, MCP and cloud security, and team practices.

## Summary

The page says a session's permission mode decides what Claude Code does without asking. Auto mode (the starting mode for interactive terminal and VS Code sessions on 2026-12-16) uses a separate classifier model to review actions. Manual mode starts read-only and asks before edits and commands. Built-in protections: an optional sandboxed Bash tool, a working directory boundary that is a prompt (not an enforcement), allowlists for safe commands, and Accept Edits mode. For prompt injection it lists approval prompts for network commands, WebFetch page summaries by a separate model call, workspace trust dialogs, fail-closed command matching, and prompts for commands it cannot analyze. The page notes that no system is immune. It describes cloud sessions (isolated VM, server-side GitHub credential, push restrictions) and tells teams to use managed settings. It is vendor documentation of product behavior, so the label is `docs`. It is not an independent test of those protections.

## Key points

- Auto mode: a classifier model reviews actions; explicit ask and deny rules still apply; organizations can turn it off.
- The working directory boundary is a permission prompt. An approved Bash command can still write anywhere your user account can. Sandboxing enforces limits at the OS level.
- `curl` and `wget` prompt by default in Manual mode. A deny rule matches the command text, so it does not stop other ways to reach the network. Sandbox network isolation does not depend on command text.
- A `-p` session shows neither the workspace trust dialog nor the `.mcp.json` approval prompt.
- `.mcp.json` does not show all servers: other scopes, claude.ai connectors, and plugins can add servers.
- Anthropic reviews connectors against listing criteria but does not security-audit MCP servers.
- Cloud sessions: the GitHub credential never enters the VM; the proxy rejects tag pushes and branch deletions; branch protection that the connected access can bypass does not block pushes.
- Credentials: macOS Keychain, or a mode `0600` file on Linux.
- Windows: do not enable WebDAV.
- Team controls: managed settings, `ConfigChange` hooks to audit or block settings changes, OpenTelemetry metrics, `/permissions` audits.

## Practical takeaways

1. Roll out managed settings to every developer machine. Share a reviewed permission configuration through version control.
2. Turn on Bash sandboxing (`/sandbox`) and require it by policy. Do not rely on the working directory boundary.
3. Use a virtual machine for scripts and tool calls that touch untrusted content. For extra isolation around sensitive code, run Claude Code in the sandbox runtime or a dev container.
4. Add deny rules for `curl` and `wget` where you need them blocked, and use sandbox network isolation for real enforcement.
5. Use managed MCP configuration to allow only approved servers. Review plugins and connectors, not only `.mcp.json`.
6. Add a `ConfigChange` hook that logs or blocks settings changes during sessions.
7. Do not run `-p` (non-interactive) sessions in untrusted checkouts, since they skip the trust prompts.
8. For cloud sessions, set branch protection rules that the connected GitHub access cannot bypass.
9. Audit `/permissions` on a schedule, and decide per team whether auto mode is allowed.
10. Report Claude Code vulnerabilities through Anthropic's HackerOne program, not publicly.

## Entities

[[anthropic]] · [[claude-code]] · [[github]]

## Concepts

[[coding-agent-security]] · [[agent-permissions-and-approvals]] · [[agent-sandboxing]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[mcp-security]] · [[agent-configuration-attacks]] · [[agent-identity-and-credentials]] · [[repository-access-control]] · [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- Anthropic claims no system is completely immune to all attacks (`docs`).
- The page names `/security-review` as an on-demand security pass over branch changes.
- No success-rate or attack-rate numbers appear on the page.

## Connections

- Details of the sandbox: [[anthropic-bash-sandboxing-overview]].
- The `.mcp.json` and trust prompts relate to config-file attacks tracked on [[agent-configuration-attacks]].
- The cloud credential design (server-side proxy) is an example of agent credential isolation, see [[agent-identity-and-credentials]].
