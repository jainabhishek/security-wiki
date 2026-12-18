---
title: "Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Salim Chawro
date: 2026-07-10
source_url: https://www.microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative/
source_path: raw/microsoft-securing-future-july-2026-progress-report-microsoft.md
source_id: S002
publisher: Microsoft Security Blog
evidence: vendor-claim
edition: SFI progress report, July 2026
status:
tags: [microsoft, secure-future-initiative, ai-vulnerability-discovery, post-quantum, mfa]
---

# Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative

> A blog summary of Microsoft's own security results under its Secure Future Initiative, including an AI scanner for source code and a goal of post-quantum cryptography by 2029.

## Summary

Salim Chawro, Microsoft's Corporate Vice President for Cloud Security, summarizes the July 2026 Secure Future Initiative (SFI) report. The post groups results into secure foundations, proactive defense, and future-ready security. All figures are Microsoft's own, and nobody outside Microsoft can check them from this post. The full report was not captured. This page records only the blog post.

## Key points

- Microsoft reports phishing-resistant MFA on 99.97% of user/device pairs.
- Microsoft reports that 83% of pipelines can no longer reach unapproved package endpoints because of "engineering defaults".
- Microsoft reports 1.4 million unused apps decommissioned, cross-boundary credential isolation at 98.7%, and more than 732,000 resources with public access revoked.
- Microsoft built a multi-agent AI system that reviews a cloud service's source code, identity configuration, network topology, and runtime state together. Microsoft reports that its security engineers confirmed more than 90% of the findings.
- That system builds on MDASH, Microsoft's multi-model agentic scanning system that finds, validates, and ranks vulnerabilities in source code.
- Microsoft reports more than 550,000 critical and high-risk open-source vulnerabilities remediated, and about 3 million container vulnerabilities patched per month by automation.
- Microsoft targets post-quantum cryptography in critical products and services by 2029. ML-KEM and ML-DSA are named as available today.
- The post lists five steps for other organizations: phishing-resistant MFA, tenant inventory with drift detection, ranking composite attack paths, a cryptographic inventory, and Microsoft 365 Baseline Security Mode.

## Practical takeaways

- Require phishing-resistant MFA (passkeys or hardware keys) for every developer and admin account. Remove legacy authentication.
- Block build pipelines from reaching package sources you did not approve. Microsoft reports that this default covers 83% of its pipelines. Use an allowlist of registries or a dependency proxy.
- Keep a list of every cryptographic algorithm and library in your code. You need it to plan a move to ML-KEM and ML-DSA.
- Review findings by attack path (identity plus code plus configuration), not as isolated scanner results.
- Treat the percentages as Microsoft's own targets and results. They are not benchmarks for a 20-to-200-person company.

## Entities

[[microsoft]]

## Concepts

[[secure-by-design]], [[ci-cd-security]], [[dependency-management]], [[ai-vulnerability-discovery]], [[vulnerability-management]], [[agent-identity-and-credentials]]

## Notable claims & data

- "More than 90% of findings confirmed by our security engineers" is a vendor claim. The post gives no sample size or false-positive method.
- "83% of pipelines" and "99.97% of user/device pairs" are vendor claims with no method shown.

## Connections

- [[microsoft-sdl-evolving-security-practices-ai-powered]] describes the SDL changes that sit beside this program.
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]] reports a comparable AI find-and-fix effort at Google.
