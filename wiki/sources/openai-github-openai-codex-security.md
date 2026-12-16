---
title: "GitHub: openai/codex-security (CLI, TypeScript SDK, GitHub Action)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: unknown
source_url: https://github.com/openai/codex-security
source_path: raw/openai-github-openai-codex-security.md
source_id: S231
publisher: OpenAI (GitHub)
evidence: docs
edition: live repository README as of 2026-12-16 (Apache-2.0)
models: []
as_of:
status:
superseded_by: []
tags: [codex-security, cli, sdk, github-action, sarif, open-source]
---

# GitHub: openai/codex-security

> The open-source repository and README for the Codex Security CLI (`cs`), TypeScript SDK (`@openai/codex-security`), and GitHub Action.

## Summary

The README documents how to install the CLI, run scans, export results, and run scheduled scans in GitHub Actions. It lists the commands (`cs login`, `cs scan`, `cs policy`, `cs export`), scan modes (Standard and Deep), the SDK call, and storage behavior. It says reports can contain source code and credentials. It supports several model providers. The text states product behavior and gives no performance numbers.

## Key points

- Install: `npm install --global @openai/codex-security`, then `cs login`, then `cs scan .`. Needs Node.js 22.13.0 or later (also 24.x, 26.x) and Python 3.10 or later.
- Scope options: `--path`, `--exclude-path`, `--diff origin/main`, `--mode deep`, `--max-time`. Deep scans repeat Standard scans and merge related findings.
- Outputs: a Markdown report, a scan manifest (scope and exclusions), threat models, SARIF, JSON, CSV, and links to Linear, Jira, GitHub, and ServiceNow.
- `cs policy .` drafts a `SECURITY.md` outside the repository for review.
- GitHub Action: secret `CODEX_SECURITY_API_KEY`, a weekly workflow, a commit SHA to pin, and an estimated $5 limit per scan in the example.
- CI authentication: `OPENAI_API_KEY` or `CODEX_API_KEY`. Providers: OpenAI, Amazon Bedrock, OpenRouter, Fireworks AI.
- The local `serve` command and dashboard are no longer available.

## Practical takeaways

- Start with `cs scan . --diff origin/main` on a feature branch to check changes only. Then try a full scan on one service.
- In the Action workflow, pin the Action to a reviewed commit SHA (replace `REPLACE_WITH_REVIEWED_COMMIT`). Store the API key as a repository secret.
- Set a per-scan cost limit. The example uses about $5 and warns that running requests can exceed it.
- Treat reports and logs as sensitive. They can hold source code and credentials. Do not attach them to public issues.
- Keep threat-model and architecture documents outside the repository if they are sensitive. The README says to copy only `SECURITY.md` into the repository.
- Export SARIF to your code-scanning tool so findings appear next to CodeQL results.
- Keep `CODEX_SECURITY_STATE_DIR` stable so scan history and deduplication persist.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]], [[codeql]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[ci-cd-security]], [[secrets-management]], [[vulnerability-management]]

## Notable claims & data

- `docs`: behavior statements only. Star and fork counts (about 14.8k and 1.2k) are as of capture.
- The README says reports "can contain source code, credentials, and vulnerability details".
- The README says some requests and protected findings need Trusted Access for Cyber.

## Connections

Command-line side of [[openai-codex-security]] (docs overview). Action details: [[openai-codex-security-github-action-readme]]. Product history: [[openai-introducing-aardvark-openai-s-agentic-security-researcher]] and [[openai-codex-security-now-research-preview]].
