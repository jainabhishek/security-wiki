---
title: "SP 800-218 Rev. 1 (ipd), SSDF Version 1.2: Recommendations for Mitigating the Risk of Software Vulnerabilities"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harold Booth, Michael Ogata, Karen Kent, Murugiah Souppaya, Donna Dodson
date: 2025-12-17
source_url: https://csrc.nist.gov/pubs/sp/800/218/r1/ipd
source_path: raw/nist-sp-800-218-rev-1-ssdf-version.md
source_id: S004
publisher: NIST
evidence: standard
edition: SSDF v1.2, initial public draft (December 2025); SP 800-218 v1.1 (February 2022) is the final version
status:
tags: [nist, ssdf, sdlc, draft, eo-14306]
---

# SP 800-218 Rev. 1 (ipd), SSDF Version 1.2

> The December 2025 draft update of the NIST Secure Software Development Framework. It adds two practices, PO.6 (continuous improvement) and PS.4 (robust updates), and new examples.

## Summary

The SSDF is a set of high-level secure development practices in four groups: Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW), and Respond to Vulnerabilities (RV). This draft, version 1.2, answers Executive Order 14306. It adds practices PO.6 and PS.4 and many examples. It removes the EO 14028 reference and appendix. NIST published it on 2025-12-17 and closed comments on 2026-01-30. On 2026-12-16 the CSRC page still shows only the draft, so version 1.1 remains the final version. The SSDF states outcomes and does not say how to meet them.

## Key points

- Status: initial public draft. Do not describe v1.2 as final. Version 1.1 (2022) is the final text.
- New practice PO.6 has three tasks: improve development environments after new threats (PO.6.1), adopt techniques that avoid errors, such as languages that remove vulnerability classes (PO.6.2), and review vulnerability response decisions (PO.6.3).
- New practice PS.4 has four tasks: test releases (PS.4.1), use canary and staged rollouts (PS.4.2), include rollback and block rollback to vulnerable versions (PS.4.3), and keep the update engine reliable (PS.4.4).
- PW.4.4 gains Example 8: review third-party libraries for ownership changes and assess the effect.
- PW.5.1 gains Example 10 (use input formats that are easy to validate) and Example 11 (use formal methods and provers where appropriate, balancing cost and risk).
- PW.1.1 gains Example 5: share risk and threat models with customers under controlled disclosure.
- The document says practices are not prioritized and the frequency values are notional.
- Vulnerabilities include insecure configuration, wrong trust assumptions, and outdated risk analysis, not only coding flaws.

## Practical takeaways

- Use the four groups (PO, PS, PW, RV) as the headings of your secure development policy. Add one owner per group.
- Add a yearly review step (PO.6): list which tools, languages, and logs you will improve, and review past "won't fix" decisions.
- If you ship updates to customers, add a staged rollout, a rollback path, and a block on installing older vulnerable versions (PS.4).
- Add an ownership-change check for dependencies (PW.4.4 Example 8). For example, watch for a changed maintainer or a changed owner of a package.
- Treat the draft as guidance on direction. Cite v1.1 when a contract or customer asks for "the SSDF".

## Entities

[[nist-ssdf]], [[nist]], [[cisa]]

## Concepts

[[secure-development-lifecycle]], [[secure-coding]], [[dependency-management]], [[threat-modeling]], [[vulnerability-management]], [[software-supply-chain-security]], [[formal-verification]]

## Notable claims & data

- The table maps each task to references: BSIMM, OWASP ASVS, OWASP SAMM, SP 800-53, SP 800-161, SP 800-181, and others. A concept page on the SDLC can cite these mappings.
- PW.5.1 Example 11 is a standards-body mention of formal methods and provers. It says "where appropriate" and does not require them.

## Connections

- [[nist-sp-800-218a-secure-software-development-practices]] extends SSDF v1.1 for AI model development.
- [[gov-software-security-code-practice]] says it reflects the SSDF and the EU Cyber Resilience Act.
- [[openssf-concise-guide-developing-more-secure-software]] and [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] cover the same ground at a more concrete level.
