---
title: Software Security Code of Practice
type: source
created: 2026-12-16
updated: 2026-12-16
author: UK DSIT and DCMS, with the NCSC
date: 2025-05-07
source_url: https://www.gov.uk/government/publications/software-security-code-of-practice
source_path: raw/gov-software-security-code-practice.md
source_id: S007
publisher: UK DSIT / NCSC
evidence: standard
edition: Software Security Code of Practice, 7 May 2025 (page updated 15 January 2026)
status:
tags: [uk, ncsc, code-of-practice, software-vendors, build-environment]
---

# Software Security Code of Practice

> A voluntary UK government code with 14 principles in 4 themes that software vendors should meet, co-sealed by the Canadian Centre for Cyber Security.

## Summary

The code asks software vendors to meet 14 principles: secure design and development (4), build environment security (2), secure deployment and maintenance (5), and communication with customers (3). Each vendor appoints a Senior Responsible Owner at senior leadership level. The code is voluntary. The government offers a self-assessment form and plans a certification scheme. It applies to organizations of any size that develop and sell software. It does not target open-source maintainers. The NCSC implementation guidance is a separate document and this page does not summarize it.

## Key points

- 14 principles, 4 themes. All principles apply to a vendor that develops and sells software. Resellers follow principles 3 and 4 (the text says "3 to 4"). In-house developers follow 1 and 2, and 3 where in scope.
- 1.1 to 1.4: follow a secure development framework; know the software composition and assess third-party risk; test software and updates before release; follow secure by design and secure by default.
- 2.1 and 2.2: protect the build environment against unauthorised access; control and log changes to it.
- 3.1 to 3.5: secure distribution; a published vulnerability disclosure process; detect, prioritise, and manage component vulnerabilities; report vulnerabilities to relevant parties; timely updates.
- 4.1 to 4.3: state the support level; give at least 1 year's notice before end of support; share notable incident information.
- A "secure development framework" must at minimum cover threat modelling, secure coding practices, requirements capture, governance and roles, test strategy, data management, and configuration management.
- Assurance follows the NCSC Principles Based Assurance method. A certification scheme is planned but not yet published as of the page date.
- The code says it reflects the US SSDF and the EU Cyber Resilience Act.

## Practical takeaways

- Name one executive as Senior Responsible Owner for software security, and put the name in your security policy.
- Write a vulnerability disclosure policy and publish a contact (principle 3.2). A `security.txt` file at `/.well-known/security.txt` is the usual place.
- Keep the build environment separate from where developers write and test code, restrict who can change it, and log changes (principles 2.1 and 2.2).
- State your support period for each product in writing, and promise at least 12 months' notice before you end support (principle 4.2).
- If you sell to UK customers, expect them to ask for the self-assessment form.

## Entities

[[ncsc-uk]], [[nist-ssdf]]

## Concepts

[[secure-development-lifecycle]], [[secure-by-design]], [[threat-modeling]], [[ci-cd-security]], [[software-supply-chain-security]], [[dependency-management]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]]

## Notable claims & data

- The code is voluntary. The government says it is "monitoring uptake". No uptake figure appears in the captured text.
- The ambassador firms named (Cisco, Palo Alto Networks, Sage, Santander, NCC Group) are named as supporters. Their conformance is not assessed in the code.

## Connections

- [[nist-sp-800-218-rev-1-ssdf-version]] is the US framework this code says it reflects.
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] and [[cisa-product-security-bad-practices]] set related vendor expectations in the US.
- [[openssf-concise-guide-developing-more-secure-software]] gives developer-level practices for principles 1.1 to 1.4.
