# GitHub: openai/codex-security (CLI, TypeScript SDK, GitHub Action) — OpenAI (raw capture)

> Source: https://github.com/openai/codex-security
> Publisher: OpenAI (GitHub) · Date: undated (live repository, captured 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; repository page and README read in full; the `docs/` folder and source code not read). Condensed paraphrase.

## Repository facts (at capture)

- Description: OpenAI's Codex Security CLI and TypeScript SDK for finding, validating, and fixing security vulnerabilities. npm package `@openai/codex-security`. License Apache-2.0. About 14.8k stars, 1.2k forks, 2,913 commits on `main`.
- Top-level folders: `.devcontainer`, `.github`, `docker`, `docs`, `evals`, `examples`, `github-action`, `plugins/codex-security`, `sdk`. Files include `AGENTS.md`, `SECURITY.md`, `action.yml`, `Dockerfile`, `compose.apparmor.yaml`, `compose.runner.yaml`, `compose.yaml`, `CHANGELOG.md`.

## What it does (README, Features)

- Scan a repository, selected paths, or Git changes. Deep scans repeat Standard scans and merge related findings and keep the original observations.
- Validate findings, generate patches, and verify fixes.
- Draft a `SECURITY.md` policy and save threat models for review.
- Review scan history, classify severity with your own rubric, suggest owners from source code and Git history.
- Preview third-party findings and save them locally; publish supported report formats to Codex Security Cloud.
- Track findings in Linear, Jira, or GitHub; export as SARIF, JSON, or CSV. Run across repositories, in CI, or in containers.

## Use in Codex

- Open the repository in a Codex session with the Codex Security plugin enabled and ask for a scan, for example focused on authentication and authorization, and ask for the saved report, source evidence, and coverage limits. The scan manifest records scope and exclusions.

## Quick start

- Requirements: Node.js 22.x (22.13.0 or later), 24.x, or 26.x; Python 3.10 or later (3.10 also needs `tomli`).
- Commands: `npm install --global @openai/codex-security`, then `cs login`, then `cs scan .`. `cs` and `codex-security` are the same CLI; or use `npx @openai/codex-security`. `cs scans show` returns to the last scan.
- Reports and logs can contain source code, credentials, and vulnerability details, so review before sharing.
- In CI, set `OPENAI_API_KEY` or `CODEX_API_KEY` in the scan process environment. Headless machines can use device or SSH login.

## Scan options

- `cs scan . --path src --path tests` (selected paths); `--exclude-path examples/`; `--diff origin/main` (committed changes from a base revision to HEAD); `--mode deep`; `--max-time 15` (advisory 15-minute budget for Standard scans; limits discovery time in Deep Scan).
- A separate model can be chosen for patching. Scans read root and component `SECURITY.md` guidance. Some requests and protected findings need Trusted Access for Cyber; with bundled Codex, scans request "Daybreak Blue" when the model offers it.

## TypeScript SDK

- `npm install @openai/codex-security`; use `new CodexSecurity()`, `security.run("/path/to/repository")`, read `result.reportPath`, and call `security.close()`.

## Other README sections

- Cloud findings: with Codex Security Cloud access, `$cloud-findings` reads findings, reports, assignment and verification records, and scan status in Codex desktop or the Codex CLI.
- `cs policy .` drafts a new or revised `SECURITY.md` (option `--path services/api`, `--knowledge-base architecture.md`). The draft saves outside the repository; the user copies only `SECURITY.md` into place, and keeps architecture and threat-model documents outside the repository. Preserve existing vulnerability-reporting instructions.
- `cs export --scan SCAN_ID --artifact threat-model --output threatmodel.md` exports a saved threat model. Findings and SARIF export for CI; ServiceNow export exists.
- GitHub Actions: add the secret `CODEX_SECURITY_API_KEY`; copy the weekly workflow to `.github/workflows/codex-security.yml` and replace `REPLACE_WITH_REVIEWED_COMMIT` with a reviewed distribution commit SHA from an Action release; run it manually from Actions. The example reports findings without failing the job and sets an estimated $5 limit per scan (running requests can exceed it).
- Containerized bulk scans use the Docker Compose configuration, keeping results and sign-in between runs.
- Findings are stored locally; deduplicate or publish to a custom endpoint with `publish scan --to custom` and `--findings-url`. The local `serve` command and browser dashboard are no longer available. Keep `CODEX_SECURITY_STATE_DIR` stable to retain history.
- Providers: OpenAI, Amazon Bedrock (AWS credentials), OpenRouter, Fireworks AI.
