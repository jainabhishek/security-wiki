---
title: MITRE
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [standards, cwe, atlas, capec, weakness-taxonomy]
---

# MITRE

> A non-profit that maintains CWE (software weaknesses), CAPEC (attack patterns), ATT&CK, and ATLAS (attacks on AI systems).

## Overview

MITRE publishes the shared vocabularies that other sources use to name bugs and attacks. A CVE record usually maps to a CWE. A threat model can map to CAPEC. An AI attack can map to ATLAS. All four are labelled `standard` in this wiki.

## Key facts

- The 2026 CWE Top 25 ranks CWE-79 (cross-site scripting) first with score 44.24 and 7,945 CVEs. CWE-78 (OS command injection) is second at 44.19. CWE-89 (SQL injection) is third at 39.93 ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- CWE-78 has the most Known Exploited Vulnerabilities entries (16). CWE-94 has 14. CWE-306 has 13 ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- New entries include CWE-287 (#14), CWE-288 (#17), CWE-269 (#18), CWE-693 (#23), and CWE-98 (#25) ([[mitre-2026-cwe-top-25-key-insights]]).
- Five memory-safety weaknesses remain in the list. CWE-787 fell from rank 5 to 12 ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- Mapping quality fell. "Discouraged" CWEs made 19.36% of Top 25 mappings, up from 5.42% in 2025 ([[mitre-2026-cwe-top-25-key-insights]]).
- MITRE warns that year-to-year rank changes are probably not informative, because the dataset doubled ([[mitre-2026-cwe-top-25-key-insights]]).
- ATLAS release 2026.11 (data format 6.2.0) holds 16 tactics, 137 techniques, 98 sub-techniques, 44 mitigations, and 85 case studies. The capture agent counted these from the YAML file ([[mitre-atlas]]).
- CAPEC lists 559 attack patterns in List Version 3.9. The page was last reviewed 2023-07-06 ([[mitre-capec-common-attack-pattern-enumeration-classification]]).
- CAPEC links to CWE (weakness) and CVE (instance), and sits next to ATT&CK ([[mitre-capec-common-attack-pattern-enumeration-classification]]).
- Anthropic maps AI-enabled threat activity to ATT&CK with an LLM-based Navigator ([[anthropic-mapping-ai-enabled-cyber-threats]]).

## Relationships

- Page entities: [[cwe-top-25]], [[mitre-atlas]].
- Concepts: [[threat-modeling]], [[secure-coding]], [[vulnerability-management]], [[memory-safety]], [[prompt-injection]].
- Related standards: [[owasp-top-10]], [[owasp-llm-top-10]], [[nist]].

## Appears in

- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[mitre-2026-cwe-top-25-key-insights]]
- [[mitre-atlas]]
- [[mitre-capec-common-attack-pattern-enumeration-classification]]
- [[anthropic-mapping-ai-enabled-cyber-threats]]
- [[first-exploit-prediction-scoring-system]]

## Contradictions / open questions

- The CWE Top 25 and the OWASP Top 10 use different units and cannot be compared by rank ([[mitre-2026-cwe-top-25-most-dangerous-software]], [[owasp-top-10-2025]]).
- ATLAS counts come from a script run by the capture agent, not from a MITRE statement ([[mitre-atlas]]).
- CAPEC data is from 2023. Newer patterns may exist.
