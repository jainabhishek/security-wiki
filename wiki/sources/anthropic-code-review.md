---
title: Code Review (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: living docs (read 2026-12-16)
source_url: https://code.claude.com/docs/en/code-review
source_path: raw/anthropic-code-review.md
source_id: S013
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read on 2026-12-16; local `/code-review` follows root `REVIEW.md` from Claude Code v2.1.333
tags: [code-review, github, claude-code, ai-review, branch-protection]
---

# Code Review (Claude Code docs)

> Anthropic's product documentation for Claude Code Review, a service that reviews GitHub pull requests with several agents and a verification step.

## Summary

Code Review runs on Anthropic infrastructure for Team and Enterprise plans. An Owner of the Claude organization turns it on and installs the Claude GitHub App. A review has four stages: find, verify, rank, post. It posts inline comments, a summary, and a check run named `Claude Code Review`. By default it does not approve or block a pull request.

The docs say a review has read-only access to the repository, does not push commits, and does not build or run the code. The docs also warn that a review with no findings does not prove the code is secure.

Teams tune a review with `CLAUDE.md` (project context) and `REVIEW.md` (review-only rules). The review reads `REVIEW.md` from the base or default branch, never from the pull request itself. Some `REVIEW.md` features work only when that branch is protected.

## Key points

- Four stages: Find (several agents in parallel), Verify (checks candidates against the code), Rank (dedupe and severity), Post.
- Three review levels: Quick, Standard (default), Deep. Anthropic picks the model. The admin page has no model setting.
- Repositories added from the admin page start at "After every push", which runs the most reviews. The other settings are "Once after PR creation" and "Manual (`@claude review`)".
- Automatic reviews skip drafts and pull requests from forks. Anyone with write access can still comment `@claude review`.
- `REVIEW.md` includes: at most 8 included files, 150,000 bytes combined, 64 Markdown links. A skill file (`@.claude/skills/<folder>/SKILL.md`) is capped at 30,000 bytes.
- Branch protection for `REVIEW.md` means a classic rule or ruleset on the default branch, or a ruleset on any other branch. The ruleset must restrict updates, or require a pull request with a re-requested approval.
- Not available with Zero Data Retention, the HIPAA configuration, or customer-managed encryption keys.
- No monthly spend limit exists until an Owner sets one. Whole-organization coverage needs a limit.

## Practical takeaways

- Protect the default branch before you rely on `REVIEW.md`. Without protection, a review ignores includes, severity changes, path exclusions, and Nit caps.
- Keep `REVIEW.md` rules that matter for security in the root file. Examples from the docs: "database queries are scoped to the caller's tenant", "log lines do not include email addresses, user IDs, or request bodies", "new API routes have an integration test".
- Set a monthly spend limit at `claude.ai/admin-settings/usage` for the Claude Code Review service before you enable many repositories.
- Run a pilot first. Enable two or three repositories at "Once after PR creation", then read "Avg $/run" at `claude.ai/analytics/code-review`.
- Treat the review as one layer. Keep human review and required checks in branch rules. A review does not approve or block a merge unless a Claude Approvals policy file uses it.
- If you use auto-merge or a merge queue with Claude Approvals, require at least one human approval in the policy, or a change can merge with no person acting.
- Developers without the Owner role cannot change review level or repository list. Decide who owns those settings.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[secure-code-review]], [[repository-access-control]], [[ai-vulnerability-discovery]], [[coding-agent-security]]

## Notable claims & data

- Anthropic documents (docs label) that the review verifies findings "against the code" to filter false positives. The docs give no false-positive rate.
- The docs state a review reads the diff and surrounding code and does not run the code. So it cannot confirm exploitability by execution.
- `REVIEW.md` is read from the base or default branch, never the pull request. This blocks a pull request author from changing the rules that review the pull request.

## Connections

- [[anthropic-claude-code-security-review]] is the older GitHub Action route to a similar review that runs in your own CI.
- [[engineering-catching-bugs-before-they-land-jittesting-s]] takes a different approach: tests that run, not a review that reads.
- [[owasp-secure-code-review-cheat-sheet]] gives the human review checklist that a `REVIEW.md` can encode.
