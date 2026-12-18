---
title: Catch security issues as Claude writes code (security-guidance plugin)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: living (read 2026-12-16)
source_url: https://code.claude.com/docs/en/security-guidance
source_path: raw/anthropic-catch-security-issues-as-claude-writes-code.md
source_id: S203
publisher: Anthropic (Claude Code docs)
evidence: docs
edition: Claude Code docs, read 2026-12-16
tags: [claude-code, security-guidance, hooks, code-review, plugins]
---

# Catch security issues as Claude writes code (security-guidance plugin)

> Anthropic's docs for a Claude Code plugin that checks each code change for vulnerabilities at three points: file edit, end of turn, and commit.

## Summary

The `security-guidance` plugin adds three review layers to a Claude Code session. A pattern match runs on each file edit and costs nothing. A background model review runs at the end of each turn on the git diff. A deeper agentic review runs when Claude runs `git commit` or `git push`. The plugin never blocks a write or a commit. It sends findings to Claude as instructions. The docs say plainly that the review model can miss issues and that the plugin is one layer of defense in depth. Teams can add rules in `.claude/claude-security-guidance.md` and `.claude/security-patterns.yaml`.

## Key points

- Install: `/plugin install security-guidance@claude-plugins-official`. Team enablement: `enabledPlugins` in `.claude/settings.json`, or in managed settings for the whole organization.
- Per-edit layer: pattern match, no model call. Patterns include `eval(`, `os.system`, `pickle`, `dangerouslySetInnerHTML`, and edits under `.github/workflows/`.
- End-of-turn layer: reviews the diff for up to 30 changed files per turn. It fires at most three times in a row.
- Commit layer: agentic review that reads callers and sanitizers. Capped at 20 per rolling hour. It does not see commits that you run in your own shell.
- Reviews run in a separate Claude call with fresh context. Anthropic says this keeps the writer from grading itself.
- None of the layers block. For hard enforcement, add a hook that blocks the edit or a CI check.
- Custom rules are additive. Guidance cannot suppress a built-in finding. Pattern files allow up to 50 rules; the guidance file has an 8 KB combined cap.
- Default review model is a Claude Opus model. Env vars `SECURITY_REVIEW_MODEL` and `SG_AGENTIC_MODEL` change it.
- Env switches: `ENABLE_PATTERN_RULES`, `ENABLE_STOP_REVIEW`, `ENABLE_COMMIT_REVIEW`, `ENABLE_CODE_SECURITY_REVIEW`, `SECURITY_GUIDANCE_DISABLE`.
- Needs Python 3.7 or later; the model-backed reviews on a third-party provider and the agentic commit review need 3.10 or later. It needs a git repository for the diff reviews.

## Practical takeaways

- Enable the plugin for the whole team: commit `enabledPlugins` for `security-guidance@claude-plugins-official` to `.claude/settings.json`, and use managed settings to enforce it.
- Add `.claude/claude-security-guidance.md` with your own rules: logging bans on customer identifiers, auth checks on admin routes, constant-time token compare.
- Add `.claude/security-patterns.yaml` (or `.json`) for fast rules, for example key prefixes such as `sk_live_` and `AKIA`, and multi-tenant queries without an `org_id` filter. Prefer JSON if PyYAML is not installed.
- Do not count on it to block anything. Add a pre-commit hook or a required CI check for rules that must never fail.
- Keep your normal static analysis and dependency scans in CI. The plugin does not replace them.
- Plan for model cost: roughly one review per turn that changes files and one deeper review per commit.
- Know the gap: commits that a developer runs in their own shell, including the `!` escape, are not reviewed.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[secure-code-review]], [[ai-generated-code-risks]], [[coding-agent-security]], [[ci-cd-security]], [[static-analysis]], [[agent-permissions-and-approvals]]

## Notable claims & data

- Anthropic gives limits as numbers: 30 files per turn, 3 consecutive end-of-turn reviews, 20 commit reviews per rolling hour, 50 custom rules, 8 KB guidance, 1 KB per reminder.
- Anthropic gives no detection rates for the plugin. All effectiveness claims are qualitative.
- The docs name workflow-file edits under `.github/workflows/` as a risk class, because they can grant repository-level permissions.

## Connections

- Companion to [[anthropic-scan-codebase-vulnerabilities]] (deep scan) and [[anthropic-code-review]] (pull request review).
- Related to [[anthropic-claude-code-security-review]], [[anthropic-automated-security-reviews-claude-code]], and [[anthropic-automate-security-reviews-claude-code]].
- Compare with the pre-execution hook advice in [[owasp-llm-prompt-injection-prevention-cheat-sheet]].
