---
title: NIST
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
tags: [us-government, ssdf, ai-security, supply-chain, standards]
---

# NIST

> The US National Institute of Standards and Technology. It publishes the Secure Software Development Framework (SSDF), supply-chain guidance, and AI security reports.

## Overview

NIST publications are labelled `standard` in this wiki. NIST gives some AI pages the wording "Super Intelligence (SI)" in place of "AI". This wiki uses "AI agents" for the same subject ([[nist-ai-agent-standards-initiative]]).

## Key facts

- SSDF: SP 800-218 v1.1 is the final text. SP 800-218 Rev. 1 (SSDF v1.2) is an initial public draft dated 2025-12-17. Comments closed 2026-01-30 ([[nist-sp-800-218-rev-1-ssdf-version]]).
- The draft adds practice PO.6 (improve environments, avoid error-prone techniques) and PS.4 (staged rollouts, rollback control) ([[nist-sp-800-218-rev-1-ssdf-version]]).
- SP 800-218A is the final SSDF profile for generative AI model development. Use it with v1.1, never alone ([[nist-sp-800-218a-secure-software-development-practices]]).
- SP 800-204D covers supply-chain security in CI/CD. It says to run CI for outside-contributor pull requests only in a sandbox or after maintainer approval ([[nist-sp-800-204d-strategies-integration-software-supply]]).
- NISTIR 8397 (2021) sets 11 verification techniques, including at least 80% statement coverage and fuzzing before release ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- NIST AI 100-2 E2025 covers indirect prompt injection (NISTAML.015). It advises: assume injection is possible, and give several LLMs different permissions ([[nist-ai-100-2-e2025-adversarial-machine-learning]]).
- A NIST/CAISI blog on agent hijacking reports that the strongest new red-team attack reached 81 percent success, against 11 percent for the strongest baseline ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]).
- CAISI asked for public input on securing AI agent systems. Comments closed 2026-03-09 ([[nist-caisi-issues-request-information-securing-ai-agent]]).
- The AI RMF 2.0 draft (SP 2400-101 ipd) is dated 2026-12-09, with comments due 2027-02-08. The draft says Google Gemini helped write it ([[nist-ai-risk-management-framework]]).

## Relationships

- Page entities: [[nist-ssdf]].
- Concepts: [[secure-development-lifecycle]], [[software-supply-chain-security]], [[prompt-injection]], [[ci-cd-security]], [[static-analysis]], [[fuzzing]].
- Related standards: [[slsa]], [[mitre-atlas]], [[owasp-llm-top-10]].
- Peers: [[cisa]], [[ncsc-uk]], [[enisa]], [[mitre]].

## Appears in

- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[nist-secure-software-development-framework]]
- [[nist-sp-800-218a-secure-software-development-practices]]
- [[nist-sp-800-204d-strategies-integration-software-supply]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-ai-100-2-e2025-adversarial-machine-learning]]
- [[nist-ai-agent-standards-initiative]]
- [[nist-caisi-issues-request-information-securing-ai-agent]]
- [[nist-summary-analysis-responses-request-information-regarding-security]]
- [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]
- [[nist-ai-risk-management-framework]]
- [[nist-ai-rmf-generative-ai-profile]]

## Contradictions / open questions

- SSDF status: NIST's project page (updated 2026-10-06) still lists Rev. 1 as a draft ([[nist-secure-software-development-framework]]). Cite v1.1 as the current final version.
- The NIST page for the Generative AI Profile (AI 600-1) shows "Updated April 8, 2026", but its PDF content dates from July 2024 ([[nist-ai-rmf-generative-ai-profile]]).
- NIST published a summary of the CAISI responses as AI 800-5 (2026-05-18). This wiki holds only its abstract, because the PDF returned HTTP 404 on 2026-12-21 ([[nist-summary-analysis-responses-request-information-regarding-security]]).
- SP 800-204, 800-161r1, and 800-204C were captured as abstracts only. Do not cite them for detail.
