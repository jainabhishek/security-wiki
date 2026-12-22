---
title: CISA
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
tags: [us-government, secure-by-design, sbom, memory-safety, agentic-ai]
---

# CISA

> The US Cybersecurity and Infrastructure Security Agency. It publishes secure-by-design guidance, SBOM minimum elements, the attestation form, and joint AI guidance.

## Overview

CISA guidance is labelled `standard` in this wiki. Much of it is joint work with NSA, FBI, and foreign agencies ([[cisa-2026-minimum-elements-software-bill-materials]], [[cisa-careful-adoption-agentic-ai-services]]). CISA also runs the Known Exploited Vulnerabilities (KEV) catalog that other pages cite ([[mitre-2026-cwe-top-25-most-dangerous-software]]).

## Key facts

- Secure by Design (2023-10-25): ship secure defaults, fix whole classes of bugs, and replace hardening guides with "loosening guides" ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
- Product Security Bad Practices v2 (2025-01-17): do not start a new product line in a memory-unsafe language when a safe one exists. Publish a memory safety roadmap for existing products. Patch KEV entries in components before release ([[cisa-product-security-bad-practices]]).
- Memory safety roadmaps: the guide cites about 70 percent of Microsoft CVEs and of Chromium bugs as memory safety bugs ([[cisa-case-memory-safe-roadmaps]]).
- Memory safe languages guide with NSA (June 2025): use a memory safe language for new code first, then rewrite high-risk parts ([[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]]).
- Joint AI guidance: "Deploying AI Systems Securely" (2024-04-15) for self-hosted AI, and "AI Data Security" (2025-05-22) for training and operating data ([[cisa-joint-guidance-deploying-ai-systems-securely]], [[cisa-ai-data-security-best-practices-securing-data]]).
- SBOM Minimum Elements v2.1 (final, 2026-07-29) adds ten elements, including SBOM Author Signature, Component Hash Value, and Generation Context ([[cisa-2026-minimum-elements-software-bill-materials]]).
- Secure by Demand guide (2026-12-14): buyers should ask for SBOMs, SSO at no extra cost, and at least six months of security logs for cloud and SaaS ([[cisa-secure-demand-guide-software-customers-can-drive]]).
- Attestation form: software made after 2022-09-14, or changed by a major version after it, needs a producer attestation under OMB M-22-18 ([[cisa-secure-software-development-attestation-form]]).
- The form's landing page now cites OMB M-26-05 and says agencies "may choose" to use it. The PDF text still describes the M-22-18 duty ([[cisa-secure-software-development-attestation-form]]).
- "Careful Adoption of Agentic AI Services" (page revised 2026-12-11) names six risk groups: privilege, identity, design, behavioral, structural, and accountability ([[cisa-careful-adoption-agentic-ai-services]]).
- The capture of that guidance read only the landing page, not the full text ([[cisa-careful-adoption-agentic-ai-services]]).

## Relationships

- Concepts: [[secure-by-design]], [[memory-safety]], [[sbom]], [[vulnerability-management]], [[coding-agent-security]], [[secure-development-lifecycle]].
- Standards it builds on: [[nist-ssdf]] (the attestation uses SSDF practices).
- Peers: [[nist]], [[ncsc-uk]], [[enisa]], [[mitre]].

## Appears in

- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[cisa-case-memory-safe-roadmaps]]
- [[cisa-product-security-bad-practices]]
- [[cisa-2026-minimum-elements-software-bill-materials]]
- [[cisa-secure-demand-guide-software-customers-can-drive]]
- [[cisa-secure-software-development-attestation-form]]
- [[cisa-careful-adoption-agentic-ai-services]]
- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[first-exploit-prediction-scoring-system]]

## Contradictions / open questions

- Attestation duty: the PDF describes a requirement under M-22-18. The landing page says use of the form is optional under M-26-05 ([[cisa-secure-software-development-attestation-form]]).
- Secure by Design: the capture is the 2023-10-25 PDF. The manifest says "updated guide, 2025", and the page does not support that ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
