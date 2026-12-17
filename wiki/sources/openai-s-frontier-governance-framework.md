---
title: OpenAI's Frontier Governance Framework
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-05-28
source_url: https://openai.com/index/openai-frontier-governance-framework/
source_path: raw/openai-s-frontier-governance-framework.md
source_id: S272
publisher: OpenAI
evidence: vendor-claim
edition: Frontier Governance Framework (2026-05-28)
tags: [governance, cyber-risk-tiers, frontier-ai, compliance]
---

# OpenAI's Frontier Governance Framework

> OpenAI's public document that maps its safety and security practices to California's TFAIA and the EU AI Act Code of Practice, with a three-tier cyber offense scale.

## Summary

OpenAI publishes the Frontier Governance Framework (FGF) to show how it meets California's Transparency in Frontier AI Act (TFAIA) and the EU General-Purpose AI Code of Practice. The 22-page PDF describes how OpenAI identifies systemic risks, analyzes them, decides to accept residual risk, and responds to incidents. It defines tier scales for cyber offense, CBRN, harmful manipulation, and loss of control. It lists security controls for model weights. The manifest labels this source a "standard"; it is a company policy document, so the label is `vendor-claim`. Nobody outside OpenAI can check that the practices run as described.

## Key points

- Systemic risk means a foreseeable risk of severe harm, such as more than 50 fatalities or $1 billion in damage from one incident.
- Cyber offense tiers: Tier 1 (help equal to public resources; assists operations using known methods), Tier 2 (substantial uplift to small organizations; automates end-to-end operations or discovery and exploitation of operationally relevant vulnerabilities), Tier 3 (functional zero-day exploits in many hardened critical systems without human help, or novel end-to-end strategies from a high-level goal).
- OpenAI treats one-time capability tests as a lower bound. It treats a model as past a threshold when it cannot rule that out.
- Weight protection: encryption at rest and in transit, MFA, multi-party approval, logging, rate-limited and monitored interface access, sandboxed model execution with restricted egress by default.
- Incident response uses an AI Safety Incident Response Plan and a Cybersecurity Incident Response Plan.
- The model report is reconsidered at least every six months; the framework is assessed at least every 12 months.

## Practical takeaways

- Use the three-tier cyber offense scale as a vocabulary when you read vendor system cards.
- Copy the weight-and-secret protections for your own sensitive assets: multi-party approval, detailed access logs, rate-limited access, sandboxed execution with restricted egress.
- Write an AI incident response plan that names detection channels, severity triage, and external-reporting duties. See [[agent-monitoring-and-audit-logging]].

## Entities

[[openai]], [[nist]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[incident-response]], [[agent-sandboxing]], [[agent-monitoring-and-audit-logging]], [[secure-development-lifecycle]]

## Notable claims & data

- Threshold: more than 50 fatalities or $1 billion of property damage or loss in a single incident.
- Update cadence: model report review every six months; framework assessment every 12 months; changelog within 30 days.

## Connections

Companion to [[openai-updated-preparedness-framework]]. Compare the tier scale with the Anthropic evidence in [[anthropic-measuring-llms-ability-develop-exploits]].
