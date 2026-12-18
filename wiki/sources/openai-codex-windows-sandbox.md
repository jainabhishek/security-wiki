---
title: "Building a safe, effective sandbox to enable Codex on Windows"
type: source
created: 2026-12-16
updated: 2026-12-16
author: David Wiesen
date: 2026-05-13
source_url: https://openai.com/index/building-codex-windows-sandbox/
source_path: raw/openai-codex-windows-sandbox.md
source_id: H15
publisher: OpenAI (Engineering)
evidence: docs
edition: Codex Windows "elevated sandbox" design, May 2026 (later replaced by MXC, see openai-inside-the-codex-sandbox)
models: []
as_of:
status:
superseded_by: []
tags: [sandbox, windows, codex, restricted-token, firewall, engineering]
---

# Building a safe, effective sandbox to enable Codex on Windows

> An engineering account of why OpenAI built its own Windows sandbox for Codex, the unelevated prototype that failed on network control, and the elevated design that shipped.

## Summary

In September 2025, Codex on Windows had no sandbox. Users approved nearly every command or used Full Access mode. The default Codex mode reads files almost anywhere, writes only inside the workspace, and has no internet unless asked. A sandbox must enforce that. macOS has Seatbelt, Linux has seccomp or bubblewrap, and Windows has no equivalent, so OpenAI built one.

## Key points

- **Rejected Windows tools.** AppContainer needs the app to know its access up front, but Codex drives open-ended workflows. Windows Sandbox is a disposable VM, but Codex must act on the user's real checkout, and it is missing on Windows Home. Mandatory Integrity Control would relabel writable roots as low integrity, which lets any low-integrity process write the user's checkout.
- **Unelevated prototype.** A synthetic SID `sandbox-write` gets write, execute, and delete on the cwd and extra `writable_roots` from `config.toml`. It is denied write on `<cwd>/.git`, `<cwd>/.codex`, and `<cwd>/.agents`. Commands run under a write-restricted token with restricted SIDs (Everyone, the logon-session SID, `sandbox-write`).
- **Why network control failed without elevation.** The team set proxy variables to dead ports (for example `HTTPS_PROXY=http://127.0.0.1:9`), set `GIT_SSH_COMMAND=cmd /c exit 1`, and prepended a `denybin` directory to `PATH`. A process can ignore all of this, so the protection is only advisory. Windows Firewall rules could not target one process tree, because rules cannot match a restricted token's non-principal SIDs, and program-path rules match the program globally.
- **Elevated design (shipped).** Setup needs admin rights once. Commands still run under a write-restricted token, but the principal is one of two local users that Codex creates: `CodexSandboxOffline` (targeted by firewall rules that block all outbound traffic) and `CodexSandboxOnline`. Credentials are stored encrypted with DPAPI, where the sandbox users cannot read them. Read ACLs are granted to paths such as `C:\Users\<real-user>`, `C:\Windows\`, and `C:\Program Files\`, asynchronously and best-effort.
- **Binaries.** `codex.exe` (unelevated harness), `codex-windows-sandbox-setup.exe` (elevated setup), `codex-command-runner.exe` (mints the restricted token and spawns the command, because `CreateProcessAsUserW` from the real-user side hit a privilege wall), and the child process.
- Conclusion: Windows has no single primitive for a safe autonomous coding agent. The design composes several, and the work balances compatibility against enforcement.

## Practical takeaways

- Do not run agents in Windows full-access mode on developer machines if a sandbox is available.
- Use WSL2 for agent sandboxes on Windows if the tool supports it.
- Do not count on proxy environment variables to block network access. A process can ignore them. Enforce network limits in the OS or a firewall.
- Keep `.git`, `.codex`, and `.agents` read-only inside the writable workspace.

## Entities

[[openai]], [[codex]], [[microsoft]]

## Concepts

[[agent-sandboxing]], [[coding-agent-security]], [[agent-permissions-and-approvals]]

## Notable claims & data

- The post describes a design that [[openai-inside-the-codex-sandbox]] (2026-11-18) says OpenAI is replacing with Microsoft's MXC library. This page is true of the May 2026 design.
- Neither post reports escape tests or measured gaps.

## Connections

- Replaced in part by the design in [[openai-inside-the-codex-sandbox]].
- Anthropic's sandbox runs only on macOS, Linux, and WSL2: see [[anthropic-securing-coding-agents-enterprise]] and [[anthropic-eng-claude-code-sandboxing]].
