# claude-code-security-review (GitHub Action) — Anthropic (raw capture)

> Source: https://github.com/anthropics/claude-code-security-review
> Publisher: Anthropic (github.com/anthropics) · Date: last push 2026-02-11 (per manifest); repository page read 2026-12-16
> Pages read: the repository page, plus `README.md` and `action.yml` from raw.githubusercontent.com (main branch).
> Captured: 2026-12-16 via `tools/fetch_text.py` and `curl` for the raw README (condensed paraphrase). Repository facts at read time: MIT license, 7.4k stars, 848 forks, 30 commits.

## What it is

- A GitHub Action that uses Claude (through Claude Code) to review pull request changes for security vulnerabilities. Anthropic's blog post "automate security reviews with Claude Code" gives background.
- Features: AI-powered analysis; diff-aware scanning (PRs analyze only changed files); PR comments; contextual understanding beyond pattern matching; works with any language; false-positive filtering.

## Quick start (workflow shape)

- File `.github/workflows/security.yml`, workflow name "Security Review", trigger `pull_request`.
- Permissions: `pull-requests: write` (for comments) and `contents: read`.
- Steps: `actions/checkout@v4` with `ref: ${{ github.event.pull_request.head.sha || github.sha }}` and `fetch-depth: 2`; then `anthropics/claude-code-security-review@main` with `comment-pr: true` and `claude-api-key: ${{ secrets.CLAUDE_API_KEY }}`.

## Security considerations (stated by the README)

- The action is not hardened against prompt injection and should review only trusted pull requests.
- Recommended repository setting: "Require approval for all external contributors", so workflows run only after a maintainer reviews the PR.

## Inputs and outputs

- `claude-api-key` (required): needs to be enabled for both the Claude API and Claude Code.
- `comment-pr` (default `true`); `upload-results` (default `true`); `exclude-directories` (comma-separated).
- `claude-model`: default `claude-opus-4-1-20250805` (README says it defaults to Opus 4.1).
- `claudecode-timeout`: default `20` minutes.
- `run-every-commit` (default `false`): skips the cache check. Warning: may raise false positives on PRs with many commits.
- `false-positive-filtering-instructions` and `custom-security-scan-instructions`: paths to text files.
- Outputs: `findings-count`, `results-file` (path to the results JSON).

## How it works

- Code layout under `claudecode/`: `github_action_audit.py` (main script), `prompts.py`, `findings_filter.py`, `claude_api_client.py` (used for false-positive filtering), `json_parser.py`, tests, and `evals/` (tooling to test on arbitrary PRs).
- Workflow: analyze the diff; review changes in context; generate findings with explanations, severity ratings, and remediation advice; filter false positives.

## Vulnerability classes listed

- Injection (SQL, command, LDAP, XPath, NoSQL, XXE); authentication and authorization (broken authentication, privilege escalation, IDOR, bypass logic, session flaws); data exposure (hardcoded secrets, sensitive data in logs, PII); cryptographic issues; input validation (including buffer overflows); business logic (race conditions, TOCTOU); configuration (insecure defaults, missing security headers, permissive CORS); supply chain (vulnerable dependencies, typosquatting); code execution (deserialization, pickle, eval); XSS.
- Default exclusions: denial of service, rate limiting, memory or CPU exhaustion, generic input validation without proven impact, open redirects. Users can tune the filter.
- The README claims benefits over traditional SAST: understands semantics and intent, lower false positives, detailed explanations, customization. These are Anthropic's claims with no measurement in the README.

## Claude Code `/security-review`

- Claude Code ships a `/security-review` slash command with the same analysis for pending changes. To customize it, copy `security-review.md` from this repository's `.claude/commands/` into your project's `.claude/commands/` and edit it.
- Custom scan and filtering instructions: see the `docs/` folder.
