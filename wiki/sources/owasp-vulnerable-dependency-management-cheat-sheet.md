---
title: Vulnerable Dependency Management Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series
date: living
source_url: https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html
source_path: raw/owasp-vulnerable-dependency-management-cheat-sheet.md
source_id: S099
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living page, read 2026-12-16 (cites OWASP Top 10:2025 and ASVS 5.0)
tags: [owasp, dependencies, vulnerability-management, backporting, epss, kev]
---

# Vulnerable Dependency Management Cheat Sheet

> OWASP's decision guide for what to do when a scanner finds a vulnerable third-party dependency, in five cases from "patch exists" to "backport it yourself".

## Summary

The sheet gives a playbook by situation. It first says how to rank findings (known exploitation, EPSS, reachability, VEX). It then covers five cases: a patch is out (Case 1), a patch is months away (Case 2), no patch will come (Case 3), the provider does not know about the bug (Case 4), and a fix exists but cannot be adopted (Case 5, backporting). It ends with free and commercial scanners and guidance on buying maintained backports.

## Key points

- Prioritize with CISA KEV first, then EPSS (30-day exploitation probability), then reachability. CVSS shows severity only.
- Act on the direct dependency when the vulnerable one is transitive.
- A temporary wrapper or input check is valid only if it blocks the exploit conditions on every call path. A regex wrapper is not a general defense against remote code execution.
- Bar for an in-house patch: a test that fails before and passes after; the dependency's tests still pass; suppress the scanner alert per CVE afterward.
- Scanners flag backported packages because the version string stays the same.
- Risk acceptance belongs to the Chief Risk Officer (fallback CISO).
- Tools named: OWASP Dependency-Check, npm audit, Dependency-Track, Trivy, Grype, Renovate, Snyk, JFrog Xray.

## Practical takeaways

1. Run dependency scanning from the first commit, in CI, with at least two data sources.
2. Triage in this order: in CISA KEV, high EPSS, reachable and exposed, then CVSS.
3. For each finding, record one of: upgraded, mitigated (with CVE-scoped ignore and expiry), backported, or risk accepted (named approver).
4. Write a fail-before, pass-after regression test for every in-house fix or workaround.
5. Publish backported artifacts to your internal registry with provenance, and set a reminder to drop them when the upgrade becomes possible.
6. Let a bot (Renovate or Dependabot) open update pull requests.

## Entities

[[owasp]], [[owasp-top-10]], [[owasp-asvs]], [[cisa]], [[dependabot]], [[osv]]

## Concepts

[[dependency-management]], [[vulnerability-management]], [[sbom]], [[software-supply-chain-security]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- Researchers often fully disclose after 30 days without a vendor reply (the sheet says "most of the time"; no data given).

## Connections

Companion for npm: [[owasp-npm-security-cheat-sheet]]. Aligns with [[nist-sp-800-161-rev-1-cybersecurity-supply]].
