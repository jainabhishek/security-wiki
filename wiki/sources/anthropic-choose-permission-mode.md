---
title: Choose a permission mode (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/permission-modes
source_path: raw/anthropic-choose-permission-mode.md
source_id: S121
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16 (newest version named: v2.1.346)
models: ["Claude Sonnet 5", "claude-sonnet-4-6", "Claude Opus 4.6", "Claude Sonnet 4.6", "Haiku 5.5"]
as_of: 2026-12-16
tags: [claude-code, permission-modes, auto-mode, classifier, bypass-permissions, protected-paths]
---

# Choose a permission mode (Claude Code docs)

> The Anthropic reference for the six Claude Code permission modes, how the auto mode classifier decides, and which actions and paths stay protected in every mode.

## Summary

The page defines six modes: `default` (Manual), `acceptEdits`, `plan`, `auto`, `dontAsk`, and `bypassPermissions`. It explains how a session picks its starting mode, how to switch, and how organizations remove modes with managed settings. Most of the page covers auto mode. A classifier model reviews each action that no rule resolves. It lists what the classifier blocks and allows by default. It also covers protected paths, critical-path `rm` checks, and the environment variables that change them. The page says auto mode "reduces permission prompts but does not guarantee safety".

## Key points

- From v2.1.283, auto mode is the built-in starting mode for interactive terminal and VS Code sessions. With the HIPAA configuration, sessions start in auto mode from v2.1.326, and in Manual for v2.1.285 to v2.1.325.
- Deny rules block in every mode. Allow rules do nothing in `bypassPermissions`.
- Some actions are never auto-approved in any mode: `ask` rules, tools needing user interaction, first file transfer to most connectors, and recognized critical-path `rm` and `rmdir`.
- A checked-in `.claude/settings.json` cannot start a session in `auto` or `bypassPermissions`. Cloud sessions also ignore `bypassPermissions` and `dontAsk` from settings files.
- Auto mode needs Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model. The default classifier model is Claude Sonnet 5. `CLAUDE_CODE_AUTO_MODE_MODEL` (v2.1.302 or later) changes it.
- With server-side review, a missing verdict means the action is denied. LLM gateways that drop review results can cause repeated denials.
- On entering auto mode, broad allow rules that grant code execution are dropped (`Bash(*)`, `Bash(python*)`, `Bash(timeout *)`, `Agent`, `Monitor`, package-manager run commands). Narrow rules like `Bash(npm test)` stay.
- Default blocks include `curl | bash`, force push, production deploys, merging an unapproved PR, disabling CI checks, writing to a secret manager, cloud metadata credential requests (`169.254.169.254`), and deleting or force-passing a security test.
- Default allows include local edits, installing dependencies declared in lock files, reading `.env` and sending credentials to the matching API, and pushing to any branch of the current repo.
- Boundaries stated in chat ("don't push") are re-read from the transcript, so context compaction can drop them. A deny rule is durable.
- Fallback: 3 blocks in a row or 20 in total pauses auto mode. These thresholds are not configurable.
- Protected paths (`.git`, `.claude`, `.vscode`, `.idea`, `.husky`, `.devcontainer`, `.mcp.json`, `.npmrc`, shell startup files, and more) get per-mode handling. `permissions.allow` rules do not pre-approve them.
- `permissions.blockWritesOutsideWorkingDirectories` limits `Write`, `Edit`, and `NotebookEdit` only. Shell commands, MCP tools, and hooks need the sandbox.
- `bypassPermissions` is for isolated containers or VMs, refuses root, and can be blocked with `permissions.disableBypassPermissionsMode: "disable"`.

## Practical takeaways

- Set `permissions.disableBypassPermissionsMode: "disable"` in managed settings for developer machines. Allow bypass only inside dev containers or CI VMs.
- Decide on auto mode centrally. Either leave it on and tune `autoMode.environment` with trusted repos and registries, or set `permissions.disableAutoMode: "disable"`.
- For CI, use `claude -p ... --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"` so anything unlisted is denied.
- Make firm rules deny rules, not chat instructions. Chat boundaries can vanish at compaction.
- Add a deny rule for any action that must never run (for example `git push` to protected targets). Add `ask` rules for pushes that need a human checkpoint.
- Pair modes with the Bash sandbox. The page states that modes decide whether Claude asks, and the sandbox decides what a running command can reach.
- Do not put `Bash(*)` or interpreter wildcards in allow rules and expect auto mode to keep them.
- Review changes to protected files (`.mcp.json`, `.npmrc`, `.husky`, `.devcontainer`) in code review. Agents are prompted for them, and they are common attack paths.
- Use `claude auto-mode defaults` to print the built-in classifier rules for your threat-model review.

## Entities

[[claude-code]], [[anthropic]].

## Concepts

[[agent-permissions-and-approvals]], [[agent-sandboxing]], [[coding-agent-security]], [[agent-configuration-attacks]], [[prompt-injection]], [[mcp-security]].

## Notable claims & data

- Repeated-block thresholds: 3 in a row, 20 total, not configurable.
- Countdown: two minutes on a critical-path removal prompt in `auto` and `bypassPermissions`; three unanswered prompts lead to automatic denial.
- The classifier model and the supported-model list are model-scoped. They hold as of 2026-12-16 and change with Claude Code releases.
- This is `docs`. Anthropic gives no false-positive or false-negative rate for the classifier on this page.

## Connections

- Extends [[anthropic-configure-auto-mode]] (how to tune the classifier).
- Related to [[anthropic-hooks-reference]] (hooks can approve or deny calls) and [[anthropic-sandbox-runtime]] (the OS-level boundary).
- The classifier design is described at research level in the Anthropic auto mode material in `sources.md`.
