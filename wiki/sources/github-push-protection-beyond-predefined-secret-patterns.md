---
title: "Push protection beyond predefined secret patterns"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: 2026-10-28
source_url: https://github.blog/changelog/2026-10-28-push-protection-beyond-predefined-secret-patterns/
source_path: raw/github-push-protection-beyond-predefined-secret-patterns.md
source_id: S077
publisher: GitHub Changelog
evidence: vendor-claim
edition: Public preview, 2026-10-28
tags: [secrets, push-protection, github, secret-scanning]
---

# Push protection beyond predefined secret patterns

> GitHub adds an AI classifier to push protection so it can block secrets that have no known pattern.

## Summary

Push protection used to block only secrets that match a predefined pattern. GitHub, with Microsoft Applied Sciences, built a classifier that reads the code around a possible secret. It runs next to the pattern detectors and works on pushes, commits in the GitHub UI, and file uploads. It is in public preview and off by default. It needs push protection and AI-detected secret scanning enabled first. It uses AI credits.

## Key points

- GitHub reports early results: the classifier more than doubled the number of pushes where push protection caught a secret. GitHub gives user-reported precision "rivaling" partner detectors but no figures. These are vendor claims.
- A block names the location. To fix it, remove the secret from every commit in the push and push again.
- Existing bypass and delegated bypass workflows still apply. Agents must get authorization before they bypass a block.
- Repository setting path: Settings > Advanced Security > Secret Protection > AI-detected secrets > Block AI-detected secrets.
- Security configuration REST API fields: `secret_scanning_generic_secrets`, `secret_scanning_push_protection`, `secret_scanning_generic_secrets_push_protection`. Set each to `enabled`.
- Available on github.com with GitHub Secret Protection (GHSP) or GitHub Advanced Security (GHAS). Billing starts when you enable it. Post-push AI-detected alerts stay free with GHSP and GHAS.

## Practical takeaways

- In a trial organization, enable all three fields in a custom security configuration and apply it to a few repositories. Watch the block rate and the false-positive reports before you widen it.
- Rewrite history so no commit in the push holds the secret. Rotate any secret that reached a remote.
- Write a rule that coding agents never bypass push protection without a human decision.
- Budget for AI credits, because billing starts at enablement.

## Entities

[[github]], [[microsoft]].

## Concepts

[[secrets-management]], [[repository-access-control]], [[coding-agent-security]].

## Notable claims & data

- "More than doubled" the pushes where a secret was caught (GitHub, early results, no baseline given).

## Connections

Works with [[github-workflow-execution-protections-github-actions-generally-availab]] as part of GitHub's 2026 controls for the push path and the CI path.
