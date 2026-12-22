---
title: CAPEC, Common Attack Pattern Enumeration and Classification
type: source
created: 2026-12-16
updated: 2026-12-16
author: MITRE
date: 2023-07 (last reviewed, per page)
source_url: https://capec.mitre.org/
source_path: raw/mitre-capec-common-attack-pattern-enumeration-classification.md
source_id: S039
publisher: MITRE
evidence: standard
edition: CAPEC List Version 3.9 (559 attack patterns)
tags: [mitre, capec, attack-patterns, threat-modeling]
---

# CAPEC, Common Attack Pattern Enumeration and Classification

> MITRE's public catalog of 559 attack patterns, organized by attack mechanism, that links attacker methods to the CWE weaknesses they exploit.

## Summary

CAPEC describes how attackers exploit weaknesses, as reusable patterns. Each pattern ties to a CWE weakness and usually gives an execution flow (explore, experiment, exploit) and mitigations. Patterns sit in a hierarchy of category, meta, standard, and detailed levels. The "Mechanisms of Attack" view has nine categories.

## Key points

- Home page counts 559 attack patterns in List Version 3.9. The page was last reviewed 2023-07-06.
- Nine mechanism categories: Collect and Analyze Information; Inject Unexpected Items; Engage in Deceptive Interactions; Manipulate Timing and State; Abuse Existing Functionality; Employ Probabilistic Techniques; Subvert Access Control; Manipulate Data Structures; Manipulate System Resources.
- Meta-level patterns suit architecture and design-level threat modeling.
- CAPEC links to CWE (weakness), CVE (instance), and sits next to ATT&CK (adversary tactics).

## Practical takeaways

- Use CAPEC entries as a prompt list in threat modeling: for each component, ask which patterns apply, then check the mitigations.
- Map your findings from SAST and pen tests to CWE, then to CAPEC, to write test cases that match real attack steps.

## Entities

[[mitre]], [[cwe-top-25]]

## Concepts

[[threat-modeling]], [[secure-coding]], [[vulnerability-management]]

## Notable claims & data

- 559 attack patterns; list version 3.9. The count may be stale; re-check the live catalog before citing.

## Connections

Used by threat modeling guides such as [[owasp-threat-modeling-cheat-sheet]].
