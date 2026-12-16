---
title: "Codex Security (docs overview: setup, findings and fixes, security review, threat model)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: unknown
source_url: https://developers.openai.com/codex/security
source_path: raw/openai-codex-security.md
source_id: S230
publisher: OpenAI Developers
evidence: docs
edition: live docs as of 2026-12-16 (Daybreak Defense Factory preview)
models: []
as_of:
status:
superseded_by: []
tags: [codex-security, daybreak, pull-request-review, threat-model, docs]
---

# Codex Security (docs overview)

> OpenAI's product documentation for Codex Security: how to set up scans, review findings and fixes, run pull request security reviews, and edit the threat model.

## Summary

The docs describe four ways to run Codex Security: the Daybreak Defense Factory web app, the Codex plugin, a CLI, and an SDK. This page covers the overview and four linked pages. Daybreak scans a GitHub repository (full, folder, continuous, or scheduled), tracks findings, imports findings from other scanners, and proposes fixes. Pull request Security Review posts findings that meet a severity threshold. The threat model drives scans and can be edited.

## Key points

- Entry points: Daybreak Defense Factory (preview), Codex plugin (local), CLI (terminal and CI), SDK.
- Scan methods: repository scan, continuous monitoring of new commits, scheduled scan. Scope: full repository or listed paths (for example `src/`). Cloud scans need a personal GitHub connection per person; workspace connections are not supported.
- Local scans can send code and prompts to the configured model provider. "Deep scan" runs several passes at higher cost.
- Finding statuses: New, Triaged, In Progress, Fixed, Won't fix, Duplicate, False positive. Imports from Snyk, Endor Labs, Wiz, or a report upload.
- A proposed fix shows a diff and a Patch checker result. The docs tell you to confirm that the attack path fails on the merged revision before you mark a finding Fixed.
- Security Review: Enterprise, Business, Edu, and Pro plans (not Plus). Trigger options: on PR open, on every push, or with code review. Automatic reviews report High and Critical by default; manual reviews (comment `@codex security review`) report Medium and above.
- Findings posted to a pull request inherit GitHub visibility, so a public repository shows them publicly.
- Threat model: entry points, trust boundaries, sensitive data, focus areas. Edit it when the draft misses deployment facts. A `SECURITY.md` can add validation context.

## Practical takeaways

- Before you enable pull request reviews on a public repository, decide the severity threshold. Findings appear in public comments, and the threshold controls what is posted.
- Store a threat model file in the repository and point Security Review at it. Otherwise Codex regenerates it on every review.
- Review the generated threat model. Do not call an endpoint internal-only unless it is. Revisit it after changes to authentication or tenant boundaries.
- Import findings from your current scanner to compare scanners on the same code.
- Follow the verification step: replay the attack on the merged revision before closing a finding.
- Use `@codex security review` for manual checks of risky pull requests.
- Plan for personal GitHub connections for each person who starts a scan.
- For sensitive code, use the repository-scoped cloud scan or check what a local scan sends to the model provider.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[secure-code-review]], [[vulnerability-management]], [[ci-cd-security]]

## Notable claims & data

- `docs`: the pages state product behavior. They give no performance numbers.
- The sample data in the docs (repository names, finding titles) is illustrative.
- The docs name "Daybreak Defense Factory" and "Daybreak Blue". [[openai-daybreak-defense-factory]] may describe the same program.

## Connections

Describes the product announced in [[openai-codex-security-now-research-preview]] and [[openai-daybreak-tools-securing-every-organization-world]]. Related: [[openai-github-openai-codex-security]], [[openai-codex-security-github-action-readme]], [[openai-daybreak-defense-factory]].
