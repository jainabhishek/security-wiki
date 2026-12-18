---
title: "Update to Gemini CLI and run-gemini-cli Trust Model (GHSA-wpqr-6v78-jr5g)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google (published by GitHub user bdmorgan); finders Elad Meged (Novee Security) and Dan Lisichkin (Pillar Security)
date: 2026-04-24
source_url: https://github.com/google-github-actions/run-gemini-cli/security/advisories/GHSA-wpqr-6v78-jr5g
source_path: raw/google-update-gemini-cli-run-gemini-cli-trust.md
source_id: S110
publisher: Google (run-gemini-cli GitHub advisory)
evidence: vendor-claim
edition: "@google/gemini-cli 0.39.1 and 0.40.0-preview.3; run-gemini-cli 0.1.22"
models: []
as_of:
status:
superseded_by: []
tags: [gemini-cli, github-actions, folder-trust, yolo, headless, advisory]
---

# Update to Gemini CLI and run-gemini-cli Trust Model (GHSA-wpqr-6v78-jr5g)

> A critical GitHub advisory (CVSS 10.0) in which Google fixes two ways that Gemini CLI could run attacker code in CI: automatic folder trust in headless mode, and ignored tool allowlists under `--yolo`.

## Summary

Google reports that Gemini CLI in headless mode, as in GitHub Actions, trusted the workspace folder without asking. If a workflow ran the CLI on a pull request from an outsider, a `.gemini/` directory with malicious environment variables could run code. Separately, `--yolo` mode ignored the fine-grained tool allowlist, so a prompt-injected issue or PR could reach `run_shell_command`.

The fix makes headless mode require explicit trust and makes the policy engine apply tool allowlists under `--yolo`. The fix breaks some workflows, and Google says some may fail silently. This is the vendor's own advisory, so the label is `vendor-claim`.

## Key points

- Affected: `@google/gemini-cli` below `0.39.1` and below `0.40.0-preview.3`; `run-gemini-cli` below `0.1.22`.
- Fixed: `0.39.1`, `0.40.0-preview.3`, and `0.1.22`.
- Severity: Critical, CVSS 10.0 (`AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`). Weaknesses: CWE-20, CWE-77, CWE-78, CWE-200.
- The advisory lists "No known CVE". The manifest title names a CVE number that this page does not show.
- New environment variable: `GEMINI_TRUST_WORKSPACE: 'true'` for workflows that run on trusted inputs.
- Workflows on untrusted input need the hardening guidance in the `run-gemini-cli` repository.

## Practical takeaways

1. Upgrade `@google/gemini-cli` to `0.39.1` or later and `run-gemini-cli` to `0.1.22` or later. If a workflow pins `gemini_cli_version`, change the pin.
2. Do not set `GEMINI_TRUST_WORKSPACE: 'true'` in any workflow that checks out or reads content from forks or outside contributors.
3. For workflows that triage issues or review outside PRs, use a strict `run_shell_command` allowlist, and do not allow arbitrary shell.
4. Do not use `--yolo` with untrusted input unless the allowlist is narrow and the runner is isolated.
5. Run agent workflows with a read-only `GITHUB_TOKEN` and no secrets in the job. Check out untrusted code in a separate job from the one that holds secrets.
6. Search your workflows for other AI agents that load config from the checked-out repository (`.gemini/`, `.claude/`, `.cursor/`), and apply the same trust rule.
7. Test workflows after the upgrade, because the changes can fail silently.

## Entities

[[gemini-cli]], [[google]], [[github]]

## Concepts

[[ci-cd-security]], [[agent-configuration-attacks]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[coding-agent-security]]

## Notable claims & data

- CVSS 10.0 base score, critical. The advisory is self-scored by the vendor.
- Reporters came through Google's Vulnerability Rewards Program.

## Connections

[[anthropic-configure-permissions]] describes the same trust issue for Claude Code (project settings and hooks that run before trust, and `claude -p` in untrusted repositories). [[anthropic-contain-claude-across-products]] reports three Claude Code vulnerabilities of the same class. [[google-gtig-ai-threat-tracker-agentic-threat-activity]] reports an attacker using agent settings files as a supply chain vector.
