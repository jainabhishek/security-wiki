---
title: "Keeping your GitHub Actions and workflows secure Part 2: Untrusted input"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jaroslav Lobacevski
date: 2021-08-04
source_url: https://securitylab.github.com/resources/github-actions-untrusted-input/
source_path: raw/github-keeping-github-actions-workflows-secure-part-2.md
source_id: S066
publisher: GitHub Security Lab
evidence: vendor-measured
edition: GitHub Actions behavior as of the 2021 post; page notes CodeQL for Actions (2024-12-17)
models: []
as_of:
status:
superseded_by: []
tags: [github-actions, script-injection, untrusted-input, codeql, ci-cd]
---

# Keeping your GitHub Actions and workflows secure Part 2: Untrusted input

> GitHub Security Lab explains how attacker-controlled event fields turn into command injection in GitHub Actions workflows, and how to prevent it.

## Summary

The post lists the GitHub event fields an attacker can control (issue titles, PR bodies, branch names, commit author names and emails). It shows two injection types: double expression evaluation in an action (`atlassian/gajira-comment`) and script injection when `${{ }}` expands inside a `run:` step. It shows what an attacker can steal (environment secrets, the repository token on disk and in memory) and gives a proof of concept that uses a stolen token to change repository files. The fix is to pass untrusted values through an intermediate environment variable. The post is a vendor research post with working examples, so the label is `vendor-measured`. It is from 2021, so check current GitHub behavior before you rely on a detail.

## Key points

- `${{ }}` expressions in `run:` are expanded into the shell script before it runs. That is the injection point.
- Branch names and email addresses are valid vectors even with their format limits.
- Log redaction does not protect secrets. A secret can be printed in slices.
- `actions/checkout` stores the token in `.git/config` unless `persist-credentials: false`.
- The job token expires at the end of the run, but an automated attack uses it in under a second.
- Fix: `env: TITLE: ${{ github.event.issue.title }}` and `run: echo "$TITLE"`.
- CodeQL queries `script_injections.ql` and `pull_request_target.ql` find the patterns.

## Practical takeaways

1. Search workflows for `${{ github.event.` inside `run:` and `script:` blocks. Move each value into `env:` first.
2. Set `persist-credentials: false` on `actions/checkout` unless a later step must push.
3. Turn on CodeQL for GitHub Actions in default setup, so these patterns are flagged in pull requests.
4. Treat PR titles, branch names, commit messages, and author fields as untrusted in every workflow, including release workflows.
5. Use `permissions:` to give each workflow the least token rights. A smaller token limits the damage of an injection.
6. Do not count on log masking to protect secrets.

## Entities

[[github]] · [[codeql]]

## Concepts

[[ci-cd-security]] · [[secrets-management]] · [[static-analysis]] · [[secure-coding]] · [[software-supply-chain-security]]

## Notable claims & data

- The post lists 17 attacker-controlled context fields; see the raw capture.
- Real-world example: `atlassian/gajira-comment` v2.0.1.
- The post was published 2021-08-04, before GitHub's current Actions features. Its `pull_request` rule (read-only, no secrets) holds for external forks.

## Connections

- Part 1 of the series: [[github-keeping-github-actions-workflows-secure-part-1]].
- Current checklist: [[github-secure-use-reference]] and [[owasp-ci-cd-security-cheat-sheet]].
- The PyPI post repeats the "pass inputs as environment variables" rule: [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
