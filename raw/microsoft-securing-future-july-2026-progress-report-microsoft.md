# Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft Security Blog (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative/
> Publisher: Microsoft Security Blog (News) · Date: 2026-07-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). This is the 4-minute blog summary. The full report (linked as `sfi-progress-report-july-2026` on the Microsoft Trust Center) was not captured.

Author: Salim Chawro, Corporate Vice President, Microsoft Cloud Security.

## Introduction (no heading)

- The Secure Future Initiative (SFI) started two years before this post. The post says AI lets attackers find vulnerabilities, chain attack paths, and scale exploitation faster than manual methods, and that defenders can use the same advances.
- The report groups progress in three themes: secure foundations, proactive defense, future-ready security. It also covers culture, governance, principles, and engineering pillars.

## Secure foundations

Microsoft reports these results (all are Microsoft's own figures):

- Phishing-resistant multifactor authentication protects 99.97% of user/device pairs.
- More than 732,000 resources had public access revoked. Network isolation scales across 1 million resources.
- 1.4 million unused apps were decommissioned. Cross-boundary credential isolation reached 98.7%.
- "Engineering defaults" now stop 83% of pipelines from reaching unapproved package endpoints.
- Lesson stated: foundations last only when teams validate them continuously, not through periodic audits.

## Proactive defense

- Code review and penetration testing stay essential. Frontier AI finds vulnerabilities and chains exploit paths faster than manual review can follow.
- Microsoft built a multi-agent AI system that assesses a cloud service's source code, identity configuration, network topology, and runtime state together, to find composite vulnerabilities. Its security engineers confirmed more than 90% of findings.
- That system builds on the Microsoft Security multi-model agentic scanning system, codename MDASH. MDASH scans source code to identify, validate, and prioritize vulnerabilities at scale.
- More than 100 new detections were added this year (more than 350 total), moving from signature-based to behavior-based and baseline-based detection.
- More than 550,000 critical and high-risk open-source vulnerabilities were remediated. About 3 million container vulnerabilities are patched per month by automation.

## Future-ready security

- Microsoft moves up its Quantum Safe Program timeline. Goal: post-quantum cryptography (PQC) in critical products and services by 2029.
- PQC is now an SFI-measured engineering requirement. Workstreams: network traffic, data at rest, trust-chain modernization.
- ML-KEM and ML-DSA are available today across major platforms. The post names the "harvest now, decrypt later" threat.

## Governance, culture, and principles

- More than 99% of full-time employees completed mandatory "Trust Code" training.
- Accountability runs through a Deputy CISO structure and a central risk register.
- Principles: secure by design, secure by default, secure in operations. Example product: Microsoft 365 Baseline Security Mode.

## What you can do today (advice list)

1. Enforce phishing-resistant MFA and remove legacy authentication protocols.
2. Inventory and classify every tenant. Use secure-by-default provisioning with drift detection.
3. Study how identity, code, configuration, and network relationships interact in production. Rank composite attack paths above isolated findings.
4. Inventory cryptographic dependencies now and plan the post-quantum transition.
5. Turn on Baseline Security Mode in Microsoft 365 (no extra cost, per the post).

## Related posts shown on the page (titles only)

- 2026-12-14: "Agentic offensive framework used in software supply chain attack affecting hundreds".
- 2026-12-11: "Beyond patching: Protecting your business against AI-enabled attacks like ARTEX".
