---
title: OWASP Application Security Verification Standard (ASVS) 5.0.0
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP ASVS project (leads Elar Lang, Josh C Grossman, Jim Manico, Daniel Cuthbert)
date: 2025-05-30
source_url: https://owasp.org/www-project-application-security-verification-standard/
source_path: raw/owasp-application-security-verification-standard-5-0.md
source_id: S006
publisher: OWASP
evidence: standard
edition: ASVS 5.0.0
status:
tags: [owasp, asvs, requirements, verification-levels, appsec]
---

# OWASP Application Security Verification Standard (ASVS) 5.0.0

> A list of about 350 testable security requirements for web applications and services, in 17 chapters and 3 levels.

## Summary

ASVS 5.0.0 was published on 2025-05-30. It has 345 requirements in 17 chapters (V1 to V17) and 80 sections. Each requirement states a security outcome that you check with a pass or fail result. 70 requirements are Level 1 (20%), 183 are Level 2, and 92 are Level 3. Version 5 asks organizations to document some security decisions, then to check the code against the document. This page rests on the front matter, the guidance on use and assessment, the changes from v4.x, every requirement table in all 17 chapters, and Appendix D. The glossary and Appendices B, C, and E were not read.

## Key points

- Counts per chapter (L1 / L2 / L3): V1 8/19/3, V2 4/7/2, V3 8/11/12, V4 2/8/6, V5 4/5/4, V6 13/22/12, V7 6/12/1, V8 4/3/6, V9 4/3/0, V10 5/24/7, V11 3/11/10, V12 3/6/3, V13 1/12/8, V14 2/7/4, V15 3/10/8, V16 0/16/1, V17 0/7/5.
- Chapters: V1 Encoding and Sanitization, V2 Validation and Business Logic, V3 Web Frontend Security, V4 API and Web Service, V5 File Handling, V6 Authentication, V7 Session Management, V8 Authorization, V9 Self-contained Tokens, V10 OAuth and OIDC, V11 Cryptography, V12 Secure Communication, V13 Configuration, V14 Data Protection, V15 Secure Coding and Architecture, V16 Security Logging and Error Handling, V17 WebRTC.
- Level 1 (the first layer of defense) includes: parameterized queries (1.2.4), OS command injection protection (1.2.5), XXE-safe parsers (1.5.1), cookie `Secure` and name prefixes (3.3.1), HSTS with a max age of at least 1 year (3.4.1), no default accounts (6.3.2), a password length of at least 8 with 15 strongly recommended (6.2.1), passwords checked against the top 3,000 list (6.2.4), no composition rules (6.2.5), a new session token on login (7.2.4), sessions ended when an account is disabled (7.4.2), authorization at a trusted service layer (8.3.1), object-level access checks (8.2.2), signed and allowlisted token algorithms (9.1.1, 9.1.2), exact redirect URI matching (10.4.1), only TLS 1.2 and 1.3 (12.1.1), and no `.git` folder in deployments (13.4.1).
- Multi-factor authentication is Level 2 (6.3.3). At Level 3 one factor must resist phishing, such as a FIDO key. Checking passwords against a breached-password set is Level 2 (6.2.12). Password rotation is not required (6.2.10).
- Secrets management with a key vault is Level 2 (13.3.1). Secret rotation, documented (13.1.4) and enforced (13.3.4), is Level 3.
- 15.1.1 (L1): document risk-based time frames to fix vulnerable third-party components. 15.2.1 (L1): no component beyond those time frames. 15.1.2 (L2): keep an SBOM-style inventory and take components from trusted, maintained repositories. 15.2.4 (L3): components and transitive dependencies come from the expected repository.
- Logging is almost all Level 2 (16 of 17 requirements in V16): log authentication, failed authorization, and control bypass attempts (16.3.1 to 16.3.3), encode logs (16.4.1), ship logs to a separate system (16.4.3), return generic error messages (16.5.1), and fail securely (16.5.3).
- Documentation requirements come first in a chapter. A matching requirement checks that the code follows the documented decision.
- A requirement must have a security impact and a pass or fail test. The standard has only "must" items.
- Cite as `v5.0.0-<chapter>.<section>.<requirement>`, for example `v5.0.0-1.2.5`. A major release (4.0.3 to 5.0.0) needs a full re-evaluation.
- Compared with 4.0.3: 286 requirements became 345. Only 11 are unchanged. Level 1 fell from 46% to 20% of the total. OAuth and OIDC (V10) and WebRTC (V17) are new chapters. CWE and NIST SP 800-63 mappings were dropped.
- OWASP does not certify vendors, verifiers, or software. The standard says that a tool run alone does not verify the requirements, and it discourages black-box testing.
- The standard says Level 1 may suit "an early-stage startup" that holds limited sensitive data, and Level 3 suits a bank.
- The ASVS excludes the CI/CD pipeline, hosting, and operations. It says to read the ASVS together with guidance for those.
- Appendix D lists processes removed from the ASVS (secure SDLC, threat modeling per design change, backdoor review, configuration drift detection) and refers to OWASP SAMM.

