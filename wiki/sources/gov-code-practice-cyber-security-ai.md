---
title: Code of Practice for the Cyber Security of AI
type: source
created: 2026-12-16
updated: 2026-12-16
author: UK DSIT with NCSC
date: 2025-01-31
source_url: https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice
source_path: raw/gov-code-practice-cyber-security-ai.md
source_id: S190
publisher: UK Department for Science, Innovation and Technology (DSIT) / NCSC
evidence: standard
edition: Published 2025-01-31; basis for ETSI TS 104 223
tags: [ai-security, code-of-practice, ncsc, etsi, supply-chain]
---

# Code of Practice for the Cyber Security of AI

> A voluntary UK government code with 13 principles across five lifecycle phases, written to become ETSI TS 104 223.

## Summary

The UK government (DSIT, with NCSC) published this voluntary code on 2025-01-31. It sets baseline security requirements for AI systems. It has 13 principles in five phases: secure design, development, deployment, maintenance, and end of life. Each provision says "shall" (requirement) or "should" (recommendation). It names four stakeholder roles: Developers, System Operators, Data Custodians, and End-users. A company that only uses third-party AI is likely a System Operator and falls under the relevant parts. DSIT will submit the Code to ETSI as the basis for TS 104 223, with the implementation guide as TR 104 128. This capture read the Code and the landing page, not the 50-page implementation guide.

## Key points

- AI differs from ordinary software in data poisoning, model obfuscation, and indirect prompt injection (Introduction).
- Principle 2.6: give an AI system only the permissions it needs on other systems, and risk assess them.
- Principle 3.1: threat models cover data poisoning, model inversion, and membership inference, and are redone when a setting changes.
- Principle 6.2: rate limit model access to reduce reverse engineering and fast poisoning. 6.4: publish a vulnerability disclosure policy. 6.5: keep an AI incident plan and a recovery plan.
- Principle 7: use secure software supply chain processes, justify undocumented models, re-run evaluations on released models.
- Principle 8.1.2: release cryptographic hashes for model components. 8.2.1: record the URL and date of scraped training data.
- Principle 8.3: keep an audit log of system prompt and configuration changes.
- Principle 12: log system and user actions and watch for drift and poisoning.

## Practical takeaways

- Keep an inventory of every model, dataset, and prompt your product uses. Store a hash and a version for each.
- Put system prompts and agent configuration under version control with an audit trail.
- Limit each AI feature's access to other systems (least privilege), and review those grants.
- Check the hash of any downloaded model before use. Record where you got it.
- Rate limit your AI API. Log user and system actions.
- Publish a vulnerability disclosure contact and write an AI incident plan, including a way to restore a known good model.
- Re-run your own evaluations each time you change to a new model version.

## Entities

[[ncsc-uk]]

## Concepts

[[software-supply-chain-security]], [[threat-modeling]], [[secure-by-design]], [[agent-permissions-and-approvals]], [[agent-monitoring-and-audit-logging]], [[coordinated-vulnerability-disclosure]], [[sbom]], [[llm-application-security]]

## Notable claims & data

- Call for views (2024-05-15 to 2024-08-09): 80% backed the intervention; 83% to 90% backed each principle.
- Voluntary today; planned global standard ETSI TS 104 223 and guide TR 104 128.

## Connections

Builds on NCSC's Guidelines for Secure AI Development (2023). Compare the NIST view in [[nist-ai-risk-management-framework]] and the guardrail advice in [[openai-safety-best-practices]].
