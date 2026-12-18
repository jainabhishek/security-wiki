# Catch security issues as Claude writes code (security-guidance plugin) — Anthropic, Claude Code docs (raw capture)

> Source: https://code.claude.com/docs/en/security-guidance
> Publisher: Anthropic (code.claude.com) · Date: living docs (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole article read.

## Overview

- The `security-guidance` plugin makes Claude review its own code changes for common vulnerabilities and fix them in the same session. Examples: injection, unsafe deserialization, unsafe DOM APIs. It runs on its own after install.
- It is the in-session companion to Code Review (which runs on pull requests). It is available on all plans.

## Prerequisites

- Python 3.7 or later on `PATH`. The agentic commit review needs Python 3.10 or later; so do all model-backed reviews on a third-party provider (Amazon Bedrock, Google Cloud's Agent Platform). The plugin prefers `python3.13` down to `python3.10`, then `python3`, `python`, `py -3`.
- A git repository. The end-of-turn and commit reviews diff against git state and skip silently outside a repo. The per-edit check works anywhere.
- On first run the plugin makes a virtual environment under `~/.claude/security/` and installs the Claude Agent SDK. That needs `pip` and network access. If it fails, or Python is older than 3.10, the commit review falls back to a single-shot review (first-party auth) or skips (third-party provider).

## Install

- `/plugin install security-guidance@claude-plugins-official` in a terminal session. Choose user scope.
- Errors: `Marketplace "claude-plugins-official" not found` → `/plugin marketplace add anthropics/claude-plugins-official`. `Plugin "<name>" not found in marketplace ...` → `/plugin marketplace update claude-plugins-official`.
- Desktop SSH sessions: install on the remote machine and start a new session, because Desktop may not send a plugin's hooks to the remote host. VS Code: use Manage plugins. Cloud sessions do not load plugins from user settings.
- Team enablement: in `.claude/settings.json` set `"enabledPlugins": {"security-guidance@claude-plugins-official": true}`. Each teammate runs `claude plugin install security-guidance@claude-plugins-official --scope project` once per clone. Admins can set `enabledPlugins` in managed settings.

## Three review layers

1. On each file edit: a fast pattern match with no model call and no cost. Pattern categories: dynamic code execution (`eval(`, `new Function`, `os.system`, `child_process.exec`), unsafe deserialization (`pickle`), DOM injection (`dangerouslySetInnerHTML`, `.innerHTML =`, `document.write`), and edits under `.github/workflows/`. The warning goes into Claude's context for the next step. Each warning fires once per pattern per file per session.
2. At the end of each turn: a background model review of the git diff of everything the turn changed (edit tools, Bash, subagents). It covers authorization bypass, insecure direct object references, injection, SSRF, weak cryptography. It reviews up to 30 changed files per turn and fires at most three times in a row. Findings re-prompt Claude to fix them.
3. On each `git commit` or `git push` that Claude runs through its Bash tool: a deeper agentic review that reads callers, sanitizers, and related files to cut false positives. It does not review commits that you run from your own shell, including the `!` escape. It is capped at 20 per rolling hour. Duplicates of the end-of-turn findings do not re-prompt Claude.

## Independence and limits

- The reviewer is a separate Claude call with fresh context and a security-focused prompt. The per-edit check involves no model.
- None of the layers block writes or commits. Findings reach the writer as instructions. The review model can miss issues. Treat the plugin as one layer of defense in depth.

## Add your own rules (additive only)

- `.claude/claude-security-guidance.md`: plain-language threat model and checklist for the model-backed reviews. Example rules: do not log `customer_id` at INFO or above; routes under `/admin` must call `require_role("admin")` before any database read; use `crypto.timingSafeEqual` for token comparison. These are guidance, not guardrails. A rule that says to ignore a vulnerability class does not suppress findings. For hard enforcement, pair with a hook that blocks the edit or a CI check.
- `.claude/security-patterns.yaml` (also `.yml` and `.json`): per-edit pattern rules. Fields: `rule_name`, `reminder` (up to 1 KB), `regex` (Python regex), `substrings`, `paths` (globs, prefix project-relative patterns with `**/`), `exclude_paths`. Up to 50 custom rules. Regexes prone to catastrophic backtracking are skipped. YAML needs PyYAML to be importable; JSON works on any Python.
- Lookup paths, concatenated with a combined 8 KB cap for the guidance file: user `~/.claude/claude-security-guidance.md`; project `.claude/claude-security-guidance.md`; project local `.claude/claude-security-guidance.local.md` (add to `.gitignore`). Admins can push the user-scope file by device management.

## Usage cost

- Per-edit check: free. End-of-turn and commit reviews use model usage like any other request: roughly one review per turn that changes files and one deeper review per commit.
- Both reviews run on a Claude Opus model by default. `SECURITY_REVIEW_MODEL` picks the end-of-turn model; `SG_AGENTIC_MODEL` picks the commit review model.

## Disable

`ENABLE_PATTERN_RULES=0` (per-edit), `ENABLE_STOP_REVIEW=0` (end-of-turn), `ENABLE_COMMIT_REVIEW=0` (commit and push), `ENABLE_CODE_SECURITY_REVIEW=0` (all model-backed), `SECURITY_GUIDANCE_DISABLE=1` (whole plugin). `/plugin disable` and `/plugin uninstall` work in user scope. If a managed setting enabled it, `/plugin` refuses to disable or uninstall.

## How it is built

Entirely on hooks: `SessionStart` (bootstraps the Python environment), `UserPromptSubmit` (captures the working-tree baseline), `PostToolUse` on `Edit`, `Write`, `NotebookEdit` (per-edit match), `Stop` (end-of-turn review in background), `PostToolUse` on `Bash` filtered to `git commit` and `git push` (commit review). Source is in `anthropics/claude-plugins-official`, `plugins/security-guidance`.

## Where it fits

Stack: in session (this plugin); on demand single pass (`/security-review`, current branch changes only); on demand deep scan (Claude Security plugin); on pull request (Code Review, Team and Enterprise plans); in CI (your existing static analysis and dependency scanners). The review reads source in your checkout, not a running site.

## Troubleshooting

Logs: `~/.claude/security/log.txt`. Reviews skip when: not a git repo; no Anthropic auth and no third-party provider (only per-edit runs); `security-patterns.yaml` exists but PyYAML is missing (use `.json`).
