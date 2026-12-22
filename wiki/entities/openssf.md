---
title: OpenSSF
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-22
tags: [open-source, supply-chain, slsa, scorecard, community-guide]
---

# OpenSSF

> The Open Source Security Foundation, a Linux Foundation project. It hosts SLSA, Scorecard, Sigstore, the Baseline badge, and many guides for developers and registries.

## Overview

OpenSSF guides are working-group documents. This wiki labels them `community-guide`, except SLSA, which is a `standard` ([[slsa-specification-v1-2]], [[openssf-concise-guide-developing-more-secure-software]]). OpenSSF also gave expertise to the DARPA AI Cyber Challenge ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).

## Key facts

- SLSA v1.2 (2025-11-24) has Build levels L0 to L3. L2 needs signed provenance from a hosted platform. L3 needs a hardened platform that stops tampering during the build ([[slsa-specification-v1-2]], [[slsa-announcing-slsa-v1-2]]).
- Scorecard lists 18 checks. "Dangerous Workflow" is rated critical. Branch Protection, Code Review, Token Permissions, and Signed Releases are rated high ([[scorecard-openssf-scorecard]]).
- The Concise Guide says to update after a cooldown of typically about 3 days. It claims cooldowns counter "the vast majority" of malicious releases and gives no data on that page ([[openssf-concise-guide-developing-more-secure-software]]).
- The dependency firewall post recommends a minimum package age of 24 to 72 hours, with an exception path for urgent patches ([[openssf-what-dependency-firewall]]).
- S2C2F says to aim to patch vulnerable open-source components in under 72 hours. Its Level 4 asks you to rebuild open source on trusted infrastructure ([[github-secure-supply-chain-consumption-framework]]).
- Package repository principles set MFA levels. Level 2 asks for phishing-resistant MFA such as WebAuthn. Level 1 asks for a disclosure policy that aims to fix reports within 90 days ([[openssf-principles-package-repository-security]]).
- The Baseline badge OSPS-AC-01.01 requires MFA to read or modify sensitive resources in the main repository ([[openssf-secure-oss-project-guide-openssf-baseline-badge]]).
- The AI guide for developers says to sandbox agents by capability, keep `~/.aws`, `~/.ssh`, and `.env` out of reach, and enforce human gates outside the AI ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]).
- The AI assistant instruction guide lists lines to put in instruction files, such as pinned versions, GitHub Actions pinned to a commit SHA, and SBOMs in SPDX or CycloneDX ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).
- The OpenSSF and CNCF guide of May 2026 tells projects to publish a security policy, reporting guidelines, and a threat model, and to consider an AI policy. It asks researchers for a private proof of concept, a test case, and a proposed patch where possible ([[openssf-securing-open-source-age-ai-practical-guide]]).

## Relationships

- Page entities: [[slsa]], [[openssf-scorecard]], [[sigstore]], [[osv]].
- Concepts: [[software-supply-chain-security]], [[dependency-management]], [[signing-and-provenance]], [[package-registry-security]], [[ai-vulnerability-discovery]], [[coding-agent-security]].
- Related: [[github]], [[nist]], [[owasp]].

## Appears in

- [[slsa-specification-v1-2]]
- [[scorecard-openssf-scorecard]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openssf-concise-guide-evaluating-open-source-software]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[openssf-what-dependency-firewall]]
- [[openssf-securing-open-source-age-ai-practical-guide]]
- [[openssf-principles-package-repository-security]]
- [[openssf-secure-oss-project-guide-openssf-baseline-badge]]
- [[github-secure-supply-chain-consumption-framework]]
- [[cncf-software-supply-chain-security-best-practices-v2]]
- [[google-introducing-oss-rebuild-open-source-rebuilt-last]]

## Contradictions / open questions

- Scorecard home page lists 18 checks. A statistic about "84% of codebases" on the home page is a 2021 Synopsys figure, not OpenSSF data ([[scorecard-openssf-scorecard]]).
- SLSA v1.2: the Source VSA field `verifiedLevels` names levels `SLSA_SOURCE_LEVEL_0` to `3`, but the Source Track defines L1 to L4. The pages read do not resolve this ([[slsa-specification-v1-2]]).
- Cooldown evidence: the Concise Guide gives no data for its claim. Dependabot ships a 3-day default cooldown for version updates ([[openssf-concise-guide-developing-more-secure-software]]).
