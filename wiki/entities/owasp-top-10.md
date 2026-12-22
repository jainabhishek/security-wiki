---
title: OWASP Top 10:2025
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [owasp, top-10, web-security, awareness]
---

# OWASP Top 10:2025

> The 2025 edition of the OWASP awareness list of the ten most critical web application security risks.

## Overview

The Top 10:2025 is the eighth edition. It ranks ten risk categories, and each category groups several CWEs. OWASP built the ranking from testing data on more than 2.8 million applications plus a community survey ([[owasp-top-10-2025]]). Evidence label: `standard`, as an awareness list.

## Key facts

- List: A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging & Alerting Failures, A10 Mishandling of Exceptional Conditions ([[owasp-top-10-2025]]).
- Two new categories: A03 and A10. SSRF now sits inside A01 ([[owasp-top-10-2025]]).
- A01 has 40 CWEs, 1,839,701 occurrences, and 32,654 CVEs. A05 has 37 CWEs and the most CVEs (62,445) ([[owasp-top-10-2025]]).
- A03 has only 6 CWEs and 11 CVEs but the highest average exploit (8.17) and impact (5.23) scores. Its examples are SolarWinds 2019, the 2025 Bybit theft, and the 2025 Shai-Hulud npm worm ([[owasp-top-10-2025]]).
- A count method: an application counts once per CWE. 248 CWEs sit in the 10 categories ([[owasp-top-10-2025]]).
- OWASP did not use CVSS v4 for exploit and impact scores ([[owasp-top-10-2025]]).
- Prompt injection for LLMs is outside this list. See the LLM list ([[owasp-top-10-2025]], [[owasp-top-10-llm-applications-2026]]).

## Relationships

- Maintained by [[owasp]].
- Groups many weaknesses that [[cwe-top-25]] ranks one by one ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- Testable requirements for each risk live in [[owasp-asvs]] ([[owasp-application-security-verification-standard-5-0]]).
- Concept pages: [[secure-coding]], [[software-supply-chain-security]], [[dependency-management]], [[ci-cd-security]], [[threat-modeling]].
- AI-specific lists: [[owasp-llm-top-10]], [[owasp-agentic-top-10]].

## Appears in

- [[owasp-top-10-2025]]
- [[owasp-application-security-verification-standard-5-0]]
- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-vulnerable-dependency-management-cheat-sheet]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]

## Contradictions / open questions

- The OWASP pages disagree with themselves. The introduction gives A03 5 CWEs, A05 38 CWEs, and A01 average incidence 3.73%. The category pages give 6, 37, and 3.74%. The A03 text gives 5.19, and its table gives 5.72% ([[owasp-top-10-2025]]). This page uses the category pages.
- The source page gives the release date as 2025-11, but the OWASP page shows no release date. Treat the month as unconfirmed ([[owasp-top-10-2025]]).
- Older source pages cite earlier CWE rankings. Their ranks do not compare with the 2026 CWE Top 25 or with OWASP categories ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
