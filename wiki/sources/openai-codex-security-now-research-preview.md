---
title: "Codex Security: now in research preview"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-03-06
source_url: https://openai.com/index/codex-security-now-in-research-preview/
source_path: raw/openai-codex-security-now-research-preview.md
source_id: S221
publisher: OpenAI
evidence: vendor-claim
edition: Codex Security research preview, March 2026
models: []
as_of:
status:
superseded_by: []
tags: [codex-security, aardvark, threat-model, validation, open-source]
---

# Codex Security: now in research preview

> OpenAI launches Codex Security (formerly Aardvark), an agent that builds a threat model, validates findings in a sandbox, and proposes patches, and reports noise and scale figures from its beta.

## Summary

OpenAI describes a three-step agent: build a project threat model, find and validate vulnerabilities, and propose patches. It reports lower false positive rates during the beta and scan counts from the last 30 days. It lists 14 CVEs it found in open-source software. The numbers come from OpenAI and no outside party checks them.

## Key points

- Renamed from Aardvark. Launch: research preview for ChatGPT Pro, Enterprise, Business, and Edu through Codex web, free for one month.
- Step 1: a repository-specific threat model that the user can edit. Step 2: findings ranked by impact and tested in sandboxed validation environments, with working proofs of concept where the environment allows. Step 3: patches that fit surrounding behavior.
- User feedback on finding criticality refines the threat model.
- OpenAI reports (beta): noise cut 84% in one repository; over-reported severity down by more than 90%; false positives down by more than 50%.
- Last 30 days: more than 1.2 million commits scanned, 792 critical and 10,561 high-severity findings, critical in under 0.1% of commits.
- Open source: reports to OpenSSH, GnuTLS, GOGS, Thorium, libssh, PHP, Chromium. Fourteen CVEs. A free "Codex for OSS" program for maintainers.

## Practical takeaways

- Start with the threat model. Review and edit what the tool writes, because later findings depend on it.
- Give the tool a project-specific validation environment (a build and a running test instance). The post says this lowers false positives and enables proofs of concept.
- Set a feedback habit: change the criticality of wrong findings, so the next run improves.
- Track the false positive rate and over-reported severity on your own repositories, as OpenAI does. Compare with your current scanner.
- If you maintain open-source code, look at the Codex for OSS program.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[static-analysis]], [[coordinated-vulnerability-disclosure]], [[secure-code-review]]

## Notable claims & data

- `vendor-claim`: the 84%, 90%, and 50% improvements and the 1.2 million commit scan count. The post gives no method or baseline.
- OpenAI says critical issues appear in under 0.1% of scanned commits (792 critical of 1.2 million commits).
- The appendix lists CVEs in GnuTLS, GOGS, Thorium, and GnuPG components.

## Connections

Follows [[openai-introducing-aardvark-openai-s-agentic-security-researcher]] (the October 2025 beta announcement). Docs: [[openai-codex-security]]; repository: [[openai-github-openai-codex-security]]; Action: [[openai-codex-security-github-action-readme]]. Later expansion: [[openai-daybreak-tools-securing-every-organization-world]].
