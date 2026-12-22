---
title: Threat Modeling Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series
date: living
source_url: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
source_path: raw/owasp-threat-modeling-cheat-sheet.md
source_id: S041
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living page, read 2026-12-16
tags: [owasp, threat-modeling, stride, data-flow-diagram]
---

# Threat Modeling Cheat Sheet

> OWASP's short guide to threat modeling in four steps, built on the Threat Modeling Manifesto's four questions and the STRIDE method.

## Summary

The sheet says a threat model is a repeatable process that models a system, finds threats, and picks responses. The team should build it at design time and keep it current. The four steps are: model the system (usually a data flow diagram), identify threats (STRIDE as the example), choose a response for each, and review. It also gives a table for choosing between STRIDE, attack trees, abuse cases, LINDDUN, PASTA, OCTAVE, and VAST.

## Key points

- Four questions: What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?
- STRIDE categories and the property each violates: Spoofing (authentication), Tampering (integrity), Repudiation (accounting), Information Disclosure (confidentiality), Denial of Service (availability), Elevation of Privileges (authorization).
- Four responses to a threat: mitigate, eliminate, transfer, accept. Transfer does not reduce likelihood or harm.
- Cloud systems need adaptation for shared responsibility, IAM, managed services, and ephemeral infrastructure.
- Review involves all stakeholders, and mitigations must be testable.
- The sheet cites NIST SP 800-218 practice PW.1.2 for keeping decisions current.

## Practical takeaways

- Draw a data flow diagram with trust boundaries for each new service or major feature before coding.
- Walk each element with the six STRIDE prompts. Record each threat with a response (mitigate, eliminate, transfer, or accept) and an owner.
- Turn each mitigation into a ticket or test. Store the model in the repository so reviews update it.
- Invite one security-aware person to each session. Re-run the model when a trust boundary changes.
- For AI agents or LLM features, add attack trees or abuse cases for misuse of valid workflows.

## Entities

[[owasp]], [[nist-ssdf]]

## Concepts

[[threat-modeling]], [[secure-development-lifecycle]], [[secure-by-design]]

## Notable claims & data

- The sheet states there is no universally accepted threat modeling standard.

## Connections

Cites NIST SP 800-218 ([[nist-secure-software-development-framework]]). Pairs with the attack catalog [[mitre-capec-common-attack-pattern-enumeration-classification]].
