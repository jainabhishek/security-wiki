---
title: "Workflow execution protections in GitHub Actions generally available"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: 2026-09-17
source_url: https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/
source_path: raw/github-workflow-execution-protections-github-actions-generally-availab.md
source_id: S078
publisher: GitHub Changelog
evidence: docs
edition: General availability, 2026-09-17
tags: [ci-cd, github-actions, pull-request-target, policy]
---

# Workflow execution protections in GitHub Actions generally available

> GitHub lets owners restrict who and what can start Actions workflows, and blocks `pull_request_target` by default on public repositories.

## Summary

Workflow execution protections let an enterprise, organization, or repository define an allowlist. Actor rules say who can trigger a workflow. Event rules say which events can start it. At general availability GitHub added workflow file targeting, Insights, and a REST API. GitHub also added a default rule that disables `pull_request_target` for public repositories that have no applicable event policy. It first ran in evaluate mode. GitHub set enforcement for 2026-12-02, after an earlier date changed. On that date GitHub enforces the rule for affected repositories that used the default policy before general availability.

## Key points

- Rule types: actor rules (who) and event rules (what). Evaluate mode shows which runs a rule would block.
- Workflow file targeting: for example restrict `deploy.yml` to one team and leave CI open to all contributors.
- Insights: shows how rules apply across enterprise, organization, and repositories.
- REST API: create, read, update, and delete rules, including workflow path conditions, at all three levels.
- GitHub says `pull_request_target` runs with access to secrets in the base repository context. Untrusted fork code could poison the pipeline and exfiltrate secrets ("Pwn Requests").
- The default rule applies to public repositories only, not private or internal ones.
- An editor's note dated 2026-10-21 moved the enforcement date to 2026-12-02. A related changelog entry lists enforcement as starting that day.

## Practical takeaways

- Run the rule in evaluate mode, read Insights, and list workflows that use `pull_request_target`.
- For each one, either remove the trigger or allowlist that workflow by file path in an event policy.
- Restrict deploy workflows to a named team with an actor rule.
- Manage the rules through the REST API in code, so all repositories stay consistent.
- Do not allow `pull_request_target` to check out and run fork code.

## Entities

[[github]].

## Concepts

[[ci-cd-security]], [[repository-access-control]], [[secrets-management]], [[software-supply-chain-security]].

## Notable claims & data

- Time-scoped: enforcement of the default rule for affected repositories that used the default policy before general availability was set for 2026-12-02. The page was read on 2026-12-16, after that date, so check live settings.
- GitHub calls `pull_request_target` flaws one of the most commonly exploited Actions vulnerabilities (GitHub's statement, no count given).

## Connections

Complements [[github-push-protection-beyond-predefined-secret-patterns]] and the PyPI incident [[pypi-token-exfiltration-campaign-github-actions-workflows]], which describes token theft through Actions workflows.
