---
title: Hooks reference (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-21
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/hooks
source_path: raw/anthropic-hooks-reference.md
source_id: S123
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16 (newest version named: v2.1.346)
tags: [claude-code, hooks, pretooluse, managed-settings, workspace-trust, exit-codes]
---

# Hooks reference (Claude Code docs)

> The Anthropic reference for Claude Code hooks: events, configuration, exit codes, JSON decisions, and the security rules that decide which hooks run.

## Summary

Hooks run user-defined commands, HTTP calls, MCP tools, prompts, or subagents at set points in a Claude Code session. A `PreToolUse` hook can allow, deny, ask, or defer a tool call. A `ConfigChange` hook can block a mid-session settings reload. This page is a long reference. The security-relevant parts are the hook locations, managed-policy controls, exit-code rules, the `if` filter limits, workspace trust, and the note that command hooks run with the user's full permissions. The wiki read the intro, configuration, input and output, `PreToolUse`, `ConfigChange`, `InstructionsLoaded`, async, and security sections in full, and skimmed the other event schemas.

## Key points

- Exit `2` blocks. Exit `1` and any other non-zero code do not block, unless the hook sets `onFailure: "block"` (v2.1.295 or later). The page says to use `exit 2` to enforce a policy.
- A hook that prints nothing and exits `0` makes no decision. It does not approve the call.
- `PreToolUse` returns `hookSpecificOutput.permissionDecision` of `allow`, `deny`, `ask`, or `defer`. Precedence across hooks: `deny` > `defer` > `ask` > `allow`. Deny and ask permission rules still apply whatever a hook returns.
- The `if` filter on a hook is "best-effort". When Claude Code cannot split a Bash command, it runs the hook without the pattern. The page says to use the permission system, not a hook, to enforce allow and deny.
- Managed settings: `allowManagedHooksOnly` blocks user, project, local, and plugin hooks. User, project, and local settings cannot remove managed hooks, and `disableAllHooks` cannot disable them from outside managed settings.
- `allowedHttpHookUrls` and `httpHookAllowedEnvVars` limit where HTTP hooks can send data and which env vars they can read into headers.
- Workspace trust: interactive sessions hold back all settings-file hooks until the user trusts the folder. `-p` and SDK sessions never show the dialog and treat the folder as trusted, so hooks committed in a repo's `.claude/settings.json` run in a folder never trusted. The page advises `--bare` or `--settings '{"disableAllHooks": true}'` for repos you did not write.
- `ConfigChange` hooks can block reloads of user, project, local, and skills changes. `policy_settings` changes cannot be blocked.
- `InstructionsLoaded` logs when `CLAUDE.md`, `.claude/rules/*.md`, and (from v2.1.346) `AGENTS.md` load. It cannot block.
- A hook rewriting input with `updatedInput` in auto mode can be denied because the server reviewed the original input.
- `PermissionDenied` fires when auto mode denies a call and can tell the model it may retry.
- MCP tool hooks can call a scanner (example: `security_scan` after each `Write` or `Edit`). A tool error is non-blocking unless `onFailure: "block"`.
- Async hooks (`async: true`) cannot block or control Claude.

## Practical takeaways

- Write policy hooks to fail closed: if the hook cannot parse its input, exit `2` (the page's example denies when `jq` cannot read the input).
- Set `onFailure: "block"` on any hook that enforces policy, so a crashed or missing script does not let the action through.
- Ship team-wide hooks through managed settings and set `allowManagedHooksOnly` so a cloned repo cannot add its own hooks.
- Before running `claude -p` or the Agent SDK over an untrusted repo, use `--bare` or `disableAllHooks` to stop its hooks. Neither one stops the project `env` block ([[anthropic-configure-permissions]] covers `--setting-sources user`).
- Use `ConfigChange` and `InstructionsLoaded` hooks to log changes to settings and instruction files. These are common injection points.
- Use `permissions.deny` for hard rules. Use hooks for extra checks, context, and logging.
- Set `allowedHttpHookUrls` so a hook cannot post to an unknown host. List only needed names in `httpHookAllowedEnvVars`.
- Keep hook scripts in the repo under review. Quote variables, use absolute paths with `${CLAUDE_PROJECT_DIR}`, and block `..` paths.
- Add a `PermissionDenied` hook to capture the exact input of auto mode denials.

## Entities

[[claude-code]], [[anthropic]].

## Concepts

[[agent-permissions-and-approvals]], [[agent-configuration-attacks]], [[coding-agent-security]], [[mcp-security]], [[secure-code-review]], [[repository-access-control]].

## Notable claims & data

- Hook default timeouts: 600 s (`command`, `http`, `mcp_tool`), 30 s (`prompt`), 60 s (`agent`).
- Up to 12 prompt or agent hooks run at once.
- No measurements. `docs` evidence.

## Connections

- Extends [[anthropic-choose-permission-mode]] and [[anthropic-configure-auto-mode]]: hooks cannot override critical-path removal checks, and `PreToolUse` `ask` is respected in auto mode.
- MCP tool hooks tie to [[anthropic-connect-claude-code-tools-mcp]].
