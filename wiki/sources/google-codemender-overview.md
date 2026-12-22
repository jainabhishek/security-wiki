---
title: "CodeMender overview (Gemini Enterprise Agent Platform docs)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google Cloud
date: undated (page footer: last updated 2026-12-16 UTC; Public Preview)
source_url: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender
source_path: raw/google-codemender-overview.md
source_id: S266
publisher: Google Cloud
evidence: docs
edition: Public Preview (Pre-GA), page as of 2026-12-16
models: ["Gemini 3.8 Flash", "Gemini 3.8 Flash Cyber", "Gemini 4 Argon", "Gemini 4 Carbon", "Gemini 4 Hydrogen", "Gemini 4 Neon"]
as_of: 2026-12-16
tags: [codemender, google-cloud, gemini, patching-agent, sandbox, data-retention, preview]
---

# CodeMender overview (Gemini Enterprise Agent Platform docs)

> Google Cloud's documentation for CodeMender, a preview agent that finds, verifies, and patches code vulnerabilities, with its sandbox and data-handling rules.

## Summary

CodeMender has three stages: find, verify (build and try to exploit), and fix (write and test a patch). A hosted agent does the reasoning. A client on your machine is both a CLI and a daemon that runs builds and tests, in a process-level sandbox by default. Google says only targeted code snippets leave your machine, and session data is kept for at most 7 days.

The product is in Public Preview for a limited set of customers. The terms say it is for testing and evaluation only, not for production, and that users must supervise it. The default model is Gemini 3.8 Flash. Cyber-permissive models need access through the Fairwind Program.

## Key points

- Verification step: build the code and try to exploit each finding. Google says this cuts false positives.
- Languages by default: C/C++, C#, Go, Java, JavaScript, TypeScript, Kotlin, Python, Ruby, Rust, PHP. No per-language evaluation is published.
- Sandbox: on by default. Turning it off (`--sandbox=false`), or using `--allow-all-paths` or `--allow-all-commands`, means you should run the CLI in an isolated VM or container.
- Turning off human confirmation for writes and tool runs moves responsibility to the customer.
- Safety blocks on Gemini 4 models retry on `gemini-3.8-flash-cyber`, then `gemini-3.8-flash`.
- Data: no training on customer code, 7-day maximum retention, `DeleteInteraction` for early deletion, VPC Service Controls supported.
- Models retire: Gemini 3.7 Flash and 3.6 Flash on 2027-01-28.

## Practical takeaways

- Keep the sandbox on. If you must turn it off, run the agent in a container or VM with no production credentials.
- Keep human confirmation on for file writes and command runs.
- Use `scan.exclude_dirs` to leave out `node_modules`, `vendor`, build output, and caches.
- Give the agent context on your threat model, as the docs allow.
- Ask what data leaves your machine, and check retention and VPC Service Controls before you use any hosted code-security agent.
- Treat the product as a preview. Do not use it where a wrong patch could not be undone.

## Entities

[[codemender]], [[google]], [[google-deepmind]]

## Concepts

[[ai-patching]], [[ai-vulnerability-discovery]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[ci-cd-security]]

## Notable claims & data

- The data-privacy and "Zero-Data-Access" statements are Google's claims. Nobody outside Google can check them from this page.
- Model scope: the supported-model list and default change often. Re-check before use.
- Only the overview page is captured. Sub-guides (CI/CD, importing findings, sessions) were not reachable.

## Connections

- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]: names CodeMender as an example of automated remediation.
- [[chromium-chrome-security-2026-q3-update]]: Google's use of "Gemini 3.8 Flash Cyber" in Chrome workflows.
- [[project-zero-naptime-big-sleep-large-language-models-catch]]: Google's agent research that found the bug but did not patch it.
