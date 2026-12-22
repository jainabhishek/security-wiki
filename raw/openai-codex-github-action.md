# Codex GitHub Action — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/codex/github-action (the fetch redirected to https://learn.chatgpt.com/docs/github-action)
> Publisher: OpenAI Developers · Date: undated (live docs, read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed paraphrase).

## Overview

- The action `openai/codex-action@v1` runs Codex in a GitHub Actions job: apply patches, post reviews, gate changes.
- The action installs the Codex CLI, starts the Responses API proxy when you give it an API key, and runs `codex exec` under the permissions you choose.
- Source: the `openai/codex-action` repository.

## Prerequisites

- Store the OpenAI key as a GitHub secret (for example `OPENAI_API_KEY`).
- Use a Linux or macOS runner. On Windows set `safety-strategy: unsafe`.
- Check out the code before the action runs.
- Give the prompt inline with `prompt`, or as a repository file with `prompt-file`.

## Example workflow

- Trigger: `pull_request` types opened, synchronize, reopened.
- Job `codex`: `permissions: contents: read`; `actions/checkout@v5` with `ref: refs/pull/<n>/merge`, `fetch-depth: 0`, `persist-credentials: false`; step uses `openai/codex-action@v1` with `openai-api-key`, `prompt-file: .github/codex/prompts/review.md`, `output-file: codex-output.md`. Job output `final_message` comes from step output `final-message`.
- Job `post_feedback`: separate job with `issues: write` and `pull-requests: write`; posts the message with `actions/github-script@v7`. The message passes through an `env` variable, not inline in the script.

## Configure `codex exec`

- Inputs: `prompt` or `prompt-file` (pick one); `codex-args` (JSON array like `["--ephemeral"]`, or a shell string like `--profile ci`); `model`; `effort`; `sandbox` (`workspace-write`, `read-only`, `danger-full-access`); `output-file`; `codex-version` (pin a CLI release; blank means latest); `codex-home`.

## Manage privileges

- Codex has broad access on GitHub-hosted runners unless restricted.
- `safety-strategy` default `drop-sudo`: removes `sudo` before Codex runs. This is irreversible for the job and protects secrets in memory. Windows needs `unsafe`.
- `safety-strategy: unprivileged-user` with `codex-user` runs Codex as a named account. That user needs read and write access to the checkout.
- `read-only` stops Codex changing files or using the network but still runs with elevated privileges. Do not rely on it alone to protect secrets.
- `sandbox` limits filesystem and network access inside Codex. Pick the narrowest option that works.
- `allow-users` and `allow-bots` limit who can trigger the workflow. Default: only users with write access.

## Capture outputs

- The last Codex message is output `final-message`. `output-file` saves it. `--output-schema` via `codex-args` forces a JSON shape.

## Security checklist

- Limit who can start the workflow. Prefer trusted events or explicit approvals.
- Sanitize prompt inputs from PRs, commit messages, and issue bodies to avoid prompt injection. Check HTML comments and hidden text.
- Protect `OPENAI_API_KEY` with `drop-sudo` or an unprivileged user. Never leave the action in `unsafe` mode on multi-tenant runners.
- Run Codex as the last step of a job.
- Rotate keys at once if proxy logs or output may have exposed secrets.

## Troubleshooting

- Both `prompt` and `prompt-file` set: remove one.
- `responses-api-proxy` wrote no server info: the proxy starts only when `openai-api-key` is given.
- `sudo` still works: an earlier step may have restored it, or the runner is not Linux or macOS.
- Permission errors after `drop-sudo`: grant write access first (for example `chmod -R g+rwX "$GITHUB_WORKSPACE"`) or use the unprivileged-user pattern.
- Unauthorized trigger blocked: adjust `allow-users` or `allow-bots`.
