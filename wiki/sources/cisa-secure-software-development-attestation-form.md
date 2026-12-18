---
title: Secure Software Development Attestation Form (CISA)
type: source
created: 2026-12-16
updated: 2026-12-16
author: CISA
date: 2024-05-14
source_url: https://www.cisa.gov/resources-tools/resources/secure-software-development-attestation-form
source_path: raw/cisa-secure-software-development-attestation-form.md
source_id: S024
publisher: CISA
evidence: standard
edition: Form Version 1.0 (revision 2024-05-14); OMB control 1670-0052, expires 2027-03-31
tags: [attestation, ssdf, omb-m-22-18, federal-procurement, cisa]
---

# Secure Software Development Attestation Form (CISA)

> The US government common form in which a software producer attests that it follows four groups of SSDF-derived practices before agencies use its software.

## Summary

The form implements Executive Order 14028 and OMB M-22-18 (as amended by M-23-16). A software producer attests that it "presently makes consistent use of" four groups of practices: secure development and build environments, trusted source code supply chains, provenance, and automated vulnerability checks with a disclosure program. A CEO or designee signs. The producer can instead attach a 3PAO assessment.

The landing page now cites a newer OMB memo, M-26-05. Under it, agencies "may choose" to use the form. So the form's use is optional for an agency, even though the PDF text still describes the M-22-18 rule. The form covers only code that the producer wrote. It excludes third-party open source and proprietary components inside the product.

## Key points

- An attestation is needed for software developed after 2022-09-14, for software changed by a major version after that date, and for continuously delivered software such as SaaS.
- Practice group 1 (environments): separate and protect environments; log, monitor, and audit trust relationships; enforce MFA and conditional access; document and reduce risky tools; encrypt sensitive data such as credentials; apply defensive monitoring and incident response.
- Group 2: automated tools or equivalent processes for internal code and third-party components, and for related vulnerabilities.
- Group 3: provenance of internal and third-party code to the greatest extent feasible.
- Group 4: automated vulnerability checks on an ongoing basis and before every release; a policy to fix findings before release; a vulnerability disclosure program.
- An attestation binds future versions of the named product until the producer tells agencies that practices no longer conform.
- A false statement may violate 18 U.S.C. 1001.
- The appendix maps each item to SSDF tasks (PO.5.1, PW.4.1, RV.1.1, and others).

## Practical takeaways

- If you sell software to US federal agencies, ask the buyer whether it still asks for this form. Check M-26-05 and the contract.
- Even without a federal buyer, use the four groups as an internal checklist for a software company of 20 to 200 people.
- Turn on MFA and conditional access for your source host, CI system, and artifact registry.
- Keep build environments separate from developer machines and from each other. Log who and what can sign in to them.
- Run automated vulnerability checks (SAST, dependency scanning) on every change and before every release. Keep the run records.
- Publish a vulnerability disclosure policy and a contact address. Reply within the timeline that you state.
- Keep a record of where each component came from (an SBOM and build provenance), to meet group 3.
- Ask a lawyer before anyone signs: a false statement can be a federal crime.

## Entities

[[cisa]], [[nist-ssdf]], [[nist]]

## Concepts

[[secure-development-lifecycle]], [[sbom]], [[software-supply-chain-security]], [[signing-and-provenance]], [[coordinated-vulnerability-disclosure]], [[repository-access-control]]

## Notable claims & data

- Section III has four numbered practice groups, with six lettered parts in group 1.
- The OMB burden estimate is 3 hours 20 minutes per response.
- The landing page cites OMB M-26-05 and says agencies "may choose" to use the form.

## Connections

- [[ncsc-guidelines-secure-ai-system-development]] cites NIST SSDF and CISA secure-by-design work, the same family of guidance.
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]] describes a vendor SDL that maps to the same practices.
