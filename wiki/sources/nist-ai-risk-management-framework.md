---
title: AI Risk Management Framework (NIST project page)
type: source
created: 2026-12-16
updated: 2026-12-16
author: NIST
date: 2026-12-09
source_url: https://www.nist.gov/itl/ai-risk-management-framework
source_path: raw/nist-ai-risk-management-framework.md
source_id: S197
publisher: NIST
evidence: standard
edition: AI RMF 1.0 (2023) and the 2.0 initial public draft, NIST SP 2400-101 (2026-12-09)
tags: [nist, risk-management, ai-rmf, govern-map-measure-manage]
---

# AI Risk Management Framework (NIST project page)

> NIST's page for the AI RMF 1.0 and its 2026-12-09 draft 2.0, which keeps four functions (Govern, Map, Measure, Manage) and adds notes on agentic systems.

## Summary

The page announces that on 2026-12-09 NIST released the initial public draft of version 2.0 (NIST SP 2400-101), with comments due 2027-02-08. Version 1.0 (NIST AI 100-1) dates from early 2023. The framework is voluntary. It has two parts: foundations (risk framing, lifecycle and roles, trustworthy characteristics) and a Core of four functions: GOVERN, MAP, MEASURE, MANAGE. The draft's security characteristic names NIST CSF 2.0, NIST AI 100-2e2025, and NIST SP 800-218A as related guidance, and says agentic systems may use scope limits, logging, and least privilege. Wording note: the fetched documents say "Super Intelligence" and "SI" where the 2023 text said "AI". The draft attributes this to a 2026-09-29 Executive Order. This capture keeps the source's wording. This is government guidance, so the label is `standard`. The draft may change before the final version.

## Key points

- Draft 2.0 dated 2026-12-09; comments close 2027-02-08. Expected final revision of Playbook, Roadmap, and Crosswalk.
- Eight trustworthiness characteristics, including "secure and resilient" and "accountable and transparent".
- GOVERN subcategories include 1.6 (inventory of systems) and 1.7 (decommissioning processes).
- Risk is magnitude of harm times likelihood; residual risk should be documented.
- The draft states it was written with help from Google Gemini and reviewed by the authors.
- Backward compatible with AI RMF 1.0 mappings and profiles.

## Practical takeaways

- Keep a written inventory of AI systems and agents in use, with an owner for each (GOVERN 1.6).
- Write down risk tolerance and operating context for each AI feature before you launch it (MAP 1.1, 1.5).
- Plan the shutdown of each AI system: how you turn it off and remove data (GOVERN 1.7).
- Give agents scope limits, logging, and least-privilege identities, as the draft's 3.3 suggests.
- Watch the final 2.0 text. Do not build compliance mappings on the draft.

## Entities

[[nist]]

## Concepts

[[secure-development-lifecycle]], [[threat-modeling]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[agent-monitoring-and-audit-logging]]

## Notable claims & data

- Draft released 2026-12-09; comment deadline 2027-02-08; webinar 2026-12-15.
- Related NIST documents named: Cybersecurity Framework 2.0, AI 100-2e2025, SP 800-218A.

## Connections

[[gov-code-practice-cyber-security-ai]] gives the UK counterpart. [[openai-s-frontier-governance-framework]] says it draws on this framework (AI RMF).
