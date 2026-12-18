---
title: "Secure Your OSS Project: A Guide to the OpenSSF Baseline Badge"
type: source
created: 2026-12-16
updated: 2026-12-16
author: David A. Wheeler (OpenSSF)
date: 2026-02-25
source_url: https://openssf.org/blog/2026/02/25/getting-an-openssf-baseline-badge-with-the-best-practices-badge-system/
source_path: raw/openssf-secure-oss-project-guide-openssf-baseline-badge.md
source_id: S021
publisher: OpenSSF
evidence: community-guide
edition: OSPS Baseline v2025.10.10 (v2026.02.19 coming)
tags: [openssf, osps-baseline, best-practices-badge, open-source, maintainers]
---

# Secure Your OSS Project: A Guide to the OpenSSF Baseline Badge

> An OpenSSF how-to for earning a baseline-1 badge at bestpractices.dev, a self-assessed checklist of security requirements for open source projects.

## Summary

The OSPS Baseline is a three-level checklist (baseline-1 to baseline-3) of minimum security requirements by project maturity. David Wheeler explains how to register a project at bestpractices.dev, choose the "baseline" or "metal" series, and answer each criterion with Met, Unmet, N/A, or unknown. The site fills some answers by inspecting the repository.

Badge claims are mostly self-asserted. The answers are public, and automation can override some false claims. The post covers the badge site's version v2025.10.10, with v2026.02.19 coming.

## Key points

- Baseline series: MUST-only security checklist. Metal series: a larger set with suggestions and quality items.
- Completion of baseline-1 at 100% earns the baseline-1 badge.
- OSPS-AC-01.01 requires multi-factor authentication to read or modify sensitive resources in the authoritative repository. GitHub hosting meets it (GitHub has required MFA since March 2023).
- New requirements first show as "future" criteria, so a current badge stays valid while maintainers adapt.
- Automation: JSON and SVG endpoints, and a `.bestpractices.json` file in the repository for proposed answers.

## Practical takeaways

- If your company maintains open source projects, register each one at bestpractices.dev and complete baseline-1 first.
- Check every yellow robot answer by hand. The site fills them in automatically.
- Write justification text for each criterion, even when not required.
- Use `.bestpractices.json` to keep badge answers in version control, then review the proposals.
- Use the baseline list as a checklist for internal repositories too. Start with MFA on the source host and move on to baseline-2 and baseline-3 items.
- When you choose an open source dependency, look for a badge, but remember that badge claims are self-asserted.

## Entities

[[openssf]], [[github]], [[openssf-scorecard]]

## Concepts

[[repository-access-control]], [[software-supply-chain-security]], [[secure-development-lifecycle]], [[dependency-management]]

## Notable claims & data

- The Baseline site version supported is v2025.10.10. Release v2026.02.19 follows.
- GitHub has required MFA since March 2023 (the post's statement).
- "Badge claims are mostly self-assertions" is the post's own caveat.

## Connections

- [[owasp-samm]] is a different maturity model for organizations, not for single open source projects.
