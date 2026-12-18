---
title: "Dependabot version updates"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: unknown
source_url: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates
source_path: raw/github-dependabot-version-updates.md
source_id: S089
publisher: GitHub Docs
evidence: docs
edition: Living page, read 2026-12-16
tags: [dependabot, dependency-updates, github-actions, cooldown]
---

# Dependabot version updates

> GitHub documentation for Dependabot version updates: automatic pull requests that keep dependencies and Actions current, with a default 3-day cooldown.

## Summary

Dependabot opens pull requests for security updates and for version updates. You turn on version updates by committing `dependabot.yml`. Dependabot decides what is newer from semantic versioning. By default it waits 3 days after a release before it proposes the version, and the `cooldown` option changes that. The cooldown does not apply to security updates. Dependabot also updates action references in workflow files and reusable workflows, and keeps a workflow dependency lockfile in step. It can update vendored dependencies. If maintainers ignore its pull requests, it pauses.

## Key points

- Two kinds of PR: security updates (known vulnerabilities) and version updates (keep current).
- Enable with a `dependabot.yml` file in the repository.
- Default cooldown: 3 days for version updates; security updates skip it; configurable with `cooldown`.
- Actions: Dependabot updates action references and reusable workflow references, and regenerates the matching lockfile entry in the same PR.
- Vendored dependencies are supported for some package managers.
- Dependabot pauses updates when maintainers stop interacting with its PRs.
- Available for all repositories on GitHub.

## Practical takeaways

- Commit `dependabot.yml` with the `github-actions` ecosystem and each package ecosystem you use.
- Keep the 3-day default cooldown, or lengthen it, so new releases have time for registries to pull malicious versions. See [[openssf-what-dependency-firewall]] for the 24 to 72 hour range.
- Enable security updates in addition, so urgent fixes skip the cooldown.
- Pin actions to commit SHAs or use the workflow lockfile, and let Dependabot move them.
- Have someone own the Dependabot PR queue so it does not pause.

## Entities

[[github]], [[dependabot]].

## Concepts

[[dependency-management]], [[ci-cd-security]], [[vulnerability-management]], [[software-supply-chain-security]].

## Notable claims & data

- The 3-day default cooldown is stated in GitHub's documentation as of 2026-12-16. Check the page for later changes.

## Connections

Supports the "Update It" practice in [[github-secure-supply-chain-consumption-framework]] (UPD-2 and UPD-3). Matches the cooldown idea in [[openssf-what-dependency-firewall]]. Scorecard checks for a dependency update tool: [[scorecard-openssf-scorecard]].
