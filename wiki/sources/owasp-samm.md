---
title: OWASP SAMM (Software Assurance Maturity Model)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP SAMM Project Team
date: living site (read 2026-12-16)
source_url: https://owaspsamm.org/
source_path: raw/owasp-samm.md
source_id: S030
publisher: OWASP
evidence: standard
edition: SAMM v2.0 (2020), as shown on the site on 2026-12-16
tags: [owasp, samm, maturity-model, secure-development, governance]
---

# OWASP SAMM (Software Assurance Maturity Model)

> An OWASP maturity model with five business functions and fifteen security practices that an organization uses to assess and improve its software security.

## Summary

SAMM groups software security work into five business functions: Governance, Design, Implementation, Verification, and Operations. Each has three practices. An organization assesses itself against the practices, compares with peers through the benchmark, and plans improvements. The original model dates from 2009 (Pravir Chandra). Version 2.0 added the Implementation function.

This capture holds the structure and one 2026-10 blog post on AI. The pages that list levels, streams, and questions did not load as text, so this page does not describe them. The team says SAMM stays stable and will add AI guidance as a "translation layer" and update some questions.

## Key points

- Functions and practices: Governance (Strategy and Metrics, Policy and Compliance, Education and Guidance); Design (Threat Assessment, Security Requirements, Secure Architecture); Implementation (Secure Build, Secure Deployment, Defect Management); Verification (Architecture Assessment, Requirements-driven Testing, Security Testing); Operations (Incident Management, Environment Management, Operational Management).
- Tools on the site: assessment, benchmark, and a free Fundamentals course.
- The SAMM team states that AI does not remove responsibility and liability for the results.
- The team plans AI guidance and updates to some questions and quality criteria. It does not plan frequent changes.

## Practical takeaways

- Use SAMM to run a yearly self-assessment. Score each of the 15 practices and pick two or three to raise.
- For a company of 20 to 200 people, start with Secure Build, Secure Deployment, Defect Management, and Incident Management. These sit closest to developers.
- Use the benchmark to compare with peers, and track your scores over time.
- Add AI-written code and agent use to each practice review (for example, threat assessment for agent access, security testing of AI changes), until SAMM publishes its AI guidance.
- Look at the SAMM page on the EU Cyber Resilience Act if you sell products in the EU.

## Entities

[[owasp]]

## Concepts

[[secure-development-lifecycle]], [[threat-modeling]], [[incident-response]], [[secure-by-design]], [[ai-generated-code-risks]]

## Notable claims & data

- Five functions, fifteen practices. Original model 2009. Version 2.0 in 2020 (per the blog post).
- The AI blog post is dated 2026-10-14. It says SAMM updates are planned and gives no date.

## Connections

- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]] is one vendor's SDL that maps onto these functions.
- [[owasp-secure-code-review-cheat-sheet]] covers the Verification function's code review work in detail.
- [[cisa-secure-software-development-attestation-form]] and [[ncsc-guidelines-secure-ai-system-development]] cover related practice lists.
