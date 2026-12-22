---
title: "Secure-by-Design: Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software"
type: source
created: 2026-12-16
updated: 2026-12-16
author: CISA and 17 U.S. and international partner agencies
date: 2023-10-25
source_url: https://www.cisa.gov/resources-tools/resources/secure-by-design
source_path: raw/cisa-secure-design-shifting-balance-cybersecurity-risk-principles.md
source_id: S011
publisher: CISA
evidence: standard
edition: Updated edition, October 2023 (first edition April 2023)
status:
tags: [cisa, secure-by-design, secure-by-default, principles, vendor-accountability]
---

# Secure-by-Design: Shifting the Balance of Cybersecurity Risk

> A joint guide from CISA and partner agencies that asks software makers to take ownership of customer security outcomes, with three principles and a list of tactics.

## Summary

The October 2023 update expands the April 2023 guide. It defines secure by design and secure by default, then gives three principles: take ownership of customer security outcomes, embrace radical transparency and accountability, and lead from the top. For each principle it lists ways to show progress with public artifacts. It lists tactics tied to NIST SSDF tasks, for example memory-safe languages, parameterized queries, SBOMs, and vulnerability disclosure. It also tells customers to ask vendors for evidence ("secure by demand"). The guide is voluntary. The manifest dates the page "2023-10 (updated guide, 2025)", but the CISA page shows only the 2023-10-25 revision.

## Key points

- Secure by default means resilient to prevalent exploitation techniques out of the box without added charge. Security features belong in the base product, like seatbelts in a car.
- A small set of root causes produces a large set of vulnerabilities. Fix the class, not one instance at a time.
- Hardening guides do not scale. Replace them with safe defaults and "loosening guides" that explain the risk of each relaxation.
- Default tactics: no default passwords; MFA for privileged users on by default; SSO at no extra cost; audit logs at no extra charge; attention-grabbing alerts for unsafe states.
- Development tactics named with SSDF IDs: memory-safe languages (PW.6.1), web template frameworks with auto-escaping (PW.5.1), parameterized queries (PW.5.1), SAST and DAST (PW.7.2, PW.8.2), code review (PW.7.1, PW.7.2), SBOM (PS.3.2, PW.4.1), disclosure programs with legal safe harbor (RV.1.3).
- The guide says a manufacturer that does not require phishing-resistant MFA for all employees cannot be seen as delivering secure by design products.
- Evidence to publish: patching statistics, threat models, SBOMs, a vulnerability disclosure policy, a secure by design roadmap, and a memory-safety roadmap.
- Leadership: name a senior executive, report to the board, set incentives, create a council.
- The guide says it applies to AI software and models too.
- The guide warns not to treat a high CVE count as a negative metric.

## Practical takeaways

- Ship secure settings as the default in your own product. Do not publish a long hardening guide in place of a safe default.
- Require phishing-resistant MFA for every employee and enforce MFA for customer admins by default.
- When a bug appears, search for the same class of bug in the whole codebase and fix the class (for example with a shared sanitizer or a lint rule).
- Name one senior owner for product security and report progress to the board or the owners each quarter.
- Publish a vulnerability disclosure policy with legal safe harbor for good-faith research.
- Use this guide as a checklist of questions for vendors you buy from.

## Entities

[[cisa]], [[nist-ssdf]], [[ncsc-uk]]

## Concepts

[[secure-by-design]], [[memory-safety]], [[secure-coding]], [[sbom]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[threat-modeling]], [[secure-development-lifecycle]]

## Notable claims & data

- The first edition (April 13, 2023) has 15 pages and a different title ("Principles and Approaches for Security-by-Design and -Default"). The CISA page links to that older PDF. The October 2023 PDF is at a different URL (see the raw capture).
- The guide gives no measured results. It is a set of recommendations.

## Connections

- [[cisa-product-security-bad-practices]] lists concrete practices CISA calls dangerous.
- [[google-secure-design-google]] and [[google-secure-design-google-s-perspective-memory-safety]] describe one company's implementation of the same ideas.
- [[nist-sp-800-218-rev-1-ssdf-version]] holds the SSDF tasks that this guide cites.
- [[gov-software-security-code-practice]] names secure by design and secure by default in principle 1.4.
