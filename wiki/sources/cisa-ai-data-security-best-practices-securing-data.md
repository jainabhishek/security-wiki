---
title: "AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems"
type: source
created: 2026-12-21
updated: 2026-12-21
author: NSA AISC, CISA, FBI, ASD ACSC, NCSC-NZ, NCSC-UK
date: 2025-05-22
source_url: https://www.cisa.gov/news-events/alerts/2025/05/22/new-best-practices-guide-securing-ai-data-released
source_path: raw/cisa-ai-data-security-best-practices-securing-data.md
source_id: S189
publisher: CISA, NSA, FBI, partners
evidence: standard
edition: May 2025, Ver. 1.0 (U/OO/157249-25)
tags: [ai-data-security, data-poisoning, provenance, government-guidance]
---

# AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems

> Joint guidance on protecting the data that trains and feeds AI systems.

## Summary

The guide gives ten general practices, then covers three risk areas: the data supply chain, maliciously modified data, and data drift. It maps them to the six lifecycle stages of the NIST AI Risk Management Framework. Most of the detail matters to teams that train or fine-tune models. A team that only calls a hosted model can use the parts on classification, provenance, and vendor assurances. The capture covers all 22 pages.

## Key points

- Whoever can change the data can change the logic of the system (p.3).
- In general, classify AI output at the same level as its input (p.7).
- Split-view poisoning: an attacker buys expired domains that a dataset still lists. Hash checks at download detect the change (p.11).
- Frontrunning poisoning: an attacker edits crowd-sourced content just before a snapshot (p.11-12).
- Slow change suggests drift. Abrupt change suggests an attack (p.18).

## Practical takeaways

- Record the source and a hash of every dataset that you train or fine-tune on. Check the hash at each use.
- Give AI output the same data classification as its input.
- Treat user feedback that enters training as untrusted input.
- Do not train on web-crawled data unless you can check it.
- Ask model providers what they can state about their training data.

## Entities

[[cisa]], [[ncsc-uk]], [[nist]], [[owasp]].

## Concepts

[[llm-application-security]], [[software-supply-chain-security]], [[signing-and-provenance]].

## Notable claims & data

- Cited cost of effective poisoning: roughly $1,000 for many datasets, and as little as $60 for COYO-700M (p.11).
- Cited analysis: up to 6.5% of Wikipedia could be poisoned (p.12).
- Both figures come from one 2023 paper (Carlini et al.), which this wiki has not captured.

## Connections

Builds on [[cisa-joint-guidance-deploying-ai-systems-securely]]. [[nsa-ai-ml-supply-chain-risks-mitigations]] covers the same data risks next to models and software.
