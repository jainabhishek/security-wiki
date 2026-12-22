---
title: "Artificial intelligence and machine learning: Supply chain risks and mitigations"
type: source
created: 2026-12-21
updated: 2026-12-21
author: Australian Signals Directorate, with seven co-sealing agencies including NSA
date: 2026-03
source_url: https://media.defense.gov/2026/Mar/04/2003882809/-1/-1/0/AI_ML_SUPPLY_CHAIN_RISKS_AND_MITIGATIONS.PDF
source_path: raw/nsa-ai-ml-supply-chain-risks-mitigations.md
source_id: S080
publisher: ASD (co-sealed by NSA and partners)
evidence: standard
edition: March 2026
tags: [ai-supply-chain, model-security, data-poisoning, aibom, government-guidance]
---

# Artificial intelligence and machine learning: Supply chain risks and mitigations

> Eight-nation guidance on supply chain risks in AI data, models, software, hardware, and third-party services.

## Summary

The guide treats an AI system as a supply chain with six component groups. For data and models it lists risks, maps them to the NIST Adversarial Machine Learning taxonomy, and gives mitigations. It tells organisations to keep an AI bill of materials (AIBOM) and an SBOM, and to put security terms in vendor contracts. The capture covers all 17 pages of the copy that co-sealing agency NCSC-NZ hosts. The NSA copy was not read or compared.

## Key points

- A saved model can run code when it loads. Prefer non-executable or weight-only formats, with safe loading flags (p.10-11).
- A checksum or signature shows that a file matches its source. It does not show that the source is clean (p.9).
- Keep a registry of model versions that you verified, tested, and approved (p.12).
- Quarantine and test external data on isolated systems (p.8).
- Typosquatting and name confusion still apply to AI libraries (p.13).
- ML security tools can be hard to verify. Assess each tool first (p.13).

## Practical takeaways

- Load only weight-only or other non-executable model formats.
- Keep a list of approved model versions with hashes. Test each new version before use.
- Ask AI vendors which of your data they can access and whether they train on it. Put the answer in the contract.
- Track AI libraries in your SBOM, and scan them like other dependencies.

## Entities

[[ncsc-uk]], [[nist]], [[mitre]], [[owasp]]. CISA is not an author.

## Concepts

[[software-supply-chain-security]], [[sbom]], [[dependency-management]], [[signing-and-provenance]], [[llm-application-security]], [[prompt-injection]].

## Notable claims & data

- 2025 research found that malicious serialised models still pass the checks of popular sharing platforms (p.10). The guide does not name the study.
- In 2024, a compromised AI library installed cryptocurrency mining malware (p.13).
- The manifest first listed NSA as publisher. The document is Commonwealth of Australia copyright, and NSA is a co-sealing agency.
- The PDF prints only "Copyright 2025". The March 2026 date comes from the NSA file path (2026-03-04) and the NCSC-NZ page (2026-03-06).

## Connections

Points readers to the topics of [[cisa-ai-data-security-best-practices-securing-data]] and [[cisa-joint-guidance-deploying-ai-systems-securely]]. Its risk codes come from the taxonomy in [[nist-ai-100-2-e2025-adversarial-machine-learning]].
