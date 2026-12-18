---
title: Scan your codebase for vulnerabilities (Claude Security plugin)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: living (read 2026-12-16)
source_url: https://code.claude.com/docs/en/claude-security
source_path: raw/anthropic-scan-codebase-vulnerabilities.md
source_id: S232
publisher: Anthropic (Claude Code docs)
evidence: docs
edition: Claude Security plugin 0.13.1 or later, read 2026-12-16
tags: [claude-code, claude-security, vulnerability-scan, ai-vulnerability-discovery, ai-patching]
---

# Scan your codebase for vulnerabilities (Claude Security plugin)

> Anthropic's docs for a Claude Code plugin that runs a multi-agent vulnerability scan, verifies each finding with separate agents, and drafts patches that you review and apply.

## Summary

The plugin scans a whole repository or only a set of changes. Agents map the architecture, hunt for bugs, and then independent verifier agents check every finding before it reaches the report. The report comes in Markdown, JSONL, and SARIF 2.1.0 (with CWE categories). The plugin can then draft patches. A separate reviewer agent must vouch that each patch fixes only its finding, adds no new vulnerability, and leaves other behavior unchanged. The plugin never applies a patch by itself. The docs state that scans are nondeterministic. They give no detection rates.

## Key points

- Install: `/plugin install claude-security@claude-plugins-official`. Run with `/claude-security` in a session, with `claude-security` in a shell, or as a GitHub Actions job.
- Scan effort levels: `low` (no architecture map), `medium` (default), `high` (more hunting). Verification is the same at all three.
- Output files: `CLAUDE-SECURITY-RESULTS.md`, `.jsonl`, `.sarif`, and `CLAUDE-SECURITY-REVISION-<commit>.json`. The directory has its own `.gitignore`.
- Findings appear only after independent verifier agents check them. Two scans of the same code can differ.
- Patches go to `patches/F<n>.patch` with a note. Apply each with `git apply` in its own pull request.
- `/claude-security triage results.sarif` checks findings from another scanner. The docs warn that triage may reject a real finding that has a short description.
- `/claude-security:threat-model` and `/claude-security:attack-surface-analysis` add a threat model file and an attack surface report.
- The shell command runs in a Linux-only sandbox (kernel 5.19 or later). It does not load the repo's `.claude/` settings or hooks, so deny rules there do not apply.
- The GitHub Actions job suits repositories where you trust everyone who can push. Fork PRs fail by default. Draft and Dependabot PRs pass with no scan.
- Provider support: Anthropic plan or API, Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry.

## Practical takeaways

- Start a scan from a clean tree: commit or run `git stash -u`, so patches apply cleanly.
- Scan one area at a time on a large repo (API layer, authentication code). Use `high` effort for the most sensitive areas.
- Upload `CLAUDE-SECURITY-RESULTS.sarif` to GitHub code scanning so findings join your existing triage.
- Give the scan a threat model file and up-to-date `SECURITY.md`, but only facts you trust. A wrong statement can hide a vulnerability.
- Run `git status` after a patch job, then review each patch like any other pull request, with tests.
- In GitHub Actions, use a dedicated credential with a spend limit, a GitHub-hosted runner, and a repository where all pushers are trusted. Pin the plugin by commit hash.
- Do not run the job on public repos if findings could disclose a live vulnerability. Scan in a session instead.
- Keep your existing static analysis and dependency scanners. The docs say the plugin complements them.
- Schedule repeat scans, because results vary run to run.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[static-analysis]], [[secure-code-review]], [[ci-cd-security]], [[threat-modeling]], [[agent-sandboxing]], [[vulnerability-management]]

## Notable claims & data

- Anthropic says independent verification keeps reports "short and worth reading". It gives no false-positive rate.
- The docs state that the shell command with `--no-sandbox` runs in auto mode with the user's access. This is a trust boundary to note.
- Plugin versions: 0.13.1 or later for the documented commands; the Actions workflow pins version 0.13.0.
- The page links to a managed product, Claude Security (Enterprise plan), that runs scans on Claude Mythos. This page does not describe that product in detail.

## Connections

- Companion to [[anthropic-catch-security-issues-as-claude-writes-code]] and [[anthropic-code-review]].
- Related to [[anthropic-claude-code-security-review]] and [[anthropic-claude-code-github-actions]].
- Compare with [[openai-codex-security]] and [[openai-codex-security-now-research-preview]], which cover a similar scan-and-patch workflow.
- Related to [[anthropic-bash-sandboxing-overview]] for sandbox background.
