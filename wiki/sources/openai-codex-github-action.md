---
title: Codex GitHub Action
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated (live docs, read 2026-12-16)
source_url: https://developers.openai.com/codex/github-action
source_path: raw/openai-codex-github-action.md
source_id: S095
publisher: OpenAI Developers
evidence: docs
edition: openai/codex-action@v1
tags: [codex, github-actions, ci, sandbox, prompt-injection, privileges]
---

# Codex GitHub Action

> OpenAI's documentation for `openai/codex-action@v1`, which runs Codex inside a GitHub Actions job, with a section on how to limit what Codex can reach.

## Summary

The page shows how to run Codex on pull requests from a workflow. It gives an example that reviews a PR in one job (read-only token) and posts the result in a second job (write token). It lists the action inputs that map to `codex exec`. A large part covers privilege control: `safety-strategy`, `sandbox`, `allow-users`, and `allow-bots`. It ends with a security checklist and troubleshooting. The manifest URL redirects to `learn.chatgpt.com/docs/github-action`; the content is the same page.

## Key points

- `safety-strategy` defaults to `drop-sudo`. It removes `sudo` for the rest of the job and cannot be undone. The page says this protects secrets in memory.
- `read-only` sandbox mode "still runs with elevated privileges", so it does not protect secrets on its own.
- `sandbox` takes `workspace-write`, `read-only`, or `danger-full-access`. The page advises the narrowest mode that lets the task finish.
- `allow-users` and `allow-bots` restrict who can trigger the run. The default allows only users with write access.
- The example splits work: the Codex job has `contents: read`; a later job holds `issues: write` and `pull-requests: write` to post comments.
- The example checks out `refs/pull/<n>/merge` with `persist-credentials: false`.
- Security checklist: limit triggers, sanitize PR text, commit messages and issue bodies against prompt injection (including hidden HTML comments), keep `drop-sudo`, run Codex last in the job, rotate keys if logs may leak secrets.
- Pin the CLI with `codex-version`. A blank value uses the latest release.
- The action starts a Responses API proxy only when you give it an API key.

## Practical takeaways

- Give the Codex job `contents: read` only. Post comments from a separate job that does not run the agent.
- Keep `safety-strategy: drop-sudo`, or use `unprivileged-user`. Do not use `unsafe` on shared runners.
- Set `sandbox` to `read-only` for review tasks. Remember the page says read-only alone does not protect secrets.
- Leave `allow-users` empty (write access only), and do not add bots you do not control.
- Treat PR titles, bodies, and commit messages as untrusted input. Do not paste them into the prompt without cleaning.
- Pin `codex-version`, and pin `openai/codex-action` by commit SHA rather than `@v1`, which the page itself uses in its example.
- Store the API key as a secret that only this workflow can read. Rotate it after any suspected leak.

## Entities

[[codex]], [[openai]], [[github]].

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[ci-cd-security]], [[prompt-injection]], [[coding-agent-security]], [[secrets-management]], [[agent-identity-and-credentials]].

## Notable claims & data

- The example pins `actions/checkout@v5` and `actions/github-script@v7` by tag, not by SHA. This is the opposite of the SHA pinning in [[openai-codex-security-github-action-readme]].
- No measurements. `docs` evidence only.

## Connections

- Companion to [[openai-codex-security-github-action-readme]] (the security scanner Action).
- Sandbox modes match the design in [[openai-inside-the-codex-sandbox]].
