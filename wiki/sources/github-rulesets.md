---
title: About rulesets (GitHub Docs)
type: source
created: 2026-12-16
updated: 2026-12-21
author: GitHub
date: living docs (read 2026-12-16)
source_url: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
source_path: raw/github-rulesets.md
source_id: S028
publisher: GitHub Docs
evidence: docs
edition: GitHub Docs as read on 2026-12-16 (some rules in public preview)
tags: [github, rulesets, branch-protection, push-rules, required-reviews, secret-scanning]
---

# About rulesets (GitHub Docs)

> GitHub's documentation for rulesets: named rule lists that control pushes, merges, and file changes on branches and tags, and that layer with branch protection.

## Summary

A ruleset is a named list of rules for a repository or for many repositories in an organization. Rulesets stack. All matching rulesets and branch protection rules apply, and the most restrictive version of each rule wins. Anyone with read access can see the active rulesets.

The rules cover who can push, create, or delete refs; signed commits; required pull requests and approvals; status checks; blocking force pushes; secret scanning; code scanning; license compliance; and push rules by file path, extension, and size. Some rules are in public preview.

## Key points

- Limits: 75 rulesets per repository and 75 organization-wide rulesets. Required reviewers: up to 15 teams with 0 to 10 approvals each. File path and extension lists: 200 entries.
- "Restrict deletions" and "Block force pushes" are on by default.
- Pull request rule options: approvals count, dismiss stale approvals, require approval of the most recent reviewable push, code owner review, conversation resolution, allowed merge types.
- GitHub notes that dismissing stale reviews is safer than the rule that requires approval from someone other than the last pusher, if you worry about pull request hijacking.
- Unattributed Copilot pull requests need one extra approval by default (public preview). It has no effect when the ruleset requires zero approvals.
- "Require secret scanning alerts are resolved" blocks merge for provider, custom, and generic patterns. It does not support AI-detected secrets. Public preview.
- Required status checks can accept a status only from a named GitHub App.
- Push rulesets apply to the whole fork network and block files by path, length, extension, and size.

## Practical takeaways

- Put your default branch and release branches under one organization-wide ruleset. Require a pull request, at least one approval, and a dismiss on new pushes.
- Turn on "Dismiss stale pull request approvals" so a change cannot gain extra commits after approval. GitHub calls this the safer option against hijacked pull requests. "Require approval of the most recent reviewable push" adds that a person other than the last pusher must approve.
- Require code owner review for sensitive paths such as `.github/workflows/`, auth code, and infrastructure files. Use "Required reviewers" for security-team review on those paths.
- Require status checks for tests, static analysis, and dependency review. Pin each check to the GitHub App that posts it.
- Block force pushes and deletions on protected refs. Keep the restriction on deletions on.
- Require signed commits on release branches, and tell developers how to rewrite unsigned commits.
- Add a push ruleset that blocks files that should never be committed (for example `**/*.pem`, `**/*.key`, large binaries). Use allowed exceptions for known files.
- Turn on "Require secret scanning alerts are resolved" and "Require code scanning results" for high severity.
- Keep the bypass list short. List roles and apps by name, and review it each quarter.
- Keep the Copilot extra-approval setting on, and check how any other agent opens pull requests (under a person's name or its own identity).

## Entities

[[github]], [[codeql]]

## Concepts

[[repository-access-control]], [[ci-cd-security]], [[secrets-management]], [[secure-code-review]], [[signing-and-provenance]], [[coding-agent-security]]

## Notable claims & data

- Rule layering: no priority. Most restrictive wins.
- Public preview items: secret scanning alert rule, code coverage rule, extra approval for unattributed Copilot pull requests.
- Plan limits: push rulesets need GitHub Team or above.

## Connections

- [[anthropic-code-review]] relies on a protected branch (a ruleset or a classic rule) before it honors `REVIEW.md` includes and exclusions.
- [[openssf-secure-oss-project-guide-openssf-baseline-badge]] lists MFA and access controls on the authoritative repository.
