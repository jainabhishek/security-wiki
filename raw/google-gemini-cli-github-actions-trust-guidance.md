# Gemini-CLI Specific GitHub Actions (GHA) Trust Guidance — Google run-gemini-cli repo (raw capture)

> Source: https://github.com/google-github-actions/run-gemini-cli/blob/main/docs/trust-guidance.md
> Publisher: Google (google-github-actions/run-gemini-cli repository) · Date: undated (file on `main`, 32 lines)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full file read) (condensed).

## Overview

- The file lists security settings for running Gemini CLI in GitHub Actions. Version `0.39.1` adds security controls for Gemini CLI in headless mode.
- In CI, decide whether the workflow handles trusted or untrusted data. Then set the environment variable `GEMINI_CLI_TRUST_WORKSPACE`.

## 1. Decide whether the workflow processes untrusted data

| Data trust level | Required action |
|---|---|
| Fully trusted (for example, input from high-trust collaborators, code or prompts from repo owners) | Set `GEMINI_CLI_TRUST_WORKSPACE=true` in the workflow. |
| Untrusted (for example, GitHub issues or pull requests from non-collaborators) | Harden the workflow with the guidance below, then set the variable. |

## 2. Permissions and least privilege

- Grant only the minimum privileges the task needs.
- Set minimal `GITHUB_TOKEN` permissions, for example `issues: read`. Even permissions that look scoped down, such as `actions: write`, can be a risk. The file links GitHub's guide to modifying token permissions.
- Limit credential permissions so a stolen credential does little harm (links GitHub's secrets guidance).
- Prefer workflows that a maintainer starts on purpose (manual trigger), not workflows that run on forks, so untrusted content is not processed automatically. Links GitHub's "secure use" reference for Actions.

## 3. Tool and command allow-listing

- For untrusted data, you must strictly limit which tools Gemini CLI can run.
- Prefer a minimal tool set: `list_directory`, `read_file`, `grep_search`.
- Allow-list shell commands only when needed, and be careful with commands that have dangerous functions.
- The repository's example workflows show current controls.
