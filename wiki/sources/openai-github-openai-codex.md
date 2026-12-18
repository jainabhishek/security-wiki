---
title: "GitHub: openai/codex (coding agent CLI)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated
source_url: https://github.com/openai/codex
source_path: raw/openai-github-openai-codex.md
source_id: S150
publisher: OpenAI (GitHub)
evidence: docs
edition: repository `main` branch, captured 2026-12-16
tags: [codex, open-source, cli, install, vulnerability-disclosure]
---

# GitHub: openai/codex (coding agent CLI)

> The open-source repository of Codex CLI, OpenAI's local coding agent. The repository itself holds the install steps and the disclosure policy. Security detail lives in the OpenAI docs.

## Summary

The repository README tells you how to install Codex CLI (shell installers, `npm`, Homebrew, or release archives) and how to sign in. `SECURITY.md` sends vulnerability reports to OpenAI's Bugcrowd program and points to the "Agent approvals & security" docs for sandboxing, approvals, and network controls. The repository files `docs/sandbox.md` and `docs/execpolicy.md` are one-line stubs that link to the docs site. This page therefore adds little security content. Its value is as the canonical source location, install channels, and report path.

## Key points

- Apache-2.0 licensed. The page shows about 138.8k stars and 15,360 commits on `main` on the capture date.
- Install channels: `curl -fsSL https://chatgpt.com/codex/install.sh | sh` (Mac and Linux), a PowerShell installer (Windows), `npm install -g @openai/codex`, `brew install --cask codex`, or a release archive.
- Installers download from `https://releases.openai.com/codex` and fall back to GitHub Releases. `CODEX_INSTALLER_USE_RELEASES_OPENAI_COM=false` forces GitHub Releases.
- Release archives: `codex-aarch64-apple-darwin`, `codex-x86_64-apple-darwin`, `codex-x86_64-unknown-linux-musl`, `codex-aarch64-unknown-linux-musl`.
- Vulnerability reports go to the OpenAI Bugcrowd program. Guidelines are on the Bugcrowd page.
- Sandbox and policy documentation is not in the repository. It lives at `developers.openai.com/codex/security` and `.../codex/exec-policy`.

## Practical takeaways

- Do not pipe an installer from the network into a shell on developer machines. Install from `npm`, Homebrew, or a release archive, and check the version first.
- Pin the Codex CLI version in your developer setup (a version in a tool manager or a lockfile) so a bad release does not spread by itself.
- Download release archives only from the `openai/codex` GitHub Releases page or `releases.openai.com`. Check the archive name against the list for your platform.
- Report vulnerabilities in Codex through the Bugcrowd program, not through public issues.
- For sandbox and approval settings, use the docs that the repository links to, and see [[openai-rules]] for command rules.

## Entities

[[codex]] · [[openai]] · [[github]]

## Concepts

[[coding-agent-security]] · [[agent-sandboxing]] · [[agent-permissions-and-approvals]] · [[coordinated-vulnerability-disclosure]] · [[software-supply-chain-security]]

## Notable claims & data

- The repository stub files show that sandbox and execution-policy docs moved to the docs site. Anything that cites the repository for those topics is out of date.
- Star, fork, and commit counts are page values on 2026-12-16 and change daily.

## Connections

- Command rules and MCP settings for the same tool: [[openai-rules]], [[openai-model-context-protocol]].
- Cloud variant and its network controls: [[openai-codex-cloud-internet-access]].
