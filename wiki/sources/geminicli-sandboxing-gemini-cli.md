---
title: Sandboxing in Gemini CLI
type: source
created: 2026-12-16
updated: 2026-12-16
author: Gemini CLI documentation team
date: 2026-12-08 (last updated)
source_url: https://geminicli.com/docs/cli/sandbox/
source_path: raw/geminicli-sandboxing-gemini-cli.md
source_id: S127
publisher: Gemini CLI docs (geminicli.com)
evidence: docs
edition: Gemini CLI docs as updated 2026-12-08
tags: [gemini-cli, sandbox, seatbelt, docker, gvisor, runsc, google]
---

# Sandboxing in Gemini CLI

> The Gemini CLI documentation for its five sandbox methods (Seatbelt, containers, Windows native, gVisor, LXC), tool-level sandboxing, and per-command permission expansion.

## Summary

Gemini CLI can run shell commands and file changes inside a sandbox. You pick a method with `-s`, `GEMINI_SANDBOX`, or `tools.sandbox` in `settings.json`. On macOS the default Seatbelt profile `permissive-open` limits writes to the project directory but allows broad reads and network access. Container methods mount the working directory at the same absolute path. gVisor (`runsc`) is the strongest option the page lists. A "sandbox expansion" dialog lets a user grant extra access to one command. The page closes with a short note that sandboxing reduces risk but does not remove it.

The page carries a banner: for unpaid tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18, and Gemini CLI is not optimized for "Gemini 4 Neon".

## Key points

- Precedence for enabling: command flag, then environment variable, then settings file.
- Seatbelt profiles: `permissive-open` (default), `permissive-proxied`, `restrictive-open`, `restrictive-proxied`, `strict-open`, `strict-proxied`. Only the `strict-*` profiles limit reads. The `-open` profiles allow network access.
- Container sandbox default image: `ghcr.io/google/gemini-cli:latest`. The image has Node.js 22 and no global `npm` or `npx`.
- gVisor (`runsc`, Linux only) runs `docker run --runtime=runsc`. It is not auto-detected. With `--network=none` the CLI cannot reach the Gemini API.
- Windows native sandbox sets a Low Mandatory Level on paths it writes. The change persists after the session.
- Tool sandboxing (on by default per the page's wording, off with `security.toolSandboxing: false`) isolates single tool executions instead of the whole process.
- Sandbox expansion: after a denial, a modal asks the user to approve extra directories or network access for one run.
- `SANDBOX_MOUNTS` adds host paths. The default mode is read-only (`ro`).
- Running the CLI inside a container with sandboxing needs `/var/run/docker.sock` mounted. The sandbox container is then created by the host's Docker daemon.
- `SANDBOX_FLAGS` can add flags such as `--security-opt label=disable`. The page says this can disable security features.
- The page says sandboxing "reduces but doesn't eliminate" risk, and gives no escape-test data.

## Practical takeaways

- If your team uses Gemini CLI, turn sandboxing on by default: `export GEMINI_SANDBOX=docker` or `{"tools": {"sandbox": "docker"}}`. Prefer the container method for untrusted repositories.
- On macOS, move from `permissive-open` to a `*-proxied` or `strict-*` profile for untrusted code. The default allows broad file reads and network.
- Keep `SANDBOX_MOUNTS` entries read-only. Avoid mounting home directories or credential folders.
- Do not mount `/var/run/docker.sock` into the CLI container unless you accept that it gives access to the host Docker daemon.
- Review any `SANDBOX_FLAGS` set in team scripts. Remove flags that disable labeling or security options.
- For the highest isolation on Linux, use `runsc`, and add egress rules at the container or host level.
- Reset Windows integrity levels (`icacls ... /setintegritylevel Medium`) when you clean up after a session.
- Check the product plan: the page says the unpaid tier moved to Antigravity CLI on 2026-06-18, so confirm which tool your team really runs.

## Entities

[[gemini-cli]], [[google]].

## Concepts

[[agent-sandboxing]], [[coding-agent-security]], [[agent-permissions-and-approvals]].

## Notable claims & data

- gVisor is described as "Strongest isolation available" in this page. This is a claim of the docs, with no test data.
- Default container image and Node.js version: `ghcr.io/google/gemini-cli:latest`, Node.js 22.
- The "Gemini 4 Neon" model name appears in the banner as printed.

## Connections

- Compare [[anthropic-sandbox-runtime]], [[anthropic-development-containers]], and [[openai-inside-the-codex-sandbox]].
- The folder-trust gate that works with this sandbox is in [[geminicli-trusted-folders]].
