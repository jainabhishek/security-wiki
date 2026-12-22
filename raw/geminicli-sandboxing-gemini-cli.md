# Sandboxing in Gemini CLI — Gemini CLI docs (raw capture)

> Source: https://geminicli.com/docs/cli/sandbox/
> Publisher: Gemini CLI docs (geminicli.com) · Date: last updated 2026-12-08 (page footer "Last updated: Dec 8, 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the manifest said WebFetch, but the fetch script returned the full text; whole page read; condensed paraphrase).

## Page banner

- The page banner says: for unpaid tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18. It also says Gemini CLI has not been optimized for "Gemini 4 Neon" and points to Antigravity for that model.

## Overview

- Sandboxing isolates dangerous operations (shell commands, file changes) from the host. Stated benefits: security, isolation (file access limited to the project directory), consistency, safety with untrusted code.
- Install: `npm install -g @google/gemini-cli`; check `gemini --version`.

## Turning it on (precedence order)

1. Command flag `-s` or `--sandbox` (example `gemini -s -p "analyze the code structure"`).
2. Environment variable `GEMINI_SANDBOX=true|docker|podman|sandbox-exec|runsc|lxc`.
3. Settings file: `"sandbox": true` under `tools` in `settings.json`, or `{"tools": {"sandbox": "docker"}}`.

## Sandboxing methods

1. macOS Seatbelt (`sandbox-exec`). Default profile `permissive-open`: denies by default, confines writes to the project directory, allows broad reads and network. Profiles set by `SEATBELT_PROFILE`: `permissive-open`, `permissive-proxied`, `restrictive-open`, `restrictive-proxied`, `strict-open` (read and write limits, network allowed), `strict-proxied`.
2. Container (Docker or Podman). Default image `ghcr.io/google/gemini-cli:latest`. The working directory is mounted at the same absolute path inside. For IDE integration, the host process bridges the IDE companion connection over `docker exec` or `podman exec`; the companion's port and auth token stay on the host. Custom image via `tools.sandbox.image` or `GEMINI_SANDBOX_IMAGE`, or build from `.gemini/sandbox.Dockerfile` with `BUILD_SANDBOX=1`. The default image ships Node.js 22 and the `gemini` CLI without global `npm` or `npx`; the page shows a Dockerfile to add them.
3. Windows native sandbox. Uses `icacls` to set a "Low Mandatory Level" on paths it writes. These integrity-level changes persist after the session. Reset with `icacls "C:\path\to\dir" /setintegritylevel Medium`. System folders such as `C:\Windows` are skipped.
4. gVisor (`runsc`), Linux only. Called the strongest isolation available: a user-space kernel written in Go intercepts container system calls. Needs Docker and the `runsc` runtime configured. Not auto-detected; set `GEMINI_SANDBOX=runsc`. The CLI runs `docker run --runtime=runsc`. With `--network=none` the CLI cannot reach the Gemini API.
5. LXC/LXD, Linux only, experimental. Full-system container; the container must already exist and be running; workspace is bind-mounted at the same path.

## Tool sandboxing

- Sandboxes individual tool executions (such as `shell_exec` and `write_file`) instead of the whole process. Turn off with `"security": {"toolSandboxing": false}` in `settings.json` (needs restart).

## Sandbox expansion

- When a sandboxed command fails on a permission limit, or a command is flagged as needing more (such as `npm install`), a "Sandbox Expansion Request" modal asks the user. If approved, the command runs with extended permissions for that one run.

## Files outside the workspace

- By default the sandbox sees only the workspace. `SANDBOX_MOUNTS` takes comma-separated `from:to:opts` entries; `from` must be absolute; `opts` default `ro`. Example `"/path/on/host:/path/in/container:rw,/another/path:ro"`.

## Running Gemini CLI inside a Docker container

- To enable sandboxing from inside a container, mount the host Docker socket `/var/run/docker.sock` and align workspace paths with the host. The sandbox container is spawned by the host's Docker daemon.

## Advanced settings

- `SANDBOX_FLAGS` injects custom flags into the `docker` or `podman` command (example `--security-opt label=disable` to disable SELinux labeling). The page says this is useful for "disabling security features".
- Linux UID/GID: the sandbox runs as the host UID/GID by default; with rootless Podman it adds `--userns=keep-id`. `SANDBOX_SET_UID_GID=true|false` overrides.

## Troubleshooting and security notes

- "Operation not permitted" means access outside the sandbox; try a more permissive profile or add mounts. `DEBUG=1 gemini -s -p "debug command"`.
- Security notes: sandboxing reduces but does not eliminate all risks; use the most restrictive profile that allows the work; container overhead is minimal after first build; GUI applications may not work.
