---
title: MITRE ATLAS
type: source
created: 2026-12-16
updated: 2026-12-16
author: MITRE
date: unknown
source_url: https://atlas.mitre.org/
source_path: raw/mitre-atlas.md
source_id: S196
publisher: MITRE
evidence: standard
edition: Data release 2026.11 (format 6.2.0)
tags: [mitre-atlas, threat-model, ai-attacks, knowledge-base]
---

# MITRE ATLAS

> MITRE's public knowledge base of adversary tactics, techniques, and case studies against AI systems, distributed as monthly YAML releases.

## Summary

ATLAS (Adversarial Threat Landscape for AI Systems) catalogs how attackers target AI systems. The website is a JavaScript application, and the fetch returned only its title. This capture rests on the README of the official `atlas-data` repository and on counts from the 2026.11 YAML file. That release (format 6.2.0) holds 16 tactics, 137 techniques, 98 sub-techniques, 44 mitigations, 85 case studies, 50 entities, and 39 software objects (counted by script from the file). Each technique has a platform and a maturity: `Feasible`, `Demonstrated`, or `Realized`. The label is `standard`: MITRE publishes it as a reference knowledge base. It is not a formal standard.

## Key points

- Monthly content releases (YYYY.MM.N) with a separate semantic format version.
- Techniques carry `platforms`: `Predictive AI`, `Generative AI`, `Agentic AI`, `Cyber`, `Hardware`.
- Mitigation categories: `Policy`, `Technical - AI`, `Technical - Cyber`. Each links to the techniques it mitigates.
- Case studies are `Incident`, `Exercise`, or `Research`. Incidents need techniques at `Realized` maturity.
- IDs: `AML.T####` for techniques, `AML.M####` for mitigations, `AML.CS####` for case studies.
- Data and tools are open: STIX 2.1 Attack Flow, Navigator layers, and Excel exports.

## Practical takeaways

- Use ATLAS technique IDs as the labels in your AI threat model and incident reports, as you would use MITRE ATT&CK IDs.
- Pull `dist/v6/ATLAS-latest.yaml` in CI or a notebook to list techniques for the `Agentic AI` platform. Map each to a mitigation your team owns.
- Use `Incident` case studies to prioritize: they record real-world use.
- Pin the content version (for example 2026.11) in your docs so readers know which release you used.

## Entities

[[mitre]], [[mitre-atlas]]

## Concepts

[[threat-modeling]], [[ai-red-teaming]], [[llm-application-security]], [[agent-configuration-attacks]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- 2026.11 counts: 16 tactics, 137 techniques, 98 sub-techniques, 44 mitigations, 85 case studies, 50 entities, 39 software objects (script count by this capture; not stated by MITRE in text).

## Connections

[[gov-code-practice-cyber-security-ai]] cites MITRE material for its AI threat guidance. [[nist-ai-risk-management-framework]] gives the risk-management side.
