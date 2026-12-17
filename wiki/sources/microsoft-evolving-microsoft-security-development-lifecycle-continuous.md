---
title: "Evolving Microsoft Security Development Lifecycle (SDL): How continuous SDL can help you build more secure software"
type: source
created: 2026-12-16
updated: 2026-12-16
author: David Ornstein and Tony Rice (Microsoft)
date: 2024-03-07
source_url: https://www.microsoft.com/en-us/security/blog/2024/03/07/evolving-microsoft-security-development-lifecycle-sdl-how-continuous-sdl-can-help-you-build-more-secure-software/
source_path: raw/microsoft-evolving-microsoft-security-development-lifecycle-continuous.md
source_id: S025
publisher: Microsoft Security Blog
evidence: vendor-claim
edition: Microsoft SDL, "continuous SDL" (2024)
tags: [microsoft, sdl, continuous-sdl, codeql, sbom, secure-future-initiative]
---

# Evolving Microsoft Security Development Lifecycle (SDL): How continuous SDL can help you build more secure software

> A 2024 Microsoft post that describes "continuous SDL": measuring security controls all through development, with automated data and stored evidence.

## Summary

Microsoft says its 20-year-old SDL now runs as a continuous process, because services ship daily. A compliance engine collects data from tools such as CodeQL, triggers actions, and stores the data as evidence for each decision. Microsoft reports that in CodeQL pilots, 92% of action items were resolved in a timely way, and onboarding rose 77%.

The post is a summary of a white paper that this capture did not read. It gives no baseline, sample size, or method for the 92% and 77% figures. They are Microsoft's own claims. The post is from 2024-03, so it does not cover AI coding agents. The Windows post from 2026-07 says Microsoft is updating the SDL for AI-enabled attacks.

## Key points

- SDL is a pillar of the Microsoft Secure Future Initiative (announced 2023-11-02).
- Continuous SDL: measure security state more often, with data from tools such as CodeQL, and trigger actions through a compliance engine.
- Evidence is stored by design, so a "requirement met" decision links to its data. A graph links developer activity and tool output.
- After Executive Order 14028, the SDL required SBOMs.
- In 2023: 6 new SDL requirements, 6 retired, 19 majorly updated.
- Focus areas: threat modeling, memory-safe languages, open source and supply chain security, and AI in the SDL.

## Practical takeaways

- Do not gate security on an annual review. Run checks on each change in CI and track results over time.
- Keep static analysis results (for example CodeQL alerts) as tracked work items with owners and due dates. Measure the share resolved on time.
- Store evidence for each control (scan run, review, approval) so you can show what happened to an auditor or a customer.
- Generate an SBOM for each release.
- Review your SDL requirement list once a year. Retire items that no longer help and add items for new risks.
- Add memory-safe languages and threat modeling to your SDL plan.

## Entities

[[microsoft]], [[codeql]], [[github]]

## Concepts

[[secure-development-lifecycle]], [[static-analysis]], [[sbom]], [[threat-modeling]], [[memory-safety]], [[software-supply-chain-security]], [[secure-by-design]]

## Notable claims & data

- Microsoft reports 92% of CodeQL pilot action items resolved in a timely way, and a 77% increase in CodeQL onboarding among pilot services.
- 2023 SDL change counts: 6 new, 6 retired, 19 major updates.
- SDL is 20 years old (as of 2024).

## Connections

- [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]] says Microsoft is updating the SDL to account for AI-enabled attacks (2026-07).
- [[cisa-secure-software-development-attestation-form]] lists the SSDF-derived practices that a vendor SDL such as this one supports.
- [[owasp-samm]] is an open maturity model for the same life cycle.
