---
title: Configure auto mode (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/auto-mode-config
source_path: raw/anthropic-configure-auto-mode.md
source_id: S122
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16
tags: [claude-code, auto-mode, classifier, managed-settings, trusted-infrastructure, deny-rules]
---

# Configure auto mode (Claude Code docs)

> The reference for the `autoMode` settings block that tells the Claude Code auto mode classifier which repos, buckets, and domains an organization trusts, and how to add block and allow rules.

## Summary

Auto mode sends each tool call that no rule resolves to a classifier. The classifier trusts only the working directory and the current repo's remotes. This page explains how to widen that trust with `autoMode.environment`, and how to add `allow`, `soft_deny`, and `hard_deny` rules written in plain prose. It also covers where the classifier reads settings, how to add human checkpoints with `permissions.ask`, how to inspect rules with `claude auto-mode` subcommands, and how to handle denials.

## Key points

- The classifier does not read `autoMode` from `.claude/settings.json` or `.claude/settings.local.json`. Anthropic's stated reason: a checked-in repo or a build step could otherwise inject its own allow rules. It reads user settings, managed settings, and `--settings`.
- Scopes combine additively. A developer cannot remove managed entries, but a developer `allow` entry can override a managed `soft_deny` entry. The page calls this "not a hard policy boundary".
- Firmness ladder: `permissions.deny` (blocks before the classifier; nothing overrides it), `permissions.ask` (classifier cannot auto-approve a match), chat boundary (can be lost at compaction).
- `permissions.ask` rules `Bash(git push *)` and `Bash(gh pr create *)` miss pushes written as `git -C <dir> push`. A `PreToolUse` hook sees the full command.
- Classifier precedence: `hard_deny`, then `soft_deny`, then `allow`, then explicit user intent. "Force-push this branch" counts as explicit intent; "clean up the repo" does not.
- `autoMode.classifyAllShell: true` suspends Bash and PowerShell allow rules, so the classifier reviews every shell command. A narrow rule can otherwise pass a destructive argument unseen.
- Defaults: a repo is private unless shown public; paste and gist services are untrusted; hosts with `prod` or `production` as a whole word are sensitive remote targets.
- The classifier reads the project-root `CLAUDE.md` loaded at launch, not on-demand files.
- `/auto-mode-setup` drafts entries from project files and recent commands (not user messages). The user accepts or discards the whole draft.
- Policy denial categories: Destructive or Unwanted Actions, Sensitive Information Leakage, Unauthorized Access, Undermining Oversight, Unsanctioned Communication.
- Approving from the Recently blocked tab adds no rule; the retry can be blocked again.

## Practical takeaways

- Put `autoMode.environment` in managed settings with your GitHub or GitLab org, artifact registry, CI host, and internal package registry. Include `"$defaults"`.
- Name the internal package registry so the classifier blocks installs that route to a public registry.
- Put hard "never" rules in `permissions.deny` in managed settings, not in `autoMode` prose or in chat.
- Add `permissions.ask` for `git push` and `gh pr create` if you want a human checkpoint. Add a `PreToolUse` hook to cover other command shapes.
- Set `autoMode.classifyAllShell: true` for sensitive repositories.
- Run `claude auto-mode critique` after you write custom rules, and `claude auto-mode config` to confirm the effective result.
- Name production hosts and IaC paths in `Sensitive remote targets` and `Protected IaC scopes` instead of relying on the `prod` word match.
- Review every `autoMode.allow` entry developers add in `~/.claude/settings.json`, because it can override organization `soft_deny` rules.

## Entities

[[claude-code]], [[anthropic]].

## Concepts

[[agent-permissions-and-approvals]], [[agent-configuration-attacks]], [[coding-agent-security]], [[agent-identity-and-credentials]], [[secrets-management]].

## Notable claims & data

- The page gives no accuracy data for the classifier.
- Note a tension to track: the page says classifier rules are additive and not a hard boundary, while `permissions.deny` is the hard boundary. Wiki concept pages should send firm rules to `permissions.deny`.

## Connections

- Extends [[anthropic-choose-permission-mode]], which defines auto mode and lists its default blocks.
- The `PreToolUse` and `PermissionDenied` hooks are in [[anthropic-hooks-reference]].
