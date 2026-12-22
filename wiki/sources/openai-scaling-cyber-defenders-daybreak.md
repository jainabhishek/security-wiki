---
title: "Scaling cyber defenders with Daybreak"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mike Aiello (OpenAI)
date: 2026-08-21
source_url: https://developers.openai.com/blog/scaling-cyber-defenders-with-daybreak
source_path: raw/openai-scaling-cyber-defenders-daybreak.md
source_id: S243
publisher: OpenAI Developers
evidence: docs
tags: [codex-security, daybreak, ci-cd, triage, ai-patching, openai]
---

# Scaling cyber defenders with Daybreak

> An OpenAI developer guide to six Codex Security workflows: PR review, repository scans, continuous review, backlog triage, verified fixes, and CLI and CI scans.

## Summary

The post is a how-to for security teams. It shows how to use ChatGPT, the Codex Security plugin, the Daybreak Defense Factory preview, and the open-source Codex Security CLI. Each workflow aims to move from a possible issue to evidence, a reviewed patch, and a regression test. OpenAI reports that Codex Security Cloud had analyzed over 30 million commits in over 30,000 codebases (from an earlier post). The post says to keep human review for consequential decisions and to keep existing scanners.

## Key points

- PR review: comment `@codex security review`. Findings posted to GitHub inherit the PR's visibility.
- Standard scan first. Deep scan for critical systems or scoped directories.
- Triage input formats: SARIF, GitHub code scanning, Dependabot, advisories, Jira, Linear, bug-bounty reports.
- Fix workflow: reproduce, patch, regression test that fails before and passes after. If no safe test exists, the tool records what is unverified.
- CLI: `npx @openai/codex-security login`, `npx @openai/codex-security scan .`, and `bulk-scan repositories.csv --output-dir ... --workers 4 --max-attempts 3`.
- CI: GitHub Actions or GitLab CI/CD can export SARIF and fail a check at a severity threshold.
- Local scans use the user's OS permissions and do not pause for approval.
- Estimated cost limits are estimates, not hard caps.
- Daybreak Blue and Daybreak Red are access tiers with separate approval.

## Practical takeaways

- Run local scans from a clean environment. Remove unrelated credentials and keep output in a private directory outside the repository.
- Store the threat model for each repository and update it when the architecture changes. The post says it sets context for reviews.
- Set a severity threshold for CI so that the check fails only on findings you will act on.
- Check the PR visibility before you let a security tool post findings. A public PR makes a vulnerability finding public.
- Start a monorepo scan with one owned service. Add deep scans for sensitive components.
- Feed your existing scanner output (SARIF, Dependabot) into triage before you add a new scanner.
- Require an engineer to review each proposed patch and its regression test.
- Do not rely on cost limits as spending caps. Set billing limits at the account level.

## Entities

[[openai]], [[codex]], [[codex-security]], [[github]], [[dependabot]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[secure-code-review]], [[ci-cd-security]], [[vulnerability-management]], [[static-analysis]], [[threat-modeling]], [[agent-permissions-and-approvals]]

## Notable claims & data

- The figure "30 million commits, 30,000 codebases" is an OpenAI report from an earlier post. This page gives no method.
- This page describes product behavior ("can reproduce", "where practical"). No false-positive rate or fix rate appears. Evidence label `docs`, because the page states how the product behaves and has no measurements.
- The post notes that "Daybreak Defense Factory" is a research preview.
- The model names are not stated for these workflows.

## Connections

- Part of the Daybreak series: [[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-patch-planet-daybreak-initiative-support-open-source]], [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]].
- Compare GitHub's [[github-agentic-autofix-code-scanning-alerts-public-preview]] for another AI fix workflow tied to code scanning.
- Compare [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], which questions patches that pass only a PoC check.
