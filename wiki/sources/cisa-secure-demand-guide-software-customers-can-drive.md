---
title: "Secure by Demand Guide: How Software Customers Can Drive a Secure Technology Ecosystem"
type: source
created: 2026-12-16
updated: 2026-12-16
author: CISA
date: 2026-12-14
source_url: https://www.cisa.gov/resources-tools/resources/secure-demand-guide
source_path: raw/cisa-secure-demand-guide-software-customers-can-drive.md
source_id: S076
publisher: CISA
evidence: standard
edition: Page revised 2026-12-14; the first issue date is not shown on the page
tags: [procurement, secure-by-design, vendor-assessment, government-guidance]
---

# Secure by Demand Guide: How Software Customers Can Drive a Secure Technology Ecosystem

> A CISA fact sheet that lists questions a software buyer should ask a vendor about product security.

## Summary

The guide is the buyer-side counterpart to CISA's Secure by Design guidance. CISA says many procurement checks look at the vendor's own enterprise security and compliance, and few look at product security. The guide gives questions for five areas: authentication, removing classes of vulnerability, evidence of intrusions (logs), software supply chain, and vulnerability disclosure. It also lists artifacts a buyer can ask for, such as an SBOM and a memory safe roadmap. It says to use the questions before, during, and after procurement.

## Key points

- Artifacts to request: an SBOM of third-party components, and roadmaps that remove classes of vulnerability.
- Check yourself: baseline logging and SSO, a public vulnerability disclosure policy, timely and correct CVE records, the Secure by Design Pledge and progress reports.
- Authentication: SSO at no extra cost; MFA or passkeys on by default and free; no default passwords.
- Vulnerability classes: parameterized queries, template frameworks that block cross-site scripting, memory safe languages, and secure building-block libraries.
- Logs: for cloud and SaaS vendors, keep and share security logs for at least six months at no extra charge. Cover configuration changes, identity events, and data access.
- Supply chain: SBOM in a standard machine-readable format, including open source; a process (for example an OSPO) to vet and support open source components.
- Disclosure: accurate CWE and CPE fields in every CVE record, and a policy that authorizes testing by the public.

## Practical takeaways

- Add these questions to your vendor review form. Ask for the SBOM and the vendor's disclosure policy URL before you sign.
- Put log retention (six months or more), SSO without a surcharge, and MFA defaults into the contract.
- Apply the same list to your own product: parameterized queries everywhere, a template framework with output escaping, and a CWE on each CVE you issue.
- Create a vendor-check step for security patches: confirm the vendor supports automatic updates.

## Entities

[[cisa]], [[nist-ssdf]], [[nist]].

## Concepts

[[secure-by-design]], [[sbom]], [[memory-safety]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[software-supply-chain-security]], [[secure-development-lifecycle]].

## Notable claims & data

- CISA states that most exploited vulnerabilities come from classes of defect that can be prevented at scale.
- CISA defines a default password as a universally shared password present by default across a product.
- The page shows no original publication date. The manifest date of 2026-12 reflects the page revision date only.

## Connections

Extends [[cisa-case-memory-safe-roadmaps]]: the guide tells buyers to ask for the memory safe roadmap that guide asks vendors to publish.
