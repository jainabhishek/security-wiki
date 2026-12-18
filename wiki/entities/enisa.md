---
title: ENISA
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [eu, government, cra, vulnerability-reporting]
---

# ENISA

> The European Union Agency for Cybersecurity. It runs the Cyber Resilience Act reporting platform and publishes EU guidance on frontier AI and cyber defense.

## Overview

ENISA publishes government guidance, not binding rules ([[enisa-s-view-cybersecurity-frontier-ai-era]]). Two of its documents matter to a software company that sells in the EU. One is a July 2026 note on frontier AI. The other is the launch of the Single Reporting Platform for the Cyber Resilience Act (CRA). Both carry the label `standard` in this wiki.

## Key facts

- ENISA says frontier AI models compress the vulnerability lifecycle. It expects open-weight models to reach similar capability within 9 to 12 months ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- The note lists seven structural challenges. They include a verification bottleneck, n-day weaponisation from patch diffs, a need for a stronger secure SDLC, and AI-written reports that overload open-source maintainers ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- ENISA cites industry figures, not its own measurements: attackers weaponise new bugs within 15 minutes of disclosure, and the median time from initial access to exfiltration is 72 minutes ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- It says curl shut down its CVD programme in January 2026 ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- It says triage and remediation, not discovery, are the bottleneck. It advises ranking with EPSS and VEX ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- It proposes EU-wide benchmarks for security evaluation of advanced AI models ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- ENISA launched the CRA Single Reporting Platform on 2026-09-11, the day manufacturer reporting duties began ([[enisa-cra-single-reporting-platform-launched]]).
- A manufacturer files one notification. The coordinating national CSIRT passes it to other Member States, and ENISA gets a copy ([[enisa-cra-single-reporting-platform-launched]]).
- The main CRA requirements and the open-source steward duty (Article 24(3)) apply from 2027-12-11 ([[enisa-cra-single-reporting-platform-launched]]).
- The launch notice gives no report deadlines. Read the CRA text for those ([[enisa-cra-single-reporting-platform-launched]]).
- OpenAI names ENISA among the governments in its Trusted Access for Cyber work ([[openai-daybreak-tools-securing-every-organization-world]]).

## Relationships

- Concepts: [[coordinated-vulnerability-disclosure]], [[incident-response]], [[vulnerability-management]], [[sbom]], [[ai-vulnerability-discovery]].
- Peers: [[ncsc-uk]], [[cisa]], [[nist]].
- The EU AI Act duties it cites apply to models with systemic risk ([[enisa-s-view-cybersecurity-frontier-ai-era]]).

## Appears in

- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[enisa-cra-single-reporting-platform-launched]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[etsi-en-304-223-v2-1-1]]

## Contradictions / open questions

- The 15-minute and 72-minute figures come from industry blogs that ENISA cites. This wiki has not checked them.
- Few source pages link to this page. The coverage here rests on two ENISA documents.
