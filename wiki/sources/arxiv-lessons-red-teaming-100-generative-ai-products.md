---
title: Lessons From Red Teaming 100 Generative AI Products
type: source
created: 2026-12-16
updated: 2026-12-16
author: Blake Bullwinkel, Amanda Minnich, and 24 co-authors (Microsoft AI Red Team)
date: 2025-01-13
source_url: https://arxiv.org/abs/2501.07238
source_path: raw/arxiv-lessons-red-teaming-100-generative-ai-products.md
source_id: S182
publisher: Microsoft AI Red Team (arXiv)
evidence: preprint
edition: arXiv v1, 2025-01-13
tags: [red-teaming, microsoft, pyrit, threat-model, lessons]
---

# Lessons From Red Teaming 100 Generative AI Products

> Microsoft's AI Red Team reports its threat model and eight lessons from testing more than 100 generative AI products between 2021 and October 2024.

## Summary

The authors describe how Microsoft tests AI products. They use an ontology with five parts: System, Actor, TTPs, Weakness, and Impact. They give eight lessons and five case studies. The main message is that real attacks against AI systems are usually simple and aimed at the whole system, not only at the model. Old flaws such as an outdated FFmpeg library still matter. The authors say prompt injection mitigations reduce risk and do not remove it. The paper is experience-based. It has no controlled experiments, and Microsoft reports on its own work.

## Key points

- Scale: over 80 operations and more than 100 products as of October 2024.
- Ontology: System, Actor (adversarial or benign), TTPs mapped to MITRE ATT&CK and ATLAS, Weakness, Impact.
- Lesson 1: begin from the downstream impact, and consider both what the model can do and where it is deployed.
- Lesson 2: simple prompt engineering and system-level attack chains beat gradient attacks in practice.
- Lesson 3: red teaming finds new, context-specific harms. Benchmarks measure known ones.
- Lesson 4: the open-source PyRIT framework automates attacks and gives failure-rate estimates for non-deterministic models.
- Lesson 7: case study 5 shows SSRF (CWE-918) from an outdated FFmpeg in a GenAI video app. The fix was an update and network isolation.
- Lesson 7 rule: if an LLM gets untrusted input, assume it can produce arbitrary output; if the input has private data, assume the output can leak it.
- Lesson 8: the goal is to raise attacker cost. Break-fix cycles and purple teaming help.

## Practical takeaways

- Add the AI feature to your normal penetration test. Test the full path (input filters, databases, libraries, cloud resources), not the model alone.
- Update and isolate parsing libraries (image, video, PDF) that an AI feature feeds with user files. Give them no network access.
- Write down for each AI feature: who is the actor, which weakness, which impact. Use the five-part ontology as a template.
- Use PyRIT or a similar tool to repeat each test many times, because one run does not give a failure rate.
- Treat all model output as untrusted when its input included untrusted text.

## Entities

[[microsoft]], [[mitre-atlas]], [[nist]]

## Concepts

[[ai-red-teaming]], [[prompt-injection]], [[llm-application-security]], [[threat-modeling]], [[dependency-management]], [[ai-security-benchmarks]]

## Notable claims & data

- Microsoft reports over 100 products tested (self-reported count; the products are not named).
- The paper reports no attack success rates. Its evidence is case studies.
- The paper cites Apruzzese et al.: attackers on phishing detectors used simple methods such as cropping and masking.

## Connections

- Pairs with [[microsoft-red-teaming-network-agents-understanding-what-breaks]] and [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], later Microsoft work on agent failure modes.
- Supports the point in [[nist-ai-100-2-e2025-adversarial-machine-learning]] that injection mitigations are partial.
- Related to [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
