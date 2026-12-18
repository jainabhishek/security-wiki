---
title: Product Security Bad Practices (Version 2)
type: source
created: 2026-12-16
updated: 2026-12-18
author: CISA and the FBI
date: 2025-01-17
source_url: https://www.cisa.gov/resources-tools/resources/product-security-bad-practices
source_path: raw/cisa-product-security-bad-practices.md
source_id: S008
publisher: CISA
evidence: standard
edition: Version 2.0 (January 2025)
status:
tags: [cisa, secure-by-design, memory-safety, default-passwords, kev, vdp]
---

# Product Security Bad Practices (Version 2)

> CISA and FBI list 13 product security practices that they call exceptionally risky, with a recommended fix for each. The guidance is voluntary.

## Summary

CISA and the FBI wrote this list for software makers, and mainly for products used in critical infrastructure. It has 13 items in three groups: product properties (8), security features (2), and organizational processes (3). Version 2.0 (January 2025) added three items after 78 public comments: weak cryptography, hardcoded credentials, and product support periods. The text says that it is non-binding, and that an item missing from the list is not endorsed.

## Key points

- Memory safety (1): use memory-safe languages for new product lines. Publish a memory safety roadmap by the end of 2025 for existing products. No roadmap is needed if end of support is before 2030-01-01.
- Injection (2, 3): use parameterized queries or an ORM for SQL. For OS commands, keep input apart from the command, use library functions, and use restrictive allowlists (alphanumeric and underscore).
- Default passwords (4): no shared defaults. Use random per-instance passwords or force a new password at install.
- KEV (5): patch Known Exploited Vulnerabilities in components before release. For new KEVs, patch at no cost within 30 days of the component patch being available.
- Open-source components (6): critical means CVSS 9.0 or more. Keep an SBOM, scan each component and update, cache dependencies in your own build systems, and do not update from unverified public sources.
- Crypto (7): avoid TLS 1.0/1.1, MD5, SHA-1, DES. Begin post-quantum support per NIST guidance.
- Secrets (8): no hardcoded credentials. Use a secret manager and scan for secrets.
- MFA (9): support MFA, including phishing-resistant MFA, in the baseline product, and enable it by default for administrators. Passkeys count.
- Logging (10): give customers machine-readable logs. For cloud and SaaS keep them at least 6 months at no extra charge.
- CVEs (11): issue CVEs for at least all critical or high-impact (CVSS 7.0 or more) vulnerabilities, with the CWE field filled in.
- Disclosure (12): publish a vulnerability disclosure policy (VDP) that authorizes testing and promises no legal action for good-faith research.
- Support period (13): state the support period at sale for on-premises products and patch through it.

## Practical takeaways

- Add a CI check that fails the build on string-built SQL and OS command calls (CWE-89, CWE-78). Use CodeQL or Semgrep-style rules.
- Run a secret scanner on every push and on full history. Move all secrets to a secret manager.
- Require MFA, with passkeys or hardware keys, on all admin accounts in your product. Offer single sign-on.
- Publish a VDP and a reporting address. Write that good-faith research gets no legal action.
- Set an internal rule: patch a KEV in a dependency within 30 days of the fix being available. Check your dependencies against the KEV catalog.
- Keep an SBOM per release and a dependency cache (proxy) inside your build system.
- Write a memory safety roadmap if you ship C or C++. List the network-facing and cryptographic code first.
- Log admin changes, sign-ins, token creation, and data access, and keep 6 months.

## Entities

[[cisa]]

## Concepts

[[secure-by-design]], [[memory-safety]], [[secrets-management]], [[sbom]], [[dependency-management]], [[vulnerability-management]], [[coordinated-vulnerability-disclosure]], [[secure-coding]], [[nist-ssdf]]

## Notable claims & data

- The 30-day KEV patch period counts from when a patch for the affected component is available, not from the KEV listing date.
- Item 1 sets a date (end of 2025) for a memory safety roadmap. A source dated after 2025 may report on who met it.
- Critical (CVSS 9.0 or more) and high (7.0 or more) are the document's own definitions for items 6 and 11.

## Connections

- The CISA and NSA guide "Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development" (S045, not captured) gives the longer memory-safety guidance behind item 1.
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] states the principles that this list puts into practice.
- [[mitre-2026-cwe-top-25-most-dangerous-software]] ranks CWE-78, CWE-89, and CWE-119-family weaknesses that items 1 to 3 target.
- [[gov-software-security-code-practice]] has similar vendor duties (disclosure process, support notice).
