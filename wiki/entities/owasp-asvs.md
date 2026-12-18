---
title: OWASP Application Security Verification Standard (ASVS) 5.0
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [owasp, asvs, requirements, verification, appsec]
---

# OWASP Application Security Verification Standard (ASVS) 5.0

> A list of 345 testable security requirements for web applications and services, in 17 chapters and 3 levels.

## Overview

ASVS 5.0.0 was published on 2025-05-30. Each requirement states a security outcome with a pass or fail test ([[owasp-application-security-verification-standard-5-0]]). Evidence label: `standard`.

## Key facts

- Counts: 345 requirements in 17 chapters (V1 to V17) and 80 sections. Level 1 has 70, Level 2 has 183, Level 3 has 92. The counts come from the capture's parse of the tables. The standard's own text confirms 345 and 70 ([[owasp-application-security-verification-standard-5-0]]).
- Against 4.0.3: 286 requirements became 345, and only 11 are unchanged. V10 (OAuth and OIDC) and V17 (WebRTC) are new. CWE and NIST SP 800-63 mappings were dropped ([[owasp-application-security-verification-standard-5-0]]).
- Level 1 examples: parameterized queries (1.2.4), authorization at a trusted service layer (8.3.1), only TLS 1.2 and 1.3 (12.1.1). MFA is Level 2 (6.3.3). Secret rotation is Level 3 ([[owasp-application-security-verification-standard-5-0]]).
- 15.1.1 (L1) asks for documented fix time frames for vulnerable third-party components. 15.1.2 (L2) asks for an SBOM-style inventory ([[owasp-application-security-verification-standard-5-0]]).
- Cite as `v5.0.0-<chapter>.<section>.<requirement>`, for example `v5.0.0-1.2.5` ([[owasp-application-security-verification-standard-5-0]]).
- OWASP does not certify software or verifiers. The ASVS excludes the CI/CD pipeline, hosting, and operations ([[owasp-application-security-verification-standard-5-0]]).
- The standard says Level 1 may suit an early-stage startup that holds limited sensitive data ([[owasp-application-security-verification-standard-5-0]]).

## Relationships

- Maintained by [[owasp]]. Gives testable requirements for the risks in [[owasp-top-10]] ([[owasp-top-10-2025]]).
- The SSDF v1.2 draft table cites ASVS in its reference column ([[nist-sp-800-218-rev-1-ssdf-version]], [[nist-ssdf]]).
- Concept pages: [[secure-coding]], [[secure-development-lifecycle]], [[secrets-management]], [[dependency-management]], [[sbom]].
- The OpenSSF guide for AI code assistants points to it as input for rules ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).

## Appears in

- [[owasp-application-security-verification-standard-5-0]]
- [[owasp-top-10-2025]]
- [[owasp-top-10-llm-applications-2026]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[owasp-vulnerable-dependency-management-cheat-sheet]]

## Contradictions / open questions

- The standard says 286 requirements in v4.0.3 in one place and 278 in another. Neither is a claim about 5.0 ([[owasp-application-security-verification-standard-5-0]]).
- Printed page number = PDF page minus 2 in the 120-page PDF ([[owasp-application-security-verification-standard-5-0]]).
