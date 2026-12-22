# Sandbox (Codex concepts) — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/codex/concepts/sandboxing
> Publisher: OpenAI Developers · Date: undated live docs, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; site navigation menu skipped; condensed paraphrase).

Subtitle: "How sandboxing works across ChatGPT and Codex clients".

## What the sandbox does and why

- The sandbox is the boundary that lets the agent act on its own without unrestricted access to the machine. Commands that a local chat runs in the ChatGPT desktop app, Codex CLI, or IDE extension run in a constrained environment, not with full access.
- It defines what the agent can do alone (which files it can change, whether commands can use the network). When a task stays inside the boundary, the agent keeps moving; outside it, the approval flow takes over. Sandbox: limits what Codex can do. Approval policy: when it needs permission, and who (you or a separate AI reviewer) reviews eligible requests.
- It applies to spawned commands, not only built-in file operations. `git`, package managers, and test runners inherit the same boundary.
- Enforcement is platform-native (macOS, Linux, WSL2, native Windows). The aim is the same on every surface.
- It reduces approval fatigue: routine reads, edits, and project commands inside the approved boundary need no confirmation. With standard workspace settings, manual review and Auto-review use the same sandbox.

## Getting started

- macOS: works out of the box with Seatbelt. Windows: native Windows sandbox in PowerShell; the Linux implementation in WSL2. Linux and WSL2: install `bubblewrap` first (`sudo apt install bubblewrap` on Ubuntu or Debian, `sudo dnf install bubblewrap` on Fedora).
- Codex uses the first `bwrap` on `PATH`. If none exists it falls back to a bundled helper that needs unprivileged user namespaces. It warns at startup when `bwrap` is missing or cannot create the namespace.
- Ubuntu AppArmor: on 25.04 the packaged `bubblewrap` should work. On 24.04 copy and load the profile: install `apparmor-profiles` and `apparmor-utils`, install `/usr/share/apparmor/extra-profiles/bwrap-userns-restrict` into `/etc/apparmor.d/`, and run `sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict`. If that fails, the last resort is `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`, which turns off the restriction globally.
- Local computer access with Work Cloud: OpenAI's cloud coordinates the chat; each step's restrictions depend on where it runs. Cloud containers use Work Cloud policies. Local steps follow local execution requirements. Policy order within a policy: OS-specific environment override, then all-OS environment override, then Global; a higher-priority policy wins even when a lower one is more specific. For local execution, MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file. Test local and cloud separately; a policy for one environment does not grant access to another.

## How permissions work

- Pick the narrowest scope when an approval offers choices (once or session). Keep the project boundary as the default. Use separate projects or worktrees instead of widening access across unrelated repositories.
- Cloud tasks run in a managed isolated environment. Settings > Data controls > Work network access controls network for code and shell commands: "Allow public internet access" lets commands reach the public internet; off means only required hostnames from a managed allowlist. Web search, plugins, and the remote browser have separate controls. Changes apply after the current run finishes.
- ChatGPT desktop app default: "Approve for me" when no approval setting or workspace policy exists. The picker offers: Ask for approval (always ask to edit external files and use the internet), Approve for me (ask only for actions detected as potentially unsafe), Full access (unrestricted internet and file access), Custom (config.toml). The in-page demo shows "GPT-6 Astra Light". Approve for me keeps the `workspace-write` sandbox with `approval_policy = on-request` and `approvals_reviewer = auto_review`. CLI: `/permissions` opens the picker.

## Configure defaults

- Keys: `sandbox_mode`, `approval_policy`, `approvals_reviewer`, `sandbox_workspace_write.writable_roots`.
- Sandbox modes: `read-only` (inspect only; no edits or commands without approval); `workspace-write` (read, edit in the workspace, run routine local commands; the default low-friction mode); `danger-full-access` (no sandbox restrictions).
- Approval policies: `on-request` (asks to go beyond the sandbox); `never` (no prompts). `untrusted` is retired.
- `approvals_reviewer`: `user` or `auto_review`.
- "Full access" means `sandbox_mode = "danger-full-access"` plus `approval_policy = "never"`. The lower-risk local preset is `workspace-write` plus `on-request` (`--sandbox workspace-write --ask-for-approval on-request`).
- Writable roots extend where the agent may write without removing the sandbox. Rules allow, prompt, or forbid command prefixes outside the sandbox, which the page says is often better than widening access.
- Automatic review does not change the sandbox boundary. It reviews requests at that boundary (sandbox escalations, blocked network access, side-effecting tool calls that still need approval). Actions already allowed inside the sandbox run without extra review.
