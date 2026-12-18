---
title: MITRE CWE Top 25 Most Dangerous Software Weaknesses (2026)
type: entity
subtype: dataset
created: 2026-12-16
updated: 2026-12-16
tags: [cwe, mitre, weaknesses, kev, epss]
---

# MITRE CWE Top 25 Most Dangerous Software Weaknesses (2026)

> MITRE's yearly ranking of the 25 weakness types behind the most dangerous real vulnerabilities.

## Overview

The 2026 list uses 81,550 CVE Records published 2025-10-01 to 2026-09-30. The 2025 list used 39,080. The main page was last updated on 2026-12-15 ([[mitre-2026-cwe-top-25-key-insights]], [[mitre-2026-cwe-top-25-most-dangerous-software]]). Evidence label: `standard`.

## Key facts

- Scoring joins frequency and severity with exploitation evidence. The KEV count and the average EPSS score get equal weight. The EPSS snapshot is 2026-12-01 ([[mitre-2026-cwe-top-25-key-insights]]).
- Top five: CWE-79 (score 44.24), CWE-78 (44.19), CWE-89 (39.93), CWE-306 (39.09), CWE-284 (38.28) ([[mitre-2026-cwe-top-25-key-insights]]).
- CWE-78 has the most KEV entries (16). CWE-94 has 14. CWE-306 has 13 ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- CWE-306 rose from 21 to 4. CWE-693 rose from 88 to 23. CWE-352 fell from third to 44th ([[mitre-2026-cwe-top-25-key-insights]], [[mitre-2026-cwe-top-25-most-dangerous-software]]).
- Five memory-safety weaknesses remain: CWE-416 (9), CWE-787 (12), CWE-122 (16), CWE-121 (19), CWE-125 (20) ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- Mapping quality fell. "Discouraged" CWEs made 19.36% of Top 25 mappings, against 5.42% in 2025 ([[mitre-2026-cwe-top-25-key-insights]]).
- MITRE warns that year-to-year frequency changes probably carry little information because the dataset doubled ([[mitre-2026-cwe-top-25-key-insights]]).
- MITRE says Pillar CWEs such as CWE-284 are rarely useful for root-cause mapping ([[mitre-2026-cwe-top-25-key-insights]]).
- Research uses the older list: the 2021 Copilot study built 89 scenarios mostly from the 2021 Top 25 and found about 40% of 1,689 programs vulnerable ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]).

## Relationships

- Published by [[mitre]]. Uses [[cisa]] KEV data.
- OWASP groups many of the same CWEs into categories ([[owasp-top-10]], [[owasp-top-10-2025]]).
- Concept pages: [[secure-coding]], [[vulnerability-management]], [[static-analysis]], [[memory-safety]].
- The OpenSSF guide for AI code assistants lists it among the standards to repeat in assistant instructions ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).

## Appears in

- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[mitre-2026-cwe-top-25-key-insights]]
- [[mitre-capec-common-attack-pattern-enumeration-classification]]
- [[owasp-top-10-2025]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]]
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-model-context-protocol-first-glance-studying-security]]

## Contradictions / open questions

- Older capture pages cite earlier CWE "Stubborn Weaknesses" ranks. These ranks do not compare with the 2026 list ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- The main list page did not include the methodology tab. The method comes from the key insights page ([[mitre-2026-cwe-top-25-most-dangerous-software]], [[mitre-2026-cwe-top-25-key-insights]]).
