---
title: Daybreak Defense Factory
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: unknown
source_url: https://openai.com/daybreak/defense-factory/
source_path: raw/openai-daybreak-defense-factory.md
source_id: S279
publisher: OpenAI
evidence: docs
edition: Preview (live docs read 2026-12-16)
tags: [daybreak, codex-security, ai-patching, vulnerability-triage]
---

# Daybreak Defense Factory

> OpenAI's product for scanning repositories with AI agents, triaging findings, and proposing patches that engineers review before merge.

## Summary

Daybreak Defense Factory is an OpenAI product (in preview) that runs agentic security scans on connected GitHub repositories and imports findings from Snyk, Endor Labs, and Wiz. For each finding, agents investigate the code path and draft a patch. Engineers review the diff and the "Patch checker" result, then open a draft pull request. The product page is marketing copy; this source also covers two documentation pages (setup and review), so the label is `docs`. These describe how the product behaves, not how well it works.

## Key points

- Scan methods: one-time repository scan, continuous monitoring of new commits on the default branch, scheduled scan. Local scans cover a codebase or uncommitted changes.
- Cloud scans run in Codex cloud and need a personal GitHub connection per person.
- A local scan can send relevant code and prompts to the configured model provider.
- Findings carry severity and a status: New, Triaged, In Progress, Fixed, Won't fix, Duplicate, False positive.
- Imports from other scanners show per-scanner evidence under Observations. Confirming a shared destination authorizes assessment and publication of eligible results.
- Patches go to a draft pull request. The docs say to confirm the original attack path fails on the merged revision before you mark a finding Fixed.
- The repository threat model is editable and feeds later scans.

## Practical takeaways

- Treat AI-proposed patches like any pull request: require human review and tests that fail before the fix and pass after it.
- After merge, rerun the exploit or the failing test on the merged commit before you close the finding.
- Before you scan with a cloud tool, decide which repositories may send code to the vendor. Check the local-scan data note above.
- Write and maintain a short threat model per repository. Daybreak uses it as scan context.
- Check the destination before you import findings. A shared destination publishes eligible results.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]]

## Concepts

[[ai-patching]], [[ai-vulnerability-discovery]], [[vulnerability-management]], [[secure-code-review]], [[threat-modeling]]

## Notable claims & data

- No performance numbers appear in the product pages read. The claims are descriptions, not measurements.

## Connections

Related OpenAI cyber programs: [[openai-introducing-trusted-access-cyber]]. Compare with Meta's finder-plus-skeptic pipeline in [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]].
