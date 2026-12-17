---
title: "PSIRT Services Framework 1.1 (FIRST)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: FIRST Education Advisory Board
date: unknown
source_url: https://www.first.org/standards/frameworks/psirts/
source_path: raw/first-psirt-services-framework-1-1.md
source_id: S409
publisher: FIRST.Org, Inc.
evidence: community-guide
edition: PSIRT Services Framework 1.1
tags: [psirt, first, product-security, vulnerability-handling, disclosure, services-framework]
---

# PSIRT Services Framework 1.1 (FIRST)

> A FIRST guide that lists the services a Product Security Incident Response Team can provide: stakeholder management, discovery, triage, remediation, disclosure, and training.

## Summary

A PSIRT handles security vulnerabilities in the products an organization makes. The framework lists six service areas and breaks each into services, functions, and sub-functions. It describes three team models (distributed, centralized, hybrid) and the setup items a team needs: executive sponsor, stakeholder list, charter, budget, staff, tools, and policies. It says a PSIRT is part of the secure development lifecycle and not a separate group. FIRST states that the framework is a guide and that teams choose their own model. The page shows no date; this record uses the version number in the title.

## Key points

- Six service areas: Stakeholder Ecosystem Management; Vulnerability Discovery; Triage and Analysis; Remediation; Vulnerability Disclosure; Training and Education.
- Models: distributed (small core plus product-team reps; the fixers do not report to the PSIRT), centralized (larger staff; fits smaller organizations), hybrid.
- The PSIRT needs autonomy and a reporting line to an executive.
- Reachability: publish contact details, register `psirt@`, `incidents@`, `security@` in your domain, and register with CNAs.
- Bug bar: document minimum security quality levels; CVSS scores can map to low, medium, high, and critical.
- Keep a component inventory (vendor, product, version) to find affected products fast.
- Tell downstream vendors and use coordinators such as CERT/CC; negotiate timelines early.
- A remedy release plan gives customers a cadence they can plan for.

## Practical takeaways

For a 20-to-200-person company that ships software:

1. Create `security@yourdomain` and a `security.txt` file. Route mail to a named owner.
2. Write a one-page charter: who triages, who decides severity, and who talks to reporters.
3. Write a bug bar: what counts as a vulnerability and which severity needs a fix in which time. Teach it to engineers.
4. Keep an inventory of third-party components and versions, such as an SBOM, so you can find affected products ([[sbom]]).
5. Choose the model: a small company usually uses a centralized core (one or two people) plus on-call engineers.
6. Agree on timelines and contacts with downstream customers and upstream maintainers before an incident.
7. After each fixed issue, run a short postmortem and update the bug bar.

## Entities

[[nist]], [[cisa]].

## Concepts

[[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[incident-response]], [[secure-development-lifecycle]], [[sbom]].

## Notable claims & data

- The framework gives no numbers or time limits. It names tasks, not targets.
- The page does not state the publication date or the changes from version 1.0.

## Connections

Uses CVSS from [[first-common-vulnerability-scoring-system-v4-0]]. Related disclosure guidance: [[first-guidelines-practices-multi-party-vulnerability-coordination-disc]], [[ncsc-s-vulnerability-disclosure-toolkit]], [[cert-cc-vulnerability-disclosure-guidance]], [[owasp-vulnerability-disclosure-cheat-sheet]], [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]]. For AI-system incidents see [[microsoft-incident-response-ai-systems]].
