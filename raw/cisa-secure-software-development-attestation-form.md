# Secure Software Development Attestation Form — CISA (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/secure-software-development-attestation-form
> Publisher: CISA (with OMB Control # 1670-0052) · Date: form revision 2024-05-14 (page lists "Revision Date May 14, 2024")
> Pages read: the landing page above, and the form PDF https://www.cisa.gov/sites/default/files/2024-04/Self_Attestation_Common_Form_FINAL_508c.pdf (10 pages, all read; Form Version 1.0, OMB expiration 2027-03-31).
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Landing page

- The form is based on NIST SP 800-218 (SSDF) Version 1.1. It takes selected SSDF practices to help agencies and producers protect the software supply chain.
- The landing page now cites OMB Memorandum M-26-05, "Adopting a Risk-Based Approach to Software and Hardware Security". Under it, agencies must keep a complete inventory of software and hardware and set assurance policies tied to their risk assessments. Agencies "may choose" to use the government-wide resources created under M-22-18, including this form. They may also add contract terms that require a current SBOM on request.
- Files: Self Attestation Common Form (PDF, 269.42 KB, English); Spanish translation (PDF, 263.17 KB).

## Form instructions (PDF pages 1-4)

- Legal basis listed: 44 U.S.C. 3554, Executive Order 14028, OMB M-22-18 as amended by M-23-16. Purpose: give the government assurance that software that agencies use is securely developed. A willfully false statement may violate 18 U.S.C. 1001.
- M-22-18 (issued 2022-09-14; updated 2023-06-09 by M-23-16) lets an agency use covered software only if the producer first attests to specified SSDF-derived practices.
- Software needs a self-attestation if any one holds: developed after 2022-09-14; developed before but changed by a major version after that date (example: 2.5 to 3.0); or the producer delivers continuous changes (SaaS, or CI/CD products).
- Out of scope: software built by federal agencies; open source an agency obtains freely and directly; third-party open source and proprietary components inside the end product; software freely obtained and public. Producers who use third-party components still attest to specific steps to lower the risk of those components.
- Submission: the online form at softwaresecurity.cisa.gov, or a PDF named `[Producer]_[Product]_[Version]_[AttestationDate]` (example `Acme_SecuritySuite_4.6.2.1_20230124`) emailed to the agency.
- The CEO or a designee with authority to bind the company must sign. The producer may instead attach a third-party assessment by a FedRAMP-certified (or agency-approved) Third Party Assessor Organization (3PAO) that uses NIST guidance covering all elements of the form. Then no signature is needed. The agency must not post the assessment publicly.
- If an attestation is missing, an agency may still use the software when the producer names the practices it cannot attest to, documents mitigations, and gives a plan of action and milestones (POA&M). The agency must request an extension or waiver from OMB.

## The attestation (Section III, practices the producer "presently makes consistent use of")

1. The software is developed and built in secure environments. At a minimum: (a) separate and protect each environment for development and build; (b) regularly log, monitor, and audit trust relationships used for authorization and access, both to the environments and among components inside each; (c) enforce multi-factor authentication and conditional access across the relevant environments; (d) document, and minimize the use of, software products that create undue risk in those environments; (e) encrypt sensitive data such as credentials to the extent practicable, based on risk; (f) apply defensive practices, including continuous monitoring of operations and alerts and response to suspected or confirmed incidents.
2. A good-faith effort to maintain trusted source code supply chains, with automated tools or equivalent processes that address the security of internal code and third-party components and manage related vulnerabilities.
3. Provenance for internal code and third-party components kept to the greatest extent feasible.
4. Automated tools or equivalent processes check for vulnerabilities: (a) ongoing and before each product, version, or update release; (b) a policy or process to address discovered vulnerabilities before release; (c) a vulnerability disclosure program that accepts, reviews, and addresses reports in a timely way under its stated timelines.

- The producer also attests it will tell each agency that received the form if it stops using these practices. A footnote says an attestation binds future versions of the named product until the producer tells agencies the practices no longer conform.
- Form scope: the attestation covers code the producer developed.
- Burden statement: 3 hours 20 minutes per response (OMB 1670-0052).

## Appendix: mapping to E.O. 14028 section 4(e) and SSDF

- 1a, 1b, 1d map to PO.5.1; 1c to PO.5.1 and PO.5.2; 1e to PO.5.2; 1f to PO.3.2, PO.3.3, PO.5.1, PO.5.2.
- 2 maps to E.O. 4e(iii): PO.1.1, PO.3.1, PO.3.2, PO.5.1, PO.5.2, PS.1.1, PS.2.1, PS.3.1, PW.4.1, PW.4.4, PW.7.1, PW.8.1, RV.1.1.
- 3 maps to E.O. 4e(vi): PO.1.3, PO.3.2, PO.5.1, PO.5.2, PS.3.1, PS.3.2, PW.4.1, PW.4.4, RV.1.1, RV.1.2.
- 4 maps to E.O. 4e(iv): PO.4.1, PO.4.2, PS.1.1, PW.2.1, PW.4.4, PW.5.1, PW.6.1, PW.6.2, PW.7.1, PW.7.2, PW.8.2, PW.9.1, PW.9.2, RV.1.1, RV.1.2, RV.1.3, RV.2.1, RV.2.2, RV.3.3.
