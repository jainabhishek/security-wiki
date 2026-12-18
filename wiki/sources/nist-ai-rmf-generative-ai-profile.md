---
title: NIST AI RMF Generative AI Profile (NIST AI 600-1)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Chloe Autio, Reva Schwartz, Jesse Dunietz, Shomik Jain, Martin Stanley, Elham Tabassi, Patrick Hall, Kamie Roberts
date: 2024-07-26
source_url: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
source_path: raw/nist-ai-rmf-generative-ai-profile.md
source_id: S183
publisher: NIST
evidence: standard
edition: NIST AI 600-1, July 2024 (AI RMF 1.0 companion)
tags: [nist, ai-rmf, generative-ai, risk-management, governance]
---

# NIST AI RMF Generative AI Profile (NIST AI 600-1)

> NIST's voluntary profile that lists 12 risks of generative AI and gives action IDs under the AI RMF functions Govern, Map, Measure, and Manage.

## Summary

The profile applies the AI RMF to generative AI. Section 2 names 12 risks, and Section 3 gives suggested actions in tables keyed to RMF subcategories. Two risks matter most for a code security team. Information security covers both easier offensive cyber work and a larger attack surface, including prompt injection and data poisoning. Value chain and component integration covers third-party models, datasets, and libraries that are hard to vet. The profile is a risk-management framework. It names goals and actions, and it does not give technical settings.

## Key points

- 12 risks: CBRN information, confabulation, dangerous or hateful content, data privacy, environmental impacts, harmful bias, human-AI configuration, information integrity, information security, intellectual property, obscene or abusive content, value chain and component integration.
- Information security (Sec. 2.9) has two parts: lower barriers for offensive cyber capability and a bigger attack surface (prompt injection, data poisoning).
- Value chain (Sec. 2.12): third-party data, models, and libraries are hard to vet. Few foundation models get heavy reuse. Attribution of faults is hard.
- MS-2.7-007 asks for AI red-teaming that covers misuse for attacks on other systems, prompt injection, and ML attacks.
- MS-2.7-008 asks teams to verify that fine-tuning does not weaken safety and security controls.
- MG-3.1-001 to MG-3.1-005 ask teams to apply risk tolerance to third-party models, test value chain risks, recheck after fine-tuning or adding RAG, and read model cards and system cards.
- Use is voluntary. The profile follows Executive Order 14110.

## Practical takeaways

- Keep an inventory of the third-party models, datasets, and AI services that your product calls. Record the owner, version, and data each one sees (GV-6.1-007, MG-3.1-001).
- Re-run your security tests after any fine-tune, prompt rewrite, or RAG change (MS-2.7-008, MG-3.1-003).
- Read the system card or model card before you adopt a third-party model (MG-3.1-005).
- Add prompt injection to the red-team plan for each AI feature (MS-2.7-007).
- Track a few numbers: unauthorized access attempts and the share of security recommendations that you implemented (MS-2.7-004, MS-2.7-006).

## Entities

[[nist]], [[mitre-atlas]]

## Concepts

[[llm-application-security]], [[ai-red-teaming]], [[prompt-injection]], [[software-supply-chain-security]], [[ai-cyber-capability-and-misuse]], [[secure-development-lifecycle]]

## Notable claims & data

- NIST says reports show LLMs can already discover some vulnerabilities and write exploit code (as of 2024).
- The landing page shows an "Updated April 8, 2026" date. The PDF carries the July 2024 content. The raw capture does not show what changed.
- Only the action tables named in the raw capture were read in full.

## Connections

- Companion to [[nist-ai-risk-management-framework]] and [[nist-ai-100-2-e2025-adversarial-machine-learning]].
- Related to [[nist-sp-800-218a-secure-software-development-practices]], the SSDF profile for AI.
- Related to [[nist-ai-agent-standards-initiative]] and [[nist-caisi-issues-request-information-securing-ai-agent]], later NIST work on agents.
