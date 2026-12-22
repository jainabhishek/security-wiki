---
title: "Claude Code GitHub Actions (docs)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: unknown
source_url: https://code.claude.com/docs/en/github-actions
source_path: raw/anthropic-claude-code-github-actions.md
source_id: S075
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Living page, read 2026-12-16; action `anthropics/claude-code-action@v1`
tags: [claude-code, github-actions, ci-cd, agent-permissions, oidc]
---

# Claude Code GitHub Actions (docs)

> Anthropic documentation for running Claude Code in GitHub workflows, with its permissions, authentication, and trigger checks.

## Summary

The `anthropics/claude-code-action` runs Claude Code in your workflows. It answers `@claude` mentions in issues and PRs (interactive mode) or runs a `prompt` on any event (automation mode). Setup is by `/install-github-app` or by hand. The Claude GitHub App needs repository admin to install and holds a fixed set of permissions that you accept as a whole. The action checks that the triggering user has write access and that the actor is not an unlisted bot. You can avoid long-lived secrets with workload identity federation. The page is product documentation, so it states how the product behaves.

## Key points

- Authentication: secret `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` (made by `claude setup-token`). For org-wide use, prefer a Console API key, because an OAuth token belongs to one person's subscription.
- Workload identity federation: inputs `anthropic_federation_rule_id` (`fdrl_...`), `anthropic_organization_id`, and optional `anthropic_service_account_id` (`svac_...`) and `anthropic_workspace_id`; the workflow needs `id-token: write`.
- The action itself needs Contents, Issues, and Pull requests (read and write). The shared GitHub App also holds Actions, Administration (read), Checks, Dependabot alerts (read), Discussions, Members (read), Merge queues (read), Metadata, Repository creation, Repository hooks, Statuses (read), and Workflows. GitHub does not let you accept a subset. For fewer permissions, create a custom GitHub App.
- Trigger checks: write access (override with `allowed_non_write_users` and your own `github_token`); human actor (bots need `allowed_bots`).
- Review workflow: `--comment` posts the review; `claude_args` with `--allowedTools "mcp__github_inline_comment__create_inline_comment"` is needed to start the inline comment tool. The example runs on same-repository pull requests because GitHub withholds secrets from fork PRs.
- Commits made with the default `GITHUB_TOKEN` do not trigger other workflows.
- Cost controls: `--max-turns`, workflow timeouts, concurrency controls.
- Cloud providers (`use_bedrock`, `use_vertex`, `use_foundry`) use OIDC federation, with no static cloud credentials.
- Security advice on the page: store keys as GitHub Secrets, grant only needed permissions, review Claude's changes before merging.

## Practical takeaways

- Install the app only on the repositories that need it, and read the permission list before you accept it.
- Store the key as an organization Actions secret, or use workload identity federation with `id-token: write` to avoid a stored key.
- Set minimal `permissions:` on each workflow, as in the review example (`contents: read`).
- Keep write-access checks on. Do not add users to `allowed_non_write_users` or bots to `allowed_bots` without a reason.
- Pass `--allowedTools` with the shortest tool list that does the job.
- Do not use `pull_request_target` to run this action on fork code.
- Cap spend with `--max-turns` and a workflow timeout.

## Entities

[[anthropic]], [[claude-code]], [[github]].

## Concepts

[[coding-agent-security]], [[ci-cd-security]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[secrets-management]], [[secure-code-review]].

## Notable claims & data

- The docs name model flags such as `claude-sonnet-5` and `claude-opus-5-5` only as example values in `claude_args`. They are not security claims about those models, so this page has no `models:` field.
- The page links to a separate security document in the action repository. It was not read for this capture.

## Connections

The trigger and permission checks relate to the controls in [[github-workflow-execution-protections-github-actions-generally-availab]]. OIDC federation fits the short-lived token advice in [[openssf-principles-package-repository-security]] and [[owasp-top-10-ci-cd-security-risks]] (CICD-SEC-6).
