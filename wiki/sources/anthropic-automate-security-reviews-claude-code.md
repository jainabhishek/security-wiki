---
title: Automate security reviews with Claude Code
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2025-08-06
source_url: https://claude.com/resources/articles/automate-security-reviews-with-claude-code
source_path: raw/anthropic-automate-security-reviews-claude-code.md
source_id: S037
publisher: Anthropic (claude.com)
evidence: vendor-claim
tags: [claude-code, security-review, github-actions]
---

# Automate security reviews with Claude Code

> Anthropic's launch post (2025-08-06) for the `/security-review` command and the pull-request GitHub Action, with two internal examples.

## Summary

Anthropic announces two features. The command checks code from the terminal before a commit. The GitHub Action reviews each new pull request and comments inline. Anthropic reports it caught two real flaws in its own code with the action.

## Key points

- Issue classes: SQL injection, XSS, authentication and authorization flaws, insecure data handling, dependency vulnerabilities.
- Anthropic reports a remote code execution flaw (DNS rebinding against a local HTTP server) caught before merge.
- Anthropic reports an SSRF flaw in a credential-management proxy caught by the action.
- Both features are available to all Claude Code users.

## Practical takeaways

- Add the action to pull request CI and run the command locally before you commit.
- Check local-only HTTP servers for DNS rebinding, and internal proxies for SSRF, when you review AI-written code.
- The 2026 support article ([[anthropic-automated-security-reviews-claude-code]]) is the current reference. This post is the original announcement.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[secure-code-review]], [[ci-cd-security]], [[ai-vulnerability-discovery]]

## Notable claims & data

- Two caught flaws, no counts of findings or false positives. These are Anthropic claims.

## Connections

Updated by: [[anthropic-automated-security-reviews-claude-code]]. Repository: [[anthropic-claude-code-security-review]].
