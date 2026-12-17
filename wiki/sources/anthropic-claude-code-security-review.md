---
title: claude-code-security-review (GitHub Action)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-02-11 (last push)
source_url: https://github.com/anthropics/claude-code-security-review
source_path: raw/anthropic-claude-code-security-review.md
source_id: S022
publisher: Anthropic (github.com/anthropics)
evidence: docs
edition: main branch README, read 2026-12-16
models: [claude-opus-4-1-20250805]
as_of: 2026-12-16
tags: [github-action, security-review, claude-code, pull-request, prompt-injection]
---

# claude-code-security-review (GitHub Action)

> Anthropic's open source GitHub Action that runs Claude over pull request diffs to find security flaws, with a stated warning that it is not hardened against prompt injection.

## Summary

The action runs in your own CI. It checks out the pull request, sends the diff and context to Claude through Claude Code, filters likely false positives, and comments on the pull request. The README lists the vulnerability classes it targets and the classes it ignores by default (denial of service, rate limiting, open redirects, and similar).

The README says the action is "not hardened against prompt injection", so it should review only trusted pull requests. It advises the GitHub setting "Require approval for all external contributors". The README claims advantages over traditional SAST but gives no measurements.

The default value of `claude-model` is `claude-opus-4-1-20250805`. This default is specific to that model name. The page does not say whether the model is on Anthropic's current list as of 2026-12-16, so check before you rely on it.

## Key points

- Workflow permissions: `pull-requests: write`, `contents: read`. Trigger: `pull_request`. Checkout uses `fetch-depth: 2`.
- Secret: `claude-api-key`, which needs both Claude API and Claude Code access.
- Defaults: `comment-pr: true`, `upload-results: true`, `claudecode-timeout: 20`, `run-every-commit: false`.
- Outputs: `findings-count`, `results-file`.
- Custom text files tune the scan prompt and the false-positive filter.
- Claude Code has a built-in `/security-review` command. Copy `security-review.md` to `.claude/commands/` to customize it.
- The reference workflow pins the action to `@main`, not to a commit SHA.

## Practical takeaways

- Run this action only on trusted pull requests. For public repositories, turn on "Require approval for all external contributors".
- Pin the action to a full commit SHA instead of `@main`, as CI hardening guidance advises.
- Give the workflow the least permissions: `contents: read` and `pull-requests: write`, nothing more.
- Store the API key as a repository or environment secret. Do not expose it to workflows that run untrusted fork code.
- Do not use a `pull_request_target` trigger with this action on fork code. The README's quick start uses `pull_request`.
- Add your own rules in the custom scan instructions file, such as your auth library and data-handling rules.
- Treat findings as a review aid. Keep SAST and human review in place.
- Set `exclude-directories` for generated and vendored code.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[secure-code-review]], [[static-analysis]], [[prompt-injection]], [[ci-cd-security]], [[secrets-management]]

## Notable claims & data

- Anthropic states the action is not hardened against prompt injection.
- The README's SAST comparison ("lower false positives") has no figures.
- Repository stats at read time: 7.4k stars, 848 forks, 30 commits, MIT license.

## Connections

- [[anthropic-code-review]] is the hosted service that has replaced the need for workflow files, with a verification step and `REVIEW.md`.
- [[owasp-secure-code-review-cheat-sheet]] lists the human review checks that match this action's vulnerability classes.
