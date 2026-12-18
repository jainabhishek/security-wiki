---
title: "What's coming to our GitHub Actions 2026 security roadmap"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Greg Ose, Stephen Glass
date: 2026-03-26
source_url: https://github.blog/news-insights/product-news/whats-coming-to-our-github-actions-2026-security-roadmap/
source_path: raw/github-what-s-coming-github-actions-2026-security.md
source_id: S057
publisher: GitHub Blog
evidence: vendor-claim
edition: roadmap as published 2026-03-26, updated 2026-03-30
models: []
as_of:
status:
superseded_by: []
tags: [github-actions, ci-cd, roadmap, egress-firewall, scoped-secrets]
---

# What's coming to our GitHub Actions 2026 security roadmap

> GitHub announces planned Actions features: workflow dependency locking, policy rules for who and what can run, scoped secrets, and an egress firewall for runners.

## Summary

GitHub reports that attacks on `tj-actions/changed-files`, Nx, and `trivy-action` show attackers now target CI/CD automation itself. It lays out a 2026 roadmap in three layers: ecosystem, attack surface, and infrastructure. All items are plans with target windows (3-9 months from 2026-03-26), not shipped features. Check GitHub's changelog before you rely on any of them. The source is a vendor roadmap, so every claim is `vendor-claim`.

## Key points

- A `dependencies:` section in workflow YAML will pin direct and transitive actions to commit SHAs. A hash mismatch stops the run. Preview in 3-6 months, GA in 6 months.
- Ruleset-based execution policy: actor rules and event rules. Example given: prohibit `pull_request_target`, allow only `pull_request`. An evaluate mode shows what a rule would block before enforcement.
- Scoped secrets bind to repositories, branches, environments, workflow paths, or trusted reusable workflows. Write access will stop granting secret management; a custom role will grant it.
- Actions Data Stream sends run telemetry to Amazon S3 or Azure Event Hub / Data Explorer.
- A native egress firewall for GitHub-hosted runners works at Layer 7 outside the runner VM, with monitor and enforce modes. Preview in 6-9 months.

## Practical takeaways

1. Do not wait for the roadmap. Pin every third-party action to a full commit SHA today.
2. Plan to ban `pull_request_target` by policy. Inventory which workflows use it now.
3. Move secrets to environment-scoped secrets and stop broad organization secrets.
4. Reduce who has write access to repositories that hold deploy secrets, since write access will not carry secret rights once the change ships.
5. When the egress firewall reaches preview, run it in monitor mode first, build the allowlist from real traffic, then enforce.

## Entities

[[github]] · [[dependabot]]

## Concepts

[[ci-cd-security]] · [[software-supply-chain-security]] · [[secrets-management]] · [[repository-access-control]] · [[dependency-management]] · [[signing-and-provenance]]

## Notable claims & data

- GitHub claims the egress firewall stays immutable even if an attacker gets root inside the runner (`vendor-claim`).
- Milestone windows: preview 3-6 months and GA 6 months for lock files, policy, and scoped secrets; Data Stream GA in 6-9 months.
- Immutable releases are named as the future publishing model for actions.

## Connections

- Responds to the attack pattern in [[github-trivy-ecosystem-supply-chain-temporarily-compromised]].
- Its `pull_request_target` restriction follows [[github-keeping-github-actions-workflows-secure-part-1]].
- Current hardening steps live in [[github-secure-use-reference]] and [[owasp-ci-cd-security-cheat-sheet]].
