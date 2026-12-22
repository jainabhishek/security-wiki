---
title: "Principles for Package Repository Security"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jack Cable (CISA), Zach Steindler
date: 2024-02
source_url: https://repos.openssf.org/principles-for-package-repository-security
source_path: raw/openssf-principles-package-repository-security.md
source_id: S083
publisher: OpenSSF Securing Software Repos WG
evidence: community-guide
edition: v0.1 (last updated Feb 2024)
tags: [package-registry, maturity-model, mfa, trusted-publishing]
---

# Principles for Package Repository Security

> An OpenSSF working group taxonomy and four-level maturity model for the security features a package registry should offer.

## Summary

The working group groups registry features into four tracks: Authentication, Authorization, General Capabilities, and CLI Tooling. Each track has capabilities at Levels 1 to 3. Level 1 is the basic floor that every ecosystem should reach. Level 3 is aspirational for small ecosystems. A taxonomy tells which tracks apply: whether the registry has user accounts, and whether it accepts built packages, builds for users, or hosts source only. The document is v0.1. The audience is registry operators, but the CLI track and the account features show what a package consumer or publisher can expect.

## Key points

- Level 1 authentication: verified email, documented recovery, MFA with TOTP at minimum (SMS or email alone does not count), notices on critical account changes, brute-force limits.
- Level 2: phishing-resistant MFA such as WebAuthn, MFA for critical packages (example: top 1 percent by downloads), leaked-password checks, detection of abandoned email domains.
- Level 3: passkeys, MFA for all maintainers, security keys for critical maintainers.
- Authorization: package-scoped API keys with a registry prefix (Level 1), role-based access control (Level 2), short-lived OIDC tokens such as PyPI trusted publishers, secret-scanner integration with automatic revocation, and build provenance (Level 3).
- General: disclosure policy with safe harbor and a 90-day fix aim, typosquatting steps (Level 1); unpublish rules, malware reporting and detection, vulnerability warnings (Level 2); transparency log and OSV-format malicious-package advisories (Level 3).
- CLI: hash or version pinning (Level 1), vulnerability warnings at install (Level 2), SBOM output, auto-remediation, reachability analysis (Level 3).

## Practical takeaways

- When you choose a registry or mirror, check its level against this list: MFA, scoped tokens, trusted publishing, and a malware report path.
- For your own packages, use scoped tokens, publish through OIDC (trusted publishing) and not stored tokens, and turn on MFA for every maintainer.
- Pin dependencies by hash or version and warn on known vulnerabilities in your package client.
- If you run an internal registry, use the four tracks as a gap checklist.

## Entities

[[openssf]], [[cisa]], [[osv]].

## Concepts

[[package-registry-security]], [[dependency-management]], [[software-supply-chain-security]], [[signing-and-provenance]], [[secrets-management]], [[sbom]], [[coordinated-vulnerability-disclosure]].

## Notable claims & data

- Example of "critical" package definition: the top 1 percent by downloads.
- The page marks this as v0.1; the maturity levels may change in later versions.

## Connections

Fits with the incident in [[pypi-token-exfiltration-campaign-github-actions-workflows]], where PyPI recommends Trusted Publishers (Level 3 authorization). Overlaps with [[cncf-software-supply-chain-security-best-practices-v2]].
