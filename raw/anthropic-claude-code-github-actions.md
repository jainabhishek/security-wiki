# Claude Code GitHub Actions — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/github-actions
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). Only this page was read; linked security and setup docs on GitHub were not fetched.

## Overview

- `anthropics/claude-code-action` is a GitHub Action that runs Claude Code in repository workflows. It answers `@claude` mentions in PR and issue comments, or runs a `prompt` on any GitHub event.
- Related products with separate docs: Code Review, Claude Code in the cloud, Claude Agent SDK, GitHub Enterprise Server.

## Setup

- Quick setup: run `/install-github-app` in Claude Code. Needs repo admin access and the GitHub CLI (`gh auth login`). Works only for github.com repositories.
- Steps: install the Claude GitHub App; choose workflows (the `@claude` mentions workflow, the PR review workflow); choose a credential (long-lived subscription token or API key); confirm; create and merge the PR that adds the workflow files.
- Default secret names: `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN`. Quick setup also writes `claude.yml` and optionally `claude-code-review.yml`.
- Before v2.1.229 the review went only to the workflow run log; after, it posts on the PR. Older review workflows need `--comment` in the `prompt` line and a `claude_args` line.
- Manual setup: install the app, add a secret, copy `examples/claude.yml` to `.github/workflows/`. Generate an OAuth token with `claude setup-token` (Pro, Max, Ultra, Team, Enterprise plans).
- The action itself uses three app permissions: Contents (read/write), Issues (read/write), Pull requests (read/write).

## Organization rollout

- Install the app once at the org level. Store the secret as an org-level Actions secret. Add the workflow per repository, or define one reusable workflow.
- For shared secrets, use a Console API key, not an OAuth token (the token is tied to one person's subscription).
- To avoid long-lived secrets: workload identity federation. The action trades the workflow's GitHub OIDC token for Claude API access through a Console service account. Inputs: `anthropic_federation_rule_id` (`fdrl_...`), `anthropic_organization_id`, `anthropic_service_account_id` (`svac_...`, optional), `anthropic_workspace_id` (`wrkspc_...`, optional). The workflow needs `id-token: write`.

## Uninstall

- Delete the workflow files, delete the secrets (the credential stays valid until you delete the key in the Console), and uninstall the GitHub App only if no other Claude feature uses it. Delete cloud-provider secrets (`AWS_ROLE_TO_ASSUME`, `GCP_*`, `AZURE_*`, `APP_ID`, `APP_PRIVATE_KEY`) if used.

## GitHub App permissions

The Claude GitHub App is shared by all Claude GitHub features, so you accept the whole set: Actions (read/write), Administration (read), Checks (read/write), Contents (read/write), Dependabot alerts (read), Discussions (read/write), Issues (read/write), Members (read), Merge queues (read), Metadata (read), Pull requests (read/write), Repository creation (read/write), Repository hooks (read/write), Statuses (read), Workflows (read/write). GitHub does not allow accepting a subset. New permissions need owner approval. For only the three permissions the action needs, create a custom GitHub App (covers the Action only; Code Review and web auto-fix still need the official app).

## Modes and who can trigger runs

- Interactive mode: no `prompt` input; waits for the trigger phrase (`@claude` default, `trigger_phrase` input).
- Automation mode: `prompt` input set; runs on the event without a mention. Output goes to the run log unless the prompt posts it.
- Two checks before Claude starts: (1) write access to the repo for issue and PR events (override with `allowed_non_write_users` plus your own `github_token`); schedule triggers skip this check; (2) human actor on every event: bots are rejected unless listed in `allowed_bots`. Scheduled runs are attributed to the user who last changed the `cron` line.

## Example workflows (code kept as identifiers)

- Mentions workflow: triggers `issue_comment` and `pull_request_review_comment` (`created`); `if: contains(github.event.comment.body, '@claude')`; permissions `contents: write`, `pull-requests: write`, `issues: write`, `id-token: write`, `actions: read`; uses `actions/checkout@v6` (`fetch-depth: 1`) and `anthropics/claude-code-action@v1` with `anthropic_api_key`.
- Skill run: `prompt` can be `/skill-name` (repo skills under `.claude/skills/` need checkout first) or `/plugin-name:skill-name` using `plugin_marketplaces` and `plugins` (`plugin-name@marketplace-name`).
- Review example: `pull_request` types `opened, synchronize, ready_for_review, reopened`; permissions `contents: read`, `pull-requests: read`, `issues: read`, `id-token: write`; plugin `code-review@claude-plugins-official`; prompt `/code-review:code-review --comment <repo>/pull/<number>`; `claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'`. The docs note that on public repos GitHub withholds secrets from fork PR runs, so the review runs only for same-repo branches. Claude skips drafts, closed PRs, trivial or automated PRs, and PRs that already have a Claude comment.
- Schedule example: `cron: "0 9 * * *"`; GitHub runs schedules only from the default branch and disables them in public repos after 60 days of no activity; example `claude_args` uses `--model claude-opus-5-5` and `--allowedTools "mcp__github__list_commits,mcp__github__list_issues"`.

## Best practices

- Put code style and review rules in `CLAUDE.md`.
- Store keys only as GitHub Secrets; give the workflow only the permissions it needs; review Claude's changes before merging.
- Cost controls: specific requests, issue templates, short `CLAUDE.md`, `--max-turns` in `claude_args`, workflow timeouts, GitHub concurrency controls.

## Cloud providers

- `use_bedrock: "true"`, `use_vertex: "true"`, `use_foundry: "true"`. All three authenticate by OIDC identity federation; no static cloud credentials in the repo.

## Troubleshooting notes

- Commits made with the default `GITHUB_TOKEN` do not trigger other workflows. Remove `github_token: ${{ secrets.GITHUB_TOKEN }}` so the action authenticates as the Claude GitHub App, or pass a custom app token.
- The trigger phrase must be the whole word `@claude`; the commenter needs write access.

## Action parameters (common)

`prompt`, `claude_args`, `anthropic_api_key`, `claude_code_oauth_token`, `github_token`, `plugin_marketplaces`, `plugins`, `settings` (JSON string or file path; can hold `permissions.allow` rules), `trigger_phrase` (default `@claude`), `use_bedrock`, `use_vertex`, `use_foundry`.
`claude_args` accepts CLI flags: `--max-turns`, `--model` (example `claude-sonnet-5`), `--mcp-config`, `--allowedTools` (alias `--allowed-tools`), `--debug`.

## Upgrade from beta

- Change `@beta` to `@v1`; remove `mode`; replace `direct_prompt` with `prompt`; move `max_turns` and `model` into `claude_args`; `custom_instructions` becomes `--append-system-prompt`.
