---
title: "Building security review into your SDLC with Codex Security"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Vanessa Sauter (Cyber Deployment Engineer, OpenAI)
date: 2026-11-23
source_url: https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
source_path: raw/openai-codex-security-review-sdlc.md
source_id: H14
publisher: OpenAI (developer blog)
evidence: docs
edition: Codex Security CLI `@openai/codex-security`; GitHub Action `openai/codex-security` action-v0.3.0
models: ["gpt-5.6-sol (workflow example)", "GPT-6.1 Sol (prompt example, Extra High effort)"]
as_of: 2026-11-23
status:
superseded_by: []
tags: [codex-security, security-review, threat-model, security-md, github-actions, dependabot]
---

# Building security review into your SDLC with Codex Security

> A how-to for running Codex Security in the cloud, in Codex Desktop, in the CLI, and in GitHub Actions, with a threat model, a `SECURITY.md`, and a knowledge base as inputs.

## Summary

Vanessa Sauter argues that manual PR security review cannot keep pace with agent-written code. The post gives four principles: give agents system-specific context, integrate review into development, set review scope and reporting thresholds on purpose, and make findings inspectable. The rest shows how to do this with Codex Security.

This is product documentation by the vendor. It reports no detection rates.

## Key points

- **Context files.** `AGENTS.md` holds engineering instructions. A threat model (commit as `docs/security/threat-model.md`) records assets, input entry points, attacker-controlled inputs, trust boundaries, and risky operations. `SECURITY.md` tells Codex how to evaluate and report: sections `Security Invariants`, `Reportable Findings`, `Severity Context`, `Out of Scope`. A knowledge base (for example `docs/security/payment-service-context.md`) supplies architecture and policy for a scan.
- **Seeding.** Skills `$codex-security:threat-model` (short form `$threat-model`) and `$codex-security:define-security-policy` create drafts. If no threat model is specified, Codex regenerates one for every security review. Check assumptions that code reading cannot confirm. Update the model when entry points, trust boundaries, or privileged operations move. The post uses Backstage's threat model (host separation is not a security boundary if the catalog plugin can reach the auth plugin's database) and Apache Superset's `SECURITY.md` (async jobs add no data access of their own) as examples.
- **Code Review versus Security Review.** Code Review is broad engineering review. Security Review is a deeper pass on the same PR for authn and authz bypass, cross-tenant access, injection and unsafe parsing, and sensitive data exposure.
- **Thresholds.** Auto-review reporting default is High (High and Critical posted). Manual review default is Medium. Path overrides change the minimum severity per path: lower for authentication, payments, cryptography, CI workflows, infrastructure; higher for noisy areas.
- **Desktop.** The security tab (scan type "Changes") or `$codex-security:security-diff-scan`.
- **CLI.** `npx @openai/codex-security scan <repo> --working-tree --base HEAD --knowledge-base <file> --output-dir <dir>` for local work. `scan <repo> --diff <base> --head HEAD ...` for a PR. Output files: `report.md`, `scan-manifest.json`, `findings.json`, `coverage.json`. `--path` repeats for component assessments. `--diff` and `--path` cannot be combined. Import GitHub code-scanning alerts with `import github <owner/repo> --format json`, then `validate <alerts.json>`.
- **GitHub Action** `openai/codex-security`, pinned by commit SHA. Example weekly workflow: `workflow_dispatch` plus cron `23 7 * * 1`, `permissions: contents: read`, `actions/checkout` with `persist-credentials: false`, a Linux sandbox setup step (`bubblewrap`, AppArmor profile `bwrap-userns-restrict`), key from secret `CODEX_SECURITY_API_KEY`.
- **Dependency workflow.** Trigger on `pull_request` for `package.json` and `package-lock.json`. Run only when the PR head repo equals the base repo (no forks). Install with `--ignore-scripts`. Full repository scan with `--fail-on-severity high`. Upload results with `retention-days: 7`.
- **Dependabot triage.** Skill `$codex-security:triage-finding` checks reachability and exploitability and returns a ledger with a verdict per alert. Superset example: a webpack-dev-server advisory (`GHSA-f5vj-f2hx-8m93`) was judged not affected because the lockfile resolved version 5.2.6. The post says to confirm what is actually installed before you close an alert.
- Start with a few critical repositories, review how the agent reasons with your context, then expand.

## Practical takeaways

- Commit `docs/security/threat-model.md` and a `SECURITY.md` with invariants and severity rules before you turn on automatic review.
- Set auto-review to High and manual review to Medium. Lower the threshold for auth, payments, crypto, and CI paths.
- Run the CLI on the working tree before a PR, and on `--diff` in CI.
- Pin the GitHub Action by commit SHA. Use `contents: read`, `persist-credentials: false`, and no fork PRs.
- Install the scanner with `--ignore-scripts` in CI.
- Use `--fail-on-severity high` to fail the build on high findings.
- Verify installed versions yourself before you dismiss a Dependabot alert on an AI verdict.
- Own the monorepo scope mapping. Adding Codex does not configure it.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]], [[dependabot]]

## Concepts

[[secure-code-review]], [[threat-modeling]], [[ai-vulnerability-discovery]], [[ci-cd-security]], [[dependency-management]], [[vulnerability-management]], [[static-analysis]]

## Notable claims & data

- No effectiveness figures. The post shows setup and defaults.
- The example workflows use model `gpt-5.6-sol` with `effort: high` and prompts labelled "GPT-6.1 Sol · Extra High". These labels are as printed in the post.

## Connections

- Anthropic equivalent: [[anthropic-llms-secure-source-code]] and [[anthropic-securing-ai-native-sdlc]].
- Companion review feature: [[openai-codex-code-review-rules]].
- Related manifest sources: [[openai-codex-security]], [[openai-codex-security-github-action-readme]].
