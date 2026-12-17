---
title: Gemini CLI GitHub Actions trust guidance
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google (google-github-actions/run-gemini-cli maintainers)
date: undated
source_url: https://github.com/google-github-actions/run-gemini-cli/blob/main/docs/trust-guidance.md
source_path: raw/google-gemini-cli-github-actions-trust-guidance.md
source_id: S143
publisher: Google (run-gemini-cli repository)
evidence: docs
edition: Gemini CLI 0.39.1 and later (headless-mode controls)
tags: [gemini-cli, github-actions, ci-cd, untrusted-input, least-privilege]
---

# Gemini CLI GitHub Actions trust guidance

> A one-page Google guide that says how to run Gemini CLI safely in GitHub Actions, based on whether the workflow reads trusted or untrusted data.

## Summary

Gemini CLI 0.39.1 adds trust controls for headless (CI) mode. The guide tells you to decide whether a workflow processes trusted or untrusted data. If all input comes from repo owners or high-trust collaborators, set `GEMINI_CLI_TRUST_WORKSPACE=true`. If any input comes from non-collaborators (issues or pull requests), harden the workflow first, then set the variable. Hardening has two parts: least-privilege tokens and credentials, and a short allow-list of tools. The page states how the product behaves, so the label is `docs`.

## Key points

- Environment variable: `GEMINI_CLI_TRUST_WORKSPACE=true` marks the workspace trusted. Do not set it for untrusted input until the workflow is hardened.
- Untrusted examples: GitHub issues or pull requests from non-collaborators.
- Set minimal `GITHUB_TOKEN` permissions, for example `issues: read`. Even "downscoped" permissions such as `actions: write` can be risky.
- Limit credential permissions to reduce harm from theft.
- Prefer manually triggered workflows that a maintainer starts on purpose. Avoid automatic runs on forks.
- For untrusted data, use a minimal tool set: `list_directory`, `read_file`, `grep_search`. Allow-list shell commands only if needed.

## Practical takeaways

- For each workflow that runs an AI agent, write down who can supply the input. Treat issue text, pull request text, and fork code as untrusted.
- In every such workflow, set a `permissions:` block with the least access, for example `issues: read`. Do not give `actions: write` or `contents: write` unless the task needs it.
- Start agent workflows by manual dispatch or by a maintainer label, not on every opened issue or fork pull request.
- Give an agent that reads untrusted text only read-only tools. Remove shell access, or allow-list exact commands.
- Keep long-lived secrets out of agent workflows. Use short-lived tokens with narrow scope.
- Re-read the guide when you upgrade Gemini CLI. The controls are tied to versions (0.39.1 and later).

## Entities

[[gemini-cli]] · [[google]] · [[github]]

## Concepts

[[ci-cd-security]] · [[coding-agent-security]] · [[agent-permissions-and-approvals]] · [[prompt-injection]] · [[repository-access-control]] · [[secrets-management]]

## Notable claims & data

- Version `0.39.1` introduced the headless-mode security controls, per the guide.
- The guide gives no measurements.

## Connections

- Matches the untrusted-input rules in [[github-s-agentic-security-principles-make-ai]] (only write-access users can trigger the agent) and the injection results in [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], which studies AI agents in CI/CD pipelines.
