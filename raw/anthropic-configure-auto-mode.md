# Configure auto mode — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/auto-mode-config
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read; condensed paraphrase).

## Overview

- Auto mode routes tool calls through a classifier that blocks what it judges irreversible, destructive, or aimed outside the environment. The `autoMode` settings block tells the classifier which repos, buckets, and domains the organization trusts.
- Auto mode is available on every provider (Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud's Agent Platform, Foundry, Claude apps gateway).
- By default the classifier trusts only the working directory and the current repo's configured remotes. Pushing to the company's source-control org or writing to a team bucket is blocked until added to `autoMode.environment`.

## Common boundaries

- By default, auto mode lets Claude push to the current repo (including the default branch) and open PRs when the task asks. Some pushes and PRs stay blocked (a push with a secret, a PR to another repository).
- Human checkpoint: add `permissions.ask` rules `"Bash(git push *)"` and `"Bash(gh pr create *)"`. Ask rules run before the classifier. A push written as `git -C <dir> push` or `git -c <key>=<value> push` does not match the rule. For full command-text checks, use a `PreToolUse` hook.
- Mechanisms by firmness: `permissions.ask` prompts and the classifier cannot auto-approve a match; `permissions.deny` blocks before the classifier and nothing overrides it; a chat instruction ("don't push until I review") is blocked by the classifier but can be lost at context compaction.

## Where the classifier reads configuration

- It reads the `CLAUDE.md` content loaded at launch (project root). On-demand files (subdirectory `CLAUDE.md`, path-scoped rules) are not added. Put "never force push" in the root `CLAUDE.md`.
- `autoMode` is read from: `~/.claude/settings.json` (one developer), managed settings (organization), and `--settings` or Agent SDK inline JSON.
- The classifier does not read `autoMode` from `.claude/settings.json` or `.claude/settings.local.json`. Reason given: a checked-in repo or a build step could inject its own allow rules.
- Entries from scopes combine. Developers can extend `environment`, `allow`, `soft_deny`, `hard_deny`, but cannot remove managed entries. A developer `allow` entry can override an organization `soft_deny` entry, so the combination is additive, not a hard policy boundary.
- The classifier is a second gate after the permission system. To block calls before it runs, use `permissions.deny` in managed settings.

## Define trusted infrastructure (`autoMode.environment`)

- Entries are prose, read as natural-language rules, not regex or tool patterns.
- `claude auto-mode defaults` prints three kinds of entry: context slots (Organization, Primary use, Cloud provider(s), Repository visibility, Internal sharing / snippet hosting, Org-specific CLIs, Secrets management, CI/CD deploy targets, Network posture, Host containment, Protected deployment namespaces, Data retention); trust slots (Trusted repo, Source control, Trusted internal domains, Trusted cloud buckets, Key internal services, Internal package registry); sensitivity slots (Sensitive data locations & audiences, Sensitive remote targets, Protected IaC scopes).
- Defaults: a repo is assumed private unless evidence says public. Public paste and gist services count as outside the trust boundary until named. A host or namespace is a sensitive remote target when `prod` or `production` is a whole word in its name (`prod-db` counts; `webprod01` does not). Host containment defaults to an ordinary developer machine with open internet. Until it names the identity, the classifier blocks requests for the host's own credentials (v2.1.257 or later).
- Include the literal `"$defaults"` in an array to keep the built-in entries. Example keeps defaults and adds `Source control: github.example.com/acme-corp`, `Trusted cloud buckets: s3://acme-build-artifacts, gs://acme-ml-datasets`, `Trusted internal domains: *.corp.example.com`, `Key internal services: Jenkins at ci.example.com, Artifactory at artifacts.example.com`.
- Advice: start with source control and key internal services, then domains and buckets. Add the Internal package registry so installs that bypass it for a public registry get blocked.
- Verify with `claude auto-mode config`.

## `/auto-mode-setup`

- Drafts `autoMode.environment` entries from `CLAUDE.md`, `README.md`, config files, git remotes, `autoMode` and `permissions.allow` settings, and hosts, buckets, and command names from recent sessions (never the user's messages). Two optional scans add shell history first words and remote hosts of repos under the home directory. The user accepts or discards the draft as a whole. It writes to `~/.claude/settings.json`, and offers to remove `permissions.allow` rules that auto mode ignores (such as `Bash(*)`).
- Needs v2.1.228 or later (v2.1.233 on native Windows) on Pro, Max, Ultra, Team; v2.1.283 or later on Enterprise or Console API key. Turn off with `"skillOverrides": {"auto-mode-setup": "off"}`.

## Override block and allow rules

- Fields: `autoMode.hard_deny` (block even when the user asks), `autoMode.soft_deny` (destructive actions user intent can clear), `autoMode.allow` (exceptions to soft blocks). Each is an array of prose rules. For pattern-based hard blocks use `permissions.deny`.
- Precedence in four tiers: `hard_deny` first (user intent and allow do not apply); `soft_deny` next; `allow` overrides matching `soft_deny`; explicit user intent overrides remaining soft blocks only if the message describes the exact action ("force-push this branch" yes; "clean up the repo" no).
- Example custom rules: allow deploying to a staging namespace; soft_deny `terraform apply` in `infra/terraform/prod/` without explicit request; hard_deny "Never send repository contents to third-party code-review APIs".
- Include `"$defaults"` in every list you set. Each section is evaluated independently.

## Edit rules from `/permissions`

- Auto mode tab (v2.1.246 or later) edits classifier rules. Entries from managed settings or `--settings` are read-only. Changes save to `~/.claude/settings.json`.

## Suspend shell allow rules

- In auto mode, broad `Bash(*)` allow rules drop but narrow ones like `Bash(npm test)` stay and resolve before the classifier. A narrow rule can let a destructive argument through unseen. Set `autoMode.classifyAllShell` to `true` to suspend Bash and PowerShell allow rules while auto mode is active, at the cost of slower approvals.

## Inspect

- `claude auto-mode defaults` (add `--label 'Git Destructive'` for one rule), `claude auto-mode config` (effective lists), `claude auto-mode critique` (AI feedback on custom rules: ambiguous, redundant, false-positive-prone), `claude auto-mode reset` (removes the `autoMode` section from user settings; `--yes` skips confirmation; managed rules still apply).
- With server-side review enabled (`/status` shows `Auto mode server` as `Enabled`), the server's built-in rules can differ from this output.

## Review denials

- A `Blocked by auto mode` prompt lets the user allow the action. `/permissions` has a Recently blocked tab: read the command, not the row description (Claude or the tool wrote it), press `r` to approve. Approval adds no rule, so a retried action can be blocked again. To allow a command permanently, add an `allow` rule.
- A `PermissionDenied` hook receives the exact input as `tool_input`.
- Server-side policy denials name broad categories: `[Destructive or Unwanted Actions]`, `[Sensitive Information Leakage]`, `[Unauthorized Access]`, `[Undermining Oversight]`, `[Unsanctioned Communication]`. Fix by naming the action and target in chat, adding the destination to `autoMode.environment`, or adding an `autoMode.allow` entry.
- Repeated denials for one destination usually mean missing context: add the destination or run `/auto-mode-setup`.
