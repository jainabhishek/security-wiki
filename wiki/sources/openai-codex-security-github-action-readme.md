---
title: Codex Security GitHub Action README
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated (live repository file, read 2026-12-16)
source_url: https://github.com/openai/codex-security/blob/main/github-action/README.md
source_path: raw/openai-codex-security-github-action-readme.md
source_id: S094
publisher: OpenAI (GitHub)
evidence: docs
edition: main branch at 2026-12-16; Action pinned by `action-vX.Y.Z` release commit
models: ["gpt-5.6-sol"]
as_of: 2026-12-16
tags: [codex-security, github-actions, sast-ai, sarif, ci, pull-request]
---

# Codex Security GitHub Action README

> The usage guide for the `openai/codex-security` GitHub Action, which runs AI vulnerability scans on a repository or on pull request diffs and can block merges by severity.

## Summary

The README explains how to run Codex Security in GitHub Actions. It gives a weekly repository-scan workflow and a pull-request diff workflow. It lists the inputs, outputs, exit codes, and report formats (job summary, annotations, JSON, SARIF). The Action defaults to the OpenAI provider and the model `gpt-5.6-sol` (the page prints this name). It also supports Amazon Bedrock (through GitHub OIDC), OpenRouter, and Fireworks. Findings are report-only unless you set `fail-on-severity`. A large part of the page covers how to make the pull-request check trustworthy as a merge gate.

## Key points

- Pin the Action to a reviewed full commit SHA, and pin `actions/checkout` by SHA with `persist-credentials: false`.
- Weekly repository scan example: cron `23 7 * * 1`, `scope: repository`, `effort: high`, `max-cost: "5"`, `fail-on-severity: none`.
- PR scan example: `scope: diff`, `fail-on-severity: high`, `fetch-depth: 0`, fork PRs skipped. The required check is named `Codex Security / <target-branch>`.
- The README says the example check alone cannot prove that the current merge diff was scanned. GitHub can reuse a passing head check after a base-only update, so a separate merge-time freshness gate is needed.
- A same-named check from another writable branch can mimic the required check. The README advises an organization ruleset that requires a workflow from a protected ref. Code owner approval of `.github/workflows/` and `CODEOWNERS` does not cover this.
- `pull_request_target` and `workflow_run` are not supported. The README warns against running untrusted PR code with scan or publish credentials under `pull_request_target`.
- Exit codes: `0` completed and passed; `1` completed and policy failed; `2` failed. A refusal or API cybersecurity safety block aborts the scan and fails the job even with `fail-on-severity: none`.
- A completed scan "does not certify" that every vulnerability was found. Deferred review items and scope exclusions appear in the review notes only.
- Sandbox: the Action checks that the Codex sandbox starts before it uses the credential. It installs `bubblewrap`, `apparmor-profiles`, and the `bwrap-userns-restrict` profile on GitHub-hosted Ubuntu 24.04. Self-hosted runners and job containers must supply their own.
- SARIF split-job pattern: one job scans (holds the inference key) and stages SARIF; another job with only `security-events: write` uploads it. The README states that a compromised scanner can still falsify findings.
- Bedrock path: GitHub OIDC assumes an AWS role; temporary credentials go only to the scan step; the trust policy must limit repository and branches.
- Reports can hold source code and vulnerability details. Anyone with repository read access can download uploaded artifacts. Default retention is 7 days.

## Practical takeaways

- Start with `fail-on-severity: none` on a weekly scheduled scan, review the output for a few weeks, then set a threshold on PRs (the example uses `high`).
- Set `max-cost` (the example uses `"5"` USD) and a job `timeout-minutes`. The cost limit can be exceeded by in-flight requests.
- Pin the Action and every other action by commit SHA. Run a dry run in a separate non-required job when you change the pin.
- Store the API key as a repository secret. Do not expose it to jobs that run untrusted code. Add it as a Dependabot secret if you scan Dependabot PRs.
- Require the `Codex Security / <target-branch>` check in branch protection, and add a ruleset that requires the workflow from a protected ref.
- Keep `upload-artifacts` off unless you need it, and restrict who can read artifacts, because reports contain source and vulnerability details.
- Do not treat a green scan as proof of no bugs. Pair it with [[static-analysis]] such as CodeQL.
- On self-hosted runners, set up the sandbox yourself, including the AppArmor profile.

## Entities

[[codex-security]], [[openai]], [[codex]], [[github]], [[aws]], [[codeql]].

## Concepts

[[ai-vulnerability-discovery]], [[ci-cd-security]], [[secure-code-review]], [[static-analysis]], [[repository-access-control]], [[agent-sandboxing]], [[secrets-management]].

## Notable claims & data

- Default model in the Action: `gpt-5.6-sol`. Default `effort` input: `xhigh` (examples set `high`).
- Report limits: 10 diagnostics, 30 findings in the summary (58,000-byte budget), 50 annotations.
- `max-time-hours` for Deep mode: more than 0 and at most 96. Default is the CLI default of 96 hours.
- This page is `docs`: it states how the Action behaves. It reports no detection-rate data.

## Connections

- Companion to [[openai-codex-github-action]], which covers the general Codex Action rather than the security scanner.
- Same sandbox ideas as [[openai-inside-the-codex-sandbox]] and [[geminicli-sandboxing-gemini-cli]].
