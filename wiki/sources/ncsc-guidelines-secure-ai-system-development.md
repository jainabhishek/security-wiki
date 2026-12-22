---
title: Guidelines for secure AI system development
type: source
created: 2026-12-16
updated: 2026-12-16
author: UK NCSC with CISA and international partners
date: 2023-11-27
source_url: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development
source_path: raw/ncsc-guidelines-secure-ai-system-development.md
source_id: S026
publisher: UK National Cyber Security Centre
evidence: standard
edition: Version 1.0 (published and reviewed 2023-11-27)
tags: [ncsc, secure-ai, lifecycle, supply-chain, secure-by-design]
---

# Guidelines for secure AI system development

> Government guidance in four stages (design, development, deployment, operation and maintenance) for any provider that builds a machine learning system.

## Summary

The NCSC, with CISA and other agencies, lists practices for providers of AI systems. It covers systems built from scratch and systems built on other providers' models and APIs. The guidelines follow "secure by default" and tie to NIST SSDF and CISA's secure by design principles.

The guidance is about machine learning. It names two attack groups: adversarial machine learning (including prompt injection and data poisoning) and standard cyber attacks. It puts responsibility on the provider of each AI component, not on the user.

This capture covers 6 of the 9 pages of the collection. It does not cover the "further reading" list. The document dates from 2023-11, before agentic coding tools. It does not discuss agent permissions, MCP, or coding agents.

## Key points

- Secure design: train staff; model threats (OWASP, MITRE ATLAS); choose build, fine-tune, or API on purpose; restrict actions that AI components can take; use least privilege and opt-in for risky features.
- Treat third-party models and serialized weights as untrusted code. Scan them and run them in a sandbox. They could allow remote code execution.
- Secure development: hold AI suppliers to your usual standards; use SLSA to track attestations; protect and version prompts, models, data, and logs; document with model cards, data cards, and SBOMs.
- Secure deployment: segregate environments; publish hashes or signatures of model files and datasets as soon as training ends; prepare AI incident plans; red team before release; secure defaults.
- Operation: log and monitor inputs and outputs; treat major data, model, or prompt changes like new versions; offer versioned APIs; accept vulnerability reports from researchers and publish complete bulletins.
- Providers of AI components own the security outcomes of users down the chain.

## Practical takeaways

- Add AI components to your threat model and write down the decisions.
- Treat model files from the internet as untrusted code. Scan them, load them only from verified sources, and run them in a sandbox. Prefer formats that cannot run code on load.
- Pin and verify hashes or signatures of model files and datasets you use.
- Restrict what an AI feature can do on its own (files it can change, systems it can call). Add a non-AI check for risky actions.
- Version prompts and system prompts in source control with review, like code.
- Log requests to AI features within your privacy rules, and keep logs as sensitive data.
- Write an AI incident plan: who can disable a feature, how to restore a known good model and prompt, how to notify users.
- Give users a way to stay on a pinned model version when you update models.
- Publish a vulnerability disclosure contact for your AI features.

## Entities

[[ncsc-uk]], [[cisa]], [[nist-ssdf]], [[mitre-atlas]], [[slsa]], [[owasp]]

## Concepts

[[secure-by-design]], [[threat-modeling]], [[llm-application-security]], [[software-supply-chain-security]], [[prompt-injection]], [[incident-response]], [[ai-red-teaming]], [[sbom]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- Version 1.0, published and reviewed on 2023-11-27. Manifest records 21 agencies as co-signers. The pages read do not list them.
- The guidelines define "AI" as machine learning only.
- No figures or measurements. The document is normative guidance.

## Connections

- [[cisa-secure-software-development-attestation-form]] comes from the same SSDF and secure-by-design family.
- [[owasp-samm]] and [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]] cover the general development life cycle that these guidelines extend to AI.
