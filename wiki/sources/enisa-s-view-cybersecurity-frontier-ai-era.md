---
title: "ENISA's view on Cybersecurity in the Frontier AI Era"
type: source
created: 2026-12-16
updated: 2026-12-21
author: ENISA
date: 2026-07
source_url: https://www.enisa.europa.eu/sites/default/files/2026-07/ENISA%20view%20on%20cybersecurity%20in%20the%20frontier%20AI%20era_en_0.pdf
source_path: raw/enisa-s-view-cybersecurity-frontier-ai-era.md
source_id: S248
publisher: ENISA (European Union Agency for Cybersecurity)
evidence: standard
edition: July 2026, version 3 (TP-01-26-015-EN-N)
tags: [enisa, eu-policy, frontier-ai, vulnerability-management, cyber-resilience-act, nis2, ai-cyber-capability]
---

# ENISA's view on Cybersecurity in the Frontier AI Era

> A 16-page EU agency note that says frontier AI compresses the time from vulnerability discovery to exploitation, and sets recommendations for EU bodies, national authorities, and defenders.

## Summary

ENISA says frontier AI models shorten the whole vulnerability lifecycle. It expects open-weight models to reach similar capability within 9 to 12 months. The note lists seven structural challenges: the authority gap (change boards are too slow), cheaper discovery with growing disclosure volume, technical debt, a verification bottleneck, n-day weaponisation from patch diffs, a need for a stronger secure SDLC, and AI-written reports that overload open-source maintainers. It then gives recommendations at EU level, national level, and for defenders. It is government guidance, not a binding rule. Where it cites numbers, it cites industry blogs and reports, not its own measurements.

## Key points

- Time to weaponise: ENISA cites industry claims of 15 minutes after disclosure, and a median of 72 minutes from initial access to data exfiltration.
- One industry source told ENISA its CVE count went from about 80 (Q1 2025) to about 500 (Q1 2026) and then about 500 per day with frontier AI tools.
- curl shut down its CVD programme in January 2026. A bug bounty platform paused new Internet Bug Bounty submissions.
- Prioritise with EPSS and VEX. ENISA says triage and remediation, not discovery, are the bottleneck.
- A cited study says logs should have flagged the behavior in 75% of breaches, but signals were fragmented.
- Autonomous patching may be needed for critical services, with the risk of breaking updates weighed against breach risk.
- Defender targets: single-digit-minute mean time to detect and respond; 24-hour incident notifications.
- Product security: machine-processable security attestations and SBOM strategies support Cyber Resilience Act (CRA) compliance.
- EU AI Act Article 55 and the GPAI Code of Practice apply to models with systemic risk (applied since 2025-08-02, enforced from 2026-08-02, fines up to 3% of global annual turnover).
- ENISA proposes EU-wide benchmarks for security evaluation of advanced AI models.

## Practical takeaways

- Keep a current asset inventory and a list of unsupported components. ENISA quotes NCSC Ireland on this.
- Rank fixes with EPSS and VEX, and spend less effort on raw CVE counts.
- Define a fast path for emergency patches that skips the weekly change board. Write down who may approve it and the rollback plan.
- Test AI-written patches before you merge them: build, tests, and review. ENISA calls verification a bottleneck.
- Do not dismiss low-severity findings. ENISA says they can be chained.
- Assume breach: segment networks, and monitor for movement from a trusted update or a dependency.
- Reduce time to detect and respond with automation. Keep a human review step for incident decisions.
- If you sell products in the EU, plan for the CRA: SBOMs, vulnerability reporting through the Single Reporting Platform, and security attestations.
- If you run an open-source project, prepare a triage plan for AI-written reports, because maintainers are the weak point.
- Use AI-assisted threat modelling and code review early in the secure SDLC.

## Entities

[[nist-ssdf]], [[cisa]], [[ncsc-uk]], [[anthropic]]

Note: ENISA, CERT-EU, NCSC-NL, and the CCB are not in the page plan. See the proposed pages in the report.

## Concepts

[[vulnerability-management]], [[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[sbom]], [[secure-development-lifecycle]], [[threat-modeling]], [[incident-response]], [[coordinated-vulnerability-disclosure]], [[software-supply-chain-security]], [[secure-by-design]]

## Notable claims & data

- ENISA relies on third-party blogs and reports for its time-to-exploit numbers (15 minutes, 72 minutes) and for the "about 500 per day" CVE figure, which comes from one unnamed industry representative.
- The statement about open-weight models within 9 to 12 months is an expectation, with a blog post as its source.
- The note names no model in its own claims. It cites a blog post about "Mythos" only in URLs.
- The legal notice says the note holds ENISA's views and does not create an obligation.
- The note does not state the version of EPSS or VEX. It names EPSS as developed by FIRST.

## Connections

- Agrees with [[google-vulnerability-discovery-exploitation-trends-ai-era]] on faster n-day weaponisation and rising disclosure volume.
- Supports the firmware patch-delay point in [[anthropic-finding-fixing-18-year-old-vulnerability-server]].
- On open-source overload, agrees with [[anthropic-introducing-anthropic-cyber-mission]] (Akrites, Gold Eagle) and [[openai-patch-planet-daybreak-initiative-support-open-source]].
- Extends the "defense window" framing in [[openai-expanding-daybreak-as-cyber-defense-window-narrows]].
