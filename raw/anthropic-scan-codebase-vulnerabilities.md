# Scan your codebase for vulnerabilities (Claude Security plugin) — Anthropic, Claude Code docs (raw capture)

> Source: https://code.claude.com/docs/en/claude-security
> Publisher: Anthropic (code.claude.com) · Date: living docs (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole article read. Linked pages in the `claude-plugins-official` repo (`README.md`, `SECURITY.md`, `CI.md`) were not read.

## Overview

- The Claude Security plugin runs a multi-agent vulnerability scan in a Claude Code session. By default, agents map the architecture, hunt for vulnerabilities, and independently verify every finding before the report. It can scan a whole repo or only changes (branch diff, PR diff, one commit), then turn chosen findings into patches that you review and apply. Scan only code that you own or may test.
- Three ways to run: in a session, from the shell (`claude-security`), or in GitHub Actions.
- A session or shell scan counts toward your usage. A GitHub Actions scan counts toward the account that owns the job's model credential.
- A separate managed product, Claude Security (Enterprise plan), monitors repositories and can run scans on Claude Mythos.

## Prerequisites

- A paid plan, Anthropic API access, or a third-party provider (for dynamic workflows). On Pro, turn on "Dynamic workflows" in `/config`.
- Python 3.9 or later as `python3` (stdlib only). Linux, macOS, or Windows. Git for change scans and patches (a full scan works without version control).
- Plugin version 0.13.1 or later for the documented commands.

## Models and providers

- The plugin makes no model calls of its own. The agents run on the session's model (change with `/model`). Some supporting steps use the `sonnet` alias. On third-party providers the alias can resolve to a different version, so pin `ANTHROPIC_DEFAULT_SONNET_MODEL`.
- Providers: paid plan or API, Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry.
- Automatic model fallback re-runs a request that a model's safeguards flag. On third-party providers the request can end with a refusal instead.

## Install

`/plugin install claude-security@claude-plugins-official` (choose user scope). Remove with `claude plugin uninstall claude-security`.

## Workflow in a session

1. Start from a clean working tree (commit, or `git stash -u`).
2. Run `/claude-security` and pick Scan codebase.
3. Choose the whole repo or a focused area.
4. Confirm. A scan may take long, use many tokens, and needs Claude Code left open.
5. Read the report (live view in a terminal; stages in `/workflows`).
6. Run `/claude-security` again and pick Suggest patches.
7. Apply accepted patches yourself with `git apply`, each in its own pull request. Patches are never applied automatically.

Other details:
- Best in auto mode. Live scan view needs Claude Code v2.1.292 or later. `Ctrl+X X` shrinks the pane; `/claude-security-view` reopens it; `/plugin configure claude-security` turns it off.
- Continue a stopped scan with `/claude-security continue the scan` (not if safeguards stopped an agent).
- Change scans: `/claude-security scan my branch`; for a PR, check out its branch first; for one commit, `git checkout abc1234` then `/claude-security scan commit abc1234`.
- Large repos: scan one area at a time. The report's coverage section says what was examined.
- Scan effort: `low` (skips the architecture map), `medium` (default), `high` (more hunting in the same code). All three use the same independent verification. Example: `/claude-security scan my public API code at high`. `--change-scan-effort high` uses more agents, costs several times as much, and also lists older vulnerabilities.
- Tell the scan about your system: name up to 10 files or type notes. Give only trusted, current facts, because a wrong statement can hide a vulnerability. Keep README and `SECURITY.md` current, since the scan weighs what they say about trusted users and intended behavior.

## Results

A timestamped directory `CLAUDE-SECURITY-<timestamp>/` in the folder where you started Claude Code holds:
- `CLAUDE-SECURITY-RESULTS.md` (finding IDs such as `F1`, impact, exploit scenario, severity, confidence, recommendation)
- `CLAUDE-SECURITY-RESULTS.jsonl`
- `CLAUDE-SECURITY-RESULTS.sarif` (SARIF 2.1.0, CWE categories) for GitHub code scanning
- `CLAUDE-SECURITY-REVISION-<commit>.json` (scanned commit, effort, whether uncommitted changes were included, verification depth; `UNVERSIONED` outside version control)

The directory carries its own `.gitignore`. Delete that file and commit to keep an audit trail. Findings appear only after independent verifier agents analyze them. Scans are nondeterministic, so two scans of the same code can differ. Run them regularly.

## Fix findings

- Each patch is drafted in a scratch copy of the repo. An agent can still edit your files by mistake, so run `git status` afterward.
- An independent agent reviews each patch and runs your tests when it can. It must vouch that the patch addresses only its finding, adds no new vulnerability, and leaves other behavior unchanged. If it cannot, the plugin writes a note instead of a patch.
- Patches go to `patches/F<n>.patch` with a note `F<n>.md` that has the exact `git apply` command. A report remains usable after new commits only if the scanned commit is in current history.

## Triage findings you already have

`/claude-security triage results.sarif` checks whether findings in a SARIF 2.1.0 file (or an earlier scan directory) hold up. Output: `FINDINGS-TRIAGE.md` and `FINDINGS-TRIAGE.sarif`. Check the "Not validated" section yourself, since triage is more likely to reject a real finding that has a short description. Triage only lists from sources you trust.

## Threat model and attack surface commands

- `/claude-security:threat-model` drafts `.claude-security/threat-model.md` after you check it. It may write `CLAUDE-SECURITY-PRECONDITIONS.md` that marks each finding's preconditions `met`, `not met`, or `not shown`. If you let Claude read connectors, search terms leave your machine, and Claude can be misled by what it reads.
- `/claude-security:attack-surface-analysis` looks for code that the default config reaches but no default feature uses, sensitive code reachable before login, and option combinations that silently disable a security feature. Treat results as untested. Do not commit or edit files while it runs.

## Scan from the shell

- `claude-security` scans the current folder. Sandbox runs on Linux only: kernel 5.19 or later on x86-64 or arm64, Python 3.10 or later, non-root user. Ubuntu 24.04+ needs `--sudo`. Windows needs `--no-sandbox`. macOS and WSL 2 are not supported (scan in a session).
- Flags: `--provider <anthropic|bedrock|vertex|foundry>`, `--model-base-url`, `--changes`, `--tui` (Node.js 18+), `--no-sandbox`, `--model`. Install the command with `/claude-security:install-cli`.
- The command does not load the repository's `.claude/` settings or hooks, so deny rules there do not apply. In the sandbox, organization server-managed settings do not apply either. With `--no-sandbox`, the scan runs in auto mode with the user's access.
- A base URL can receive your credential. Use `ANTHROPIC_AUTH_TOKEN` or `ANTHROPIC_API_KEY` issued by that host.

## GitHub Actions

- The job scans a pull request, posts a review with suggested fixes, can block the merge, and can scan the whole repo on a schedule.
- Use it only where you trust everyone who can push: text or code on a PR branch can steer the scan, run code, and spend the job's credential. By default the job fails for fork PRs. In public repos, findings can leak in the review, summary, or artifact.
- Needs a GitHub-hosted Linux runner on GitHub.com and Anthropic API access or a third-party provider (no paid-plan sign-in). Create a credential for this job alone. Pin version 0.13.0 by commit `d0d514288960e7a78e1a76e4a3ec694416458726` after the `@`. Draft PRs and Dependabot PRs pass with no scan.

## Where it fits

Table: security guidance plugin (in session); Claude Security plugin (deep scan); Code Review (PR, Team and Enterprise); Claude Security plugin in GitHub Actions (PR deep scan); managed Claude Security (Enterprise); your existing static analysis and dependency scanners (in CI). The plugin does not replace existing tools. It reasons like a human researcher, which complements their deterministic checks.

## Troubleshooting

Python warning when `python3` is missing or older than 3.9. On Fable models, safeguards may flag a message. Claude Code re-runs the request on an Opus model by automatic fallback. This is expected.
