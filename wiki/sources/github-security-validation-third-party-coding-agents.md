---
title: Security validation for third-party coding agents
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: 2026-06-09
source_url: https://github.blog/changelog/2026-06-09-security-validation-for-third-party-coding-agents/
source_path: raw/github-security-validation-third-party-coding-agents.md
source_id: S134
publisher: GitHub Changelog
evidence: docs
edition: GitHub feature, generally available 2026-06-09
tags: [github, coding-agents, codeql, secret-scanning, advisory-database, copilot]
---

# Security validation for third-party coding agents

> A GitHub changelog entry: code written by third-party coding agents such as Claude and OpenAI Codex now gets automatic CodeQL, dependency, and secret scanning checks, as Copilot cloud agent code already did.

## Summary

When a third-party coding agent writes code in a repository on GitHub, GitHub now runs three checks. CodeQL looks for vulnerabilities. New dependencies are compared with the GitHub Advisory Database. Secret scanning looks for API keys and tokens. If a check finds a problem, the agent tries to fix it before it finalizes the pull request. The feature is on by default, follows the repository's Copilot settings, and does not need a GitHub Advanced Security license. GitHub says the Copilot version has "proactively prevented hundreds of potential security leaks and vulnerabilities" since 2025-10-28. That figure is GitHub's own count, and the post gives no method.

## Key points

- Applies to third-party agents that work in the repository, named as Claude and OpenAI Codex.
- Checks: CodeQL, Advisory Database check of new dependencies, secret scanning.
- The agent attempts to resolve findings before the PR is finalized.
- On by default. Settings are under the repository's Copilot agent settings (built-in code quality and security validation tools).
- No GitHub Advanced Security license is needed.
- The post gives no detection rates, and does not say what happens if the agent cannot fix a finding.

## Practical takeaways

- Check the repository's Copilot agent settings and confirm the validation tools are on for every repository where agents open PRs.
- Keep your own required CI checks (CodeQL or other SAST, dependency review, secret scanning with push protection) as merge gates. Do not rely on the agent's self-fix step as the gate.
- Review PRs from agents as you review human PRs, including changes to workflow files and dependency manifests.
- Count agent-opened PRs and findings per month to learn whether the checks catch real issues in your code.

## Entities

[[github]], [[codeql]], [[claude-code]], [[codex]], [[openai]], [[anthropic]].

## Concepts

[[ai-generated-code-risks]], [[static-analysis]], [[secrets-management]], [[dependency-management]], [[secure-code-review]], [[coding-agent-security]].

## Notable claims & data

- GitHub reports "hundreds" of prevented leaks and vulnerabilities since 2025-10-28 for Copilot cloud agent. This is a `docs`-page statement of a vendor count without method.
- Introduced 2026-06-09. Version scope: GitHub's current behavior as of that date.

## Connections

- Complements [[openai-codex-security-github-action-readme]] and [[openai-codex-github-action]], which run agents and scanners inside Actions.
