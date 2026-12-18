---
title: Automated security reviews in Claude Code (support article)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-10-30
source_url: https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code
source_path: raw/anthropic-automated-security-reviews-claude-code.md
source_id: S033
publisher: Anthropic (support.claude.com)
evidence: docs
tags: [claude-code, security-review, github-actions, secure-code-review]
---

# Automated security reviews in Claude Code (support article)

> Anthropic's help article for the `/security-review` command and the GitHub Actions pull-request reviewer.

## Summary

Claude Code offers two security review paths. The `/security-review` command runs on demand in a session. A GitHub Action reviews each new pull request and posts inline comments. Anthropic states that both complement, and do not replace, normal security practice and manual review.

## Key points

- Command: run `/security-review` in a project session; then ask Claude to fix the issues it finds.
- Action: runs when a pull request opens, filters false positives with customizable rules, and comments inline.
- Issue classes named: SQL injection, XSS, authentication and authorization flaws, insecure data handling, dependency vulnerabilities.
- Available on Pro, Max, Ultra, and pay-as-you-go Console accounts.

## Practical takeaways

- Run `/security-review` before committing a large change.
- Install the action from `anthropics/claude-code-security-review` on every repository with production code.
- Tune the filtering rules after you see false positives. Keep human review as a required step.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[secure-code-review]], [[ai-vulnerability-discovery]], [[ci-cd-security]]

## Notable claims & data

None. The article gives no detection rates.

## Connections

Same feature, guide form: [[anthropic-automate-security-reviews-claude-code]]. Related: [[anthropic-claude-code-security-review]], [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]].