## Practical takeaways

- Start with Level 1 (70 requirements). Set Level 2 as the target for customer-facing products. Track pass or fail per requirement in a spreadsheet built from the CSV file at the ASVS GitHub release `v5.0.0`.
- Make a short internal fork that removes chapters you do not use (for example V17 WebRTC, or V10 OAuth if unused). Keep the original numbers.
- Write the documented decisions first: allowed upload types and sizes (5.1.1), authorization rules (8.1.1), input rules (2.1.1), session timeouts (7.1.1), the secret inventory and rotation schedule (13.1.4), and the list of external connections (13.1.1).
- Turn these into CI and review checks: parameterized queries (1.2.4), no `eval` (1.3.2), security headers HSTS, CSP, and `nosniff` (3.4.1 to 3.4.4), TLS 1.2 or higher (12.1.1), and no `.git` or debug mode in production (13.4.1, 13.4.2).
- Authentication settings to set now: MFA for all users or at least staff (6.3.3), breached-password check (6.2.12), no forced rotation (6.2.10), a new session token at login (7.2.4), and end all sessions when someone leaves (7.4.2).
- Set remediation time limits for vulnerable dependencies in a written policy (15.1.1) and keep an SBOM (15.1.2).
- Use a secrets vault, not environment files in repositories (13.3.1), and give services their own accounts or short-term tokens (13.2.1).
- Write ASVS-specific unit and integration tests for the requirements that tools cannot check: access control (8.2.x), business logic limits (2.3.x), and tenant separation (8.4.1).
- Cite requirements with the version prefix in tickets and test names (`v5.0.0-6.2.1`), so a later ASVS release does not change their meaning.
- Cover pipeline, hosting, and operations with other guidance: the ASVS scope excludes them.
- Do not claim "OWASP ASVS certified". OWASP does not certify. State the level and the scope that you verified.

## Entities

[[owasp]], [[owasp-asvs]], [[owasp-top-10]]

## Concepts

[[secure-coding]], [[secure-development-lifecycle]], [[secrets-management]], [[dependency-management]], [[sbom]], [[threat-modeling]]

## Notable claims & data

- The 20% / 50% / 30% split between levels is the standard's own approximate figure.
- Chapter page numbers are the printed page numbers in the 120-page PDF of 5.0.0 (PDF page = printed page + 2).
- The counts (345 total, 70 L1, 183 L2, 92 L3, and the per-chapter split) come from the capture's parse of the requirement tables. The standard's own text says 345 total and 70 at Level 1, and the parse matches both.
- The standard says 286 requirements in v4.0.3 in one place and 278 in another (in the Level 1 comparison). This page uses neither as a claim about 5.0.

## Connections

- [[owasp-top-10-2025]] names risks. The ASVS holds the testable requirements.
- [[nist-sp-800-218-rev-1-ssdf-version]] maps its tasks to ASVS chapters in its reference column.
- [[cisa-2026-minimum-elements-software-bill-materials]] defines the SBOM that 15.1.2 asks for.
