---
title: "SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harold Booth, Murugiah Souppaya, Apostol Vassilev, Michael Ogata, Martin Stanley, Karen Scarfone
date: 2024-07
source_url: https://csrc.nist.gov/pubs/sp/800/218/a/final
source_path: raw/nist-sp-800-218a-secure-software-development-practices.md
source_id: S009
publisher: NIST
evidence: standard
edition: SP 800-218A final (July 2024), a profile of SSDF v1.1
status:
tags: [nist, ssdf, ai-model-development, training-data, provenance, eo-14110]
---

# SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models

> NIST's profile that adds AI-specific recommendations to SSDF v1.1 for teams that build or integrate AI models.

## Summary

SP 800-218A is an SSDF Community Profile. It keeps the SSDF practices and tasks and adds recommendations, considerations, notes, priorities, and references for AI model development: data sourcing, training, fine-tuning, evaluation, and integrating models into software. It adds a new practice, PW.3, on the integrity of training data. It does not cover deploying or operating AI systems. It does not treat AI-written code differently from human-written code. This capture read the front matter and several table practices in full. It skimmed the rest of the table.

## Key points

- Built to answer EO 14110. Used together with SP 800-218 v1.1, never alone.
- Scope: model development. Out of scope: deployment and operation of AI systems, and most data governance.
- Each task has a priority (High, Medium, Low) and items labeled R (recommendation), C (consideration), N (note).
- PO.5.3 (High, new): monitor development environments that hold models, weights, model APIs, configuration, and training data, with alerts above a risk threshold.
- PW.3 (new): analyze training data for poisoning, bias, homogeneity, and tampering; track provenance; include adversarial samples.
- PS.3.2: track provenance of a model and its derivatives, for example in an SBOM or with SLSA.
- Secure code storage covers model weights, pipelines, and reward models.
- Models and their parts may need to be added to asset inventories.
- Limit: the profile covers only cybersecurity risk. Privacy, intellectual property, and bias need other frameworks.
- The profile says source code for a model can follow normal versioning practice, but final weights are hard to trace. It tells teams to document what the practices do not cover.

## Practical takeaways

- If you train or fine-tune models, record the source and hash of every training dataset. Write "unknown" when provenance is unknown.
- Store model weights, prompts, and pipeline configuration under the same access control as source code.
- Add models and datasets to your asset inventory and to your SBOM or provenance records.
- Scan development environments that hold models for plaintext secrets, and alert on changes to the model registry.
- If you only call a hosted model through an API, most of this profile is not yours to implement. Ask your model vendor which parts they meet.

## Entities

[[nist]], [[nist-ssdf]], [[owasp-llm-top-10]], [[cisa]]

## Concepts

[[secure-development-lifecycle]], [[llm-application-security]], [[signing-and-provenance]], [[sbom]], [[secrets-management]], [[ai-red-teaming]]

## Notable claims & data

- The profile references OWASP Top 10 for LLM Applications v1.1, not the 2026 edition listed in this wiki.
- Executive Order 14110 was the legal basis. This page does not check whether that order is still in force.

## Connections

- [[nist-sp-800-218-rev-1-ssdf-version]] updates the base framework to v1.2 (draft). The profile still targets v1.1.
- [[microsoft-sdl-evolving-security-practices-ai-powered]] covers a vendor view of similar AI development risks.
