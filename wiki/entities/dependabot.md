---
title: Dependabot
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [github, dependencies, supply-chain, automation]
---

# Dependabot

> GitHub's tool that opens pull requests to update dependencies and to fix dependencies with known vulnerabilities.

## Overview

Dependabot opens two kinds of pull request. Security updates fix dependencies with known vulnerabilities. Version updates keep dependencies current when no vulnerability exists ([[github-dependabot-version-updates]]). Version updates work for all repositories on GitHub. You turn them on by committing a `dependabot.yml` file ([[github-dependabot-version-updates]]). Security updates are enabled separately ([[github-dependabot-version-updates]]).

## Key facts

- Cooldown: Dependabot waits 3 days after a release before it considers a new version for a version update. The default does not apply to security updates. The `cooldown` option changes it ([[github-dependabot-version-updates]]). GitHub lists this default as a July 2026 change ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).
- GitHub Actions: Dependabot updates action references in workflow files. It also regenerates the matching entry in a workflow dependency lockfile in the same pull request ([[github-dependabot-version-updates]], [[github-workflow-dependency-lockfiles]]).
- Alert limits for Actions: Dependabot alerts cover only actions that use semantic versioning, not actions pinned to commit SHAs ([[github-secure-use-reference]]).
- Reference forms: Dependabot updates `owner/repo@ref` actions. It ignores local references and does not support `docker://` references ([[github-secure-use-reference]]).
- Pull request controls: if maintainers stop interacting with its pull requests, Dependabot pauses updates and notifies them ([[github-dependabot-version-updates]]).
- PyPI says Dependabot and Renovate bypass cooldowns for security updates by default, and that a cooldown alone is not a full answer ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- OpenSSF Scorecard rates a missing dependency update tool (Dependabot or RenovateBot) as High risk ([[scorecard-openssf-scorecard]]).
- The OpenSSF concise guide lists Dependabot as one way to watch for known vulnerabilities in direct and indirect dependencies ([[openssf-concise-guide-developing-more-secure-software]]).
- Actor rules in GitHub's Actions policy plan list Dependabot as trusted automation ([[github-what-s-coming-github-actions-2026-security]]).
- AI triage: [[codex-security]] accepts Dependabot alerts and checks reachability and exploitability. In one example it found the installed version was already patched ([[openai-codex-security-review-sdlc]], [[openai-scaling-cyber-defenders-daybreak]]).
- The README of the Codex Security Action says to add the API key as a Dependabot secret if you scan Dependabot pull requests ([[openai-codex-security-github-action-readme]]). The Claude Security Action passes Dependabot pull requests with no scan ([[anthropic-scan-codebase-vulnerabilities]]).

## Relationships

- Concepts: [[dependency-management]], [[software-supply-chain-security]], [[ci-cd-security]], [[vulnerability-management]].
- Companions: [[openssf-scorecard]], [[osv]], [[codeql]].

## Appears in

- [[github-dependabot-version-updates]]
- [[github-disrupting-supply-chain-attacks-npm-github-actions]]
- [[github-secure-use-reference]]
- [[github-workflow-dependency-lockfiles]]
- [[github-what-s-coming-github-actions-2026-security]]
- [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]
- [[scorecard-openssf-scorecard]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openai-codex-security-review-sdlc]]
- [[openai-scaling-cyber-defenders-daybreak]]

## Contradictions / open questions

- Cooldown length: GitHub's default is 3 days for version updates, and it exempts security updates ([[github-dependabot-version-updates]], living docs read 2026-12-16). OpenSSF suggests a minimum package age of 24 to 72 hours ([[openssf-what-dependency-firewall]]). The Secure Supply Chain Consumption Framework aims to patch exploited open-source vulnerabilities in under 72 hours ([[github-secure-supply-chain-consumption-framework]]). The sources treat these as different update types, and they are consistent.
- Lockfile status: GitHub listed the workflow dependency lockfile as roadmap on 2026-03-26 ([[github-what-s-coming-github-actions-2026-security]]). The docs read on 2026-12-16 describe it as available ([[github-workflow-dependency-lockfiles]]). The docs show no general availability date.
- The sources give no current Dependabot version, because it is a hosted service.
