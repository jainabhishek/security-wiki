# Update to Gemini CLI and run-gemini-cli Trust Model (GHSA-wpqr-6v78-jr5g) — Google (raw capture)

> Source: https://github.com/google-github-actions/run-gemini-cli/security/advisories/GHSA-wpqr-6v78-jr5g
> Publisher: Google (GitHub security advisory, google-github-actions/run-gemini-cli) · Date: 2026-04-24
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says WebFetch; the Python fetcher worked.

Published by GitHub user `bdmorgan`. Severity: Critical, CVSS 10.0, vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`. The advisory page says "No known CVE" (the manifest title names CVE-2026-12537; this page does not). Weaknesses: CWE-20, CWE-77, CWE-78, CWE-200. Finders credited: Elad Meged (Novee Security) and Dan Lisichkin (Pillar Security research team), through Google's Vulnerability Rewards Program.

## Packages and versions

- `@google/gemini-cli` (npm): affected `< 0.39.1` and `< 0.40.0-preview.3`; patched `0.39.1` and `0.40.0-preview.3`.
- `google-github-actions/run-gemini-cli` (GitHub Action): affected `< 0.1.22`; patched `0.1.22`.

## Summary of the change

Gemini CLI and the `run-gemini-cli` Action now harden workspace trust and tool allowlisting, mainly for untrusted environments such as GitHub Actions. The update is a breaking change for headless (non-interactive) use.

## Details

- Folder trust in headless mode. Earlier versions automatically trusted workspace folders in CI (headless) when loading configuration and environment variables. If the CLI ran on untrusted folder content, for example a CI workflow that reviews user-submitted pull requests, malicious environment variables in the local `.gemini/` directory could give remote code execution. Now headless mode matches interactive mode: a folder must be explicitly trusted before configuration files such as `.env` load. Pipelines that relied on automatic trust fail to load workspace settings until they use explicit trust.
- Tool allowlisting under `--yolo`. Earlier versions ignored fine-grained tool allowlists in `~/.gemini/settings.json` (for example `run_shell_command(echo)`) when `--yolo` was set, so the allowlist effectively allowed any command. With untrusted input (for example a workflow that triages user-submitted issues) and an allowlist permitting `run_shell_command`, prompt injection could give remote code execution. From `0.39.1` the policy engine evaluates the allowlist under `--yolo`. Workflows that relied on the old behavior may fail silently until allowlists are adjusted.

## Impact and required action

- Only headless use is affected. All Gemini CLI GitHub Actions are affected. Review each workflow.
  1. For trusted inputs (for example PRs from trusted collaborators): set `GEMINI_TRUST_WORKSPACE: 'true'` in the workflow.
  2. For untrusted inputs: follow the hardening guidance in the `run-gemini-cli` repository, then set the environment variable.
- By default the Action runs the latest `gemini-cli`. A workflow that pins `gemini_cli_version` should upgrade to a patched version and audit its settings.
