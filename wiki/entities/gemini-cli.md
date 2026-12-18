---
title: Gemini CLI
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [gemini-cli, google, coding-agent, trusted-folders, sandbox]
---

# Gemini CLI

> Google's open-source command-line coding agent.

## Overview

Gemini CLI can run shell commands and file changes in a sandbox, and it can refuse to load project configuration from folders that the user has not trusted ([[geminicli-sandboxing-gemini-cli]], [[geminicli-trusted-folders]]). A banner on the docs says that unpaid-tier and Google One users moved to Antigravity CLI on 2026-06-18 ([[geminicli-sandboxing-gemini-cli]]).

## Key facts

- Versions: the headless trust fix shipped in `@google/gemini-cli` 0.39.1 and 0.40.0-preview.3, and in `run-gemini-cli` 0.1.22 ([[google-update-gemini-cli-run-gemini-cli-trust]]).
- Advisory GHSA-wpqr-6v78-jr5g, published 2026-04-24: Critical, CVSS 10.0. In headless mode, as in GitHub Actions, the CLI trusted the workspace without asking. Also `--yolo` ignored fine-grained tool allowlists. Google reports this as a `vendor-claim`. The page shows "No known CVE" ([[google-update-gemini-cli-run-gemini-cli-trust]]).
- Trusted Folders is off by default. Enable it with `security.folderTrust.enabled: true`. An untrusted folder runs in safe mode with no project settings, `.env`, MCP connections, custom commands, or tool auto-acceptance ([[geminicli-trusted-folders]]).
- Headless runs in an untrusted folder fail unless `--skip-trust` or an environment variable overrides the check ([[geminicli-trusted-folders]]).
- Guidance for CI: for untrusted input use minimal `GITHUB_TOKEN` permissions and a tool set of `list_directory`, `read_file`, and `grep_search` ([[google-gemini-cli-github-actions-trust-guidance]]).
- Sandbox: the default macOS Seatbelt profile `permissive-open` limits writes to the project but allows broad reads and network. Only `strict-*` profiles limit reads. gVisor is the strongest listed option ([[geminicli-sandboxing-gemini-cli]]).
- The docs say sandboxing "reduces but doesn't eliminate" risk and give no escape-test data ([[geminicli-sandboxing-gemini-cli]]).
- In GitInject, Gemini CLI Action was one of four tested providers. About 1.6k workflow files referenced it in September 2026 ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).

## Relationships

- Made by [[google]]. Peers: [[claude-code]], [[codex]].
- Concept pages: [[coding-agent-security]], [[agent-sandboxing]], [[agent-configuration-attacks]], [[ci-cd-security]], [[prompt-injection]].
- Standards: [[saif]] covers Google's agent guidance.

## Appears in

- [[geminicli-sandboxing-gemini-cli]]
- [[geminicli-trusted-folders]]
- [[google-gemini-cli-github-actions-trust-guidance]]
- [[google-update-gemini-cli-run-gemini-cli-trust]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]

## Contradictions / open questions

- The environment variable name differs. The advisory names `GEMINI_TRUST_WORKSPACE`. The trusted-folders docs and the CI guidance name `GEMINI_CLI_TRUST_WORKSPACE` ([[google-update-gemini-cli-run-gemini-cli-trust]], [[geminicli-trusted-folders]], [[google-gemini-cli-github-actions-trust-guidance]]). The sources do not say which is current.
- The sources do not give a current Gemini CLI version or say whether the product line continues next to Antigravity CLI ([[geminicli-sandboxing-gemini-cli]]).
- The sandbox page says tool sandboxing is on by default in its wording. It also says `security.toolSandboxing: false` turns it off ([[geminicli-sandboxing-gemini-cli]]).
