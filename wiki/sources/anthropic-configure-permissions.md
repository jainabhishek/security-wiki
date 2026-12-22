---
title: Configure permissions (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-21
author: Anthropic
date: living page, read 2026-12-16
source_url: https://code.claude.com/docs/en/permissions
source_path: raw/anthropic-configure-permissions.md
source_id: S102
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16 (names versions up to v2.1.345)
models: []
as_of:
status:
superseded_by: []
tags: [claude-code, permissions, sandbox, managed-settings, hooks]
---

# Configure permissions (Claude Code docs)

> The Claude Code reference for permission rules, permission modes, working directories, workspace trust, and managed settings. It states what Claude Code enforces and what it does not.

## Summary

The page describes how Claude Code decides whether a tool call runs. A call meets three rule kinds in order: deny, ask, allow. The first match wins. Claude Code enforces rules itself, so text in a prompt or `CLAUDE.md` cannot change them. Six permission modes set the default behavior, from `default` (Manual) to `bypassPermissions`.

The page is frank about limits. A Bash rule matches command text, not the program. `Bash(curl *)` does not stop `/usr/bin/curl` or `sh -c 'curl ...'`. The page says these rules are not a security boundary and points to the sandbox and PreToolUse hooks for real enforcement. It also says the sandbox "isn't a security boundary".

Managed settings let an administrator set rules that users cannot override. Project settings from a repository grant capability only after the user accepts the workspace trust dialog.

## Key points

- Rule order is deny, then ask, then allow. A broad deny beats a narrow allow (section "Manage permissions").
- A bare tool name in deny removes the tool from Claude's context. A scoped deny only blocks matching calls.
- `permissions.disableBypassPermissionsMode` and `permissions.disableAutoMode` (value `"disable"`) switch modes off. The page says to put them in managed settings.
- `permissions.denyInsteadOfPrompting: true` denies calls that would prompt, so unattended sessions keep working.
- `bypassPermissions` also skips prompts for protected paths such as `.git` and `.claude`. The page says to use it only in containers or VMs.
- Wrappers `timeout`, `time`, `nice`, `nohup`, `stdbuf`, `command`, `builtin`, `noglob` are stripped before matching. `npx`, `docker exec`, `devbox run`, `mise exec`, `direnv exec` are not, so `Bash(devbox run *)` matches `devbox run rm -rf .`.
- Argument-constrained rules such as `Bash(curl http://github.com/*)` miss option order, `https://`, redirects, and variables.
- `Read` and `Edit` rules use gitignore patterns. `//path` is absolute; a single `/path` anchors at the settings source.
- `Read` deny is best effort for non-file-tool paths. Bash can read a denied file through `grep -r` or a script.
- A PreToolUse hook cannot override a deny or ask rule. A hook that exits with code 2 blocks the call before allow rules run.
- In auto mode (v2.1.345+), an `"allow"` from a hook inside a skill, command, or subagent is ignored.
- `permissions.blockReadsOutsideWorkingDirectories` and `permissions.blockWritesOutsideWorkingDirectories` (v2.1.314+) hold in every mode. The write key does not limit shell commands, MCP tools, or hook programs.
- A claude.ai connector tool that the organization sets to `ask` prompts even in `auto` and `bypassPermissions`.
- Before trust, `claude -p` still runs hooks, the `env` block, and helpers such as `apiKeyHelper`, and connects `.mcp.json` servers without asking.

## Practical takeaways

1. Deploy managed settings with `permissions.disableBypassPermissionsMode: "disable"`. Add `permissions.disableAutoMode: "disable"` if the company does not want auto mode.
2. Add `Read(./.env)`, `Read(./secrets/**)`, and similar deny rules. Do not use `.claudeignore`; it has no effect.
3. Do not treat `Bash(...)` deny rules as a control. Turn on the sandbox for filesystem and network limits, and add a PreToolUse hook for commands you must block.
4. Instead of `Bash(curl <url>*)` allow rules, deny `curl` and `wget`, allow `WebFetch(domain:<host>)`, and set the sandbox network allowlist.
5. Write specific rules for runners: `Bash(devbox run npm test)`, not `Bash(devbox run *)`.
6. Set `permissions.blockReadsOutsideWorkingDirectories` and `blockWritesOutsideWorkingDirectories` to `true` in managed settings.
7. For CI, use `claude -p --setting-sources user` in repositories you did not write. `--bare` alone still applies the project `env` block. `disabledMcpjsonServers` blocks only the server names that you list.
8. Set `allowManagedPermissionRulesOnly` when only the security team should define rules.
9. Review `.claude/settings.json` and `.mcp.json` changes in pull requests, because they carry hooks, `env`, and allow rules.

## Entities

[[claude-code]], [[anthropic]]

## Concepts

[[agent-permissions-and-approvals]], [[agent-sandboxing]], [[agent-configuration-attacks]], [[mcp-security]], [[coding-agent-security]], [[repository-access-control]]

## Notable claims & data

- Version gates named on the page: v2.1.172 (WebFetch wildcards), v2.1.228 (Write deny check), v2.1.257 (input redirect check), v2.1.269 (`tee` check), v2.1.290, v2.1.292, v2.1.314, v2.1.317, v2.1.325, v2.1.326, v2.1.345.
- The page says rules in `deny` or `ask` "aren't a security boundary" for Bash and PowerShell, and that the sandbox is not one either.
- Up to 5 rules save for one approved compound command.
- Commands longer than 10,000 characters always prompt.

## Connections

[[anthropic-contain-claude-across-products]] describes the same controls as part of Anthropic's wider containment design. [[openai-agent-approvals-security]] is the Codex counterpart. [[owasp-ai-agent-security-cheat-sheet]] gives vendor-neutral advice on the same topic.
