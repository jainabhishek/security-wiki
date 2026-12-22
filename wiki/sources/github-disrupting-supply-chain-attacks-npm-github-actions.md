---
title: Disrupting supply chain attacks on npm and GitHub Actions
type: source
created: 2026-12-16
updated: 2026-12-21
author: Greg Ose, Zachary Steindler
date: 2026-07-28
source_url: https://github.blog/security/supply-chain-security/disrupting-supply-chain-attacks-on-npm-and-github-actions/
source_path: raw/github-disrupting-supply-chain-attacks-npm-github-actions.md
source_id: S053
publisher: GitHub Blog
evidence: docs
edition: Features shipped February to July 2026; npm v12 changes announced June 2026
status:
tags: [github, npm, github-actions, trusted-publishing, staged-publishing, dependabot, cooldown]
---

# Disrupting supply chain attacks on npm and GitHub Actions

> GitHub lists the npm and GitHub Actions changes it shipped in 2026 to cut common supply chain attack steps: account takeover, pwn requests, cache poisoning, install scripts, and fast-spreading releases.

## Summary

GitHub describes attacks that start with a compromised maintainer account or a vulnerable Actions workflow, steal credentials, and then spread malware through more packages. It lists features by attack stage with dates (February to July 2026). The post is a product announcement, so each feature description is GitHub's own. It describes what the features do, not how well they worked. GitHub states that no single capability stops these attacks.

## Key points

- npm high-impact accounts are read-only for 72 hours after an email change or a 2FA recovery code use (June 2026).
- `actions/checkout` no longer checks out untrusted fork code in commonly exploited triggers (such as `pull_request_target`) unless you opt out (June 2026). The change was backported to older versions.
- Workflow execution policies set who may trigger workflows and which trigger types are allowed, at enterprise, organization, or repository level (June 2026).
- Untrusted triggers get a read-only Actions cache, to stop cache poisoning (June 2026).
- npm trusted publishing supports CircleCI (April 2026). GitHub says removing long-lived credentials from CI/CD is the top step.
- Staged publishing for npm is opt-in: a publish needs extra approval and 2FA before release (May 2026).
- npm v12 will disable install scripts by default and disable git and remote URL dependencies by default (announced June 2026).
- Dependabot version updates wait three days before opening a pull request. Security updates are not delayed (July 2026).
- Actions network firewall (technical preview) logs outbound traffic from workflow runs. Blocking is planned.
- Credential revocation: self-service for all credentials of an enterprise user (June 2026), and a credential revocation API for OAuth and App tokens (March 2026).

## Practical takeaways

- Switch npm publishing to trusted publishing (OIDC) and delete long-lived npm tokens from CI secrets.
- Turn on staged publishing for important npm packages, so a stolen CI credential cannot release a version alone.
- Audit every workflow that uses `pull_request_target` or `workflow_run`. Do not run code from the pull request in those workflows. Keep the new `actions/checkout` defaults.
- Set a workflow execution policy that blocks trigger types you do not use.
- Keep the Dependabot 3-day cooldown. Do not add manual overrides for version updates.
- Before you upgrade to npm v12, list packages that need install scripts, and plan to allow them by name. Replace git and URL dependencies with registry versions.
- Write an incident step to revoke all of a user's credentials, and test it.

## Entities

[[github]], [[dependabot]]

## Concepts

[[ci-cd-security]], [[package-registry-security]], [[software-supply-chain-security]], [[dependency-management]], [[secrets-management]], [[incident-response]], [[repository-access-control]]

## Notable claims & data

- The post names a "pattern of supply chain attacks" but gives no counts or incident names. Another source in the wiki may fill that gap.
- The post gives no release date for npm v12. Later npm docs name version 12.2.0 ([[npm-trusted-publishing-npm-packages]]), so v12 is released. Check the npm release notes for the exact defaults.

## Connections

- [[github-workflow-dependency-lockfiles]] adds pinning of actions, a control against moved tags.
- [[openssf-concise-guide-developing-more-secure-software]] gives the same cooldown advice (about 3 days).
- [[owasp-top-10-2025]] has A03 Software Supply Chain Failures for the same class of risk.
- [[microsoft-securing-future-july-2026-progress-report-microsoft]] reports a related control: blocking pipelines from unapproved package endpoints.
