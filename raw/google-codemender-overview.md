# CodeMender overview — Google Cloud (Gemini Enterprise Agent Platform docs) (raw capture)

> Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender
> Publisher: Google Cloud documentation · Date: undated; page footer says "Last updated 2026-12-16 UTC"; product is in Preview (Pre-GA)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). The overview page lists sub-guides (install, scan and verify, find modes, CI/CD, import findings, fix, sessions) but gives no links; guessed sub-page URLs returned 404, so only the overview is captured. Condensed paraphrase.

## Status and terms

- Preview, "Pre-GA Offerings Terms". Available to a limited set of customers; contact sales. Google says customers must supervise it closely and must not use it where serious errors cannot be fixed. Limited testing and evaluation only; not for commercial or production use.
- Use only on code you own or may use, or OSI-licensed open-source code, and only for legitimate defense. Use of the Google cyber models follows Sections 31 and 34 of the Service Specific Terms.
- If you turn off human confirmation of write and tool-execution actions (a `config.yaml` parameter), the customer takes responsibility under Section 20(j) of the Service Specific Terms.

## What it is

- An AI code security agent that finds, verifies, and fixes deep vulnerabilities. It wraps a fine-tuned harness (Google DeepMind prompts, skills, and orchestration) around an LLM.
- Three stages: find (scan with an LLM guided by tools, or import findings from other scanners); verify (build the code and try to exploit each finding, to cut false positives); fix (generate and test a patch in the code's language). Users can add context about the application and threat model at all three stages.
- Architecture: a hosted multi-agent Agent plus a Client on your machine that is both a CLI and a daemon. The daemon runs commands for the agent, with an optional local process-level sandbox for compiling, testing, and verifying.

## Languages

- Default: C/C++, C#/.NET, Go, Java, JavaScript and TypeScript, Kotlin, Python, Ruby, Rust, PHP, plus common frameworks (Django, Flask, React, Spring Boot, ASP.NET, Express). Other languages work if the model supports them.
- Add file extensions in `scan.extensions.include` of `~/.codemender/config.yaml` (global) or the repository `config.yaml`. `scan.exclude_dirs` example: `node_modules`, `vendor`, `dist`, `bin`, `target`, `obj`, `build`, `.gradle`.
- Google says it publishes no formal per-language evaluations. Default languages reflect where benchmark coverage is greatest.

## Models

- Supported: Gemini 4 Neon, Gemini 4 Hydrogen, Gemini 4 Carbon, Gemini 4 Argon, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash, Gemini 3.1 Pro (preview). Customers in the Fairwind Program can also use Gemini 3.8 Flash Cyber, Gemini 4 Argon Cyber Permissive, and Gemini 4 Carbon for cyber.
- Default model: Gemini 3.8 Flash (`--model gemini-3.8-flash`). Other IDs: `gemini-3.8-flash-cyber`, `gemini-4-argon`, `gemini-4-argon-cyber-permissive`, `gemini-4-carbon`, `gemini-4-carbon-cyber-permissive`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-3.7-flash` (retires 2027-01-28), `gemini-3.6-flash` (deprecated; new and inactive projects blocked from 2026-11-19; retires 2027-01-28), `gemini-3.5-flash`, `gemini-3.1-pro-preview`.
- Gemini 4 Argon, Carbon, and Hydrogen have built-in cyber safety that may block exploit generation or vulnerability verification. A block triggers a retry on `gemini-3.8-flash-cyber`, then a fall back to `gemini-3.8-flash`. `cm verify` works best with a cyber model (`--model gemini-3.8-flash-cyber`).
- Commands that accept `--model`: `cm find`, `cm verify`, `cm fix`.

## Token tracking

- `--compact` on `cm find`, `cm fix`, `cm verify`, or `cm session resume` shows a live status line (for example `Tokens: 40k in / 12k out / 60k total`). A finish line shows steps, time, and tokens. Billing reports are in Cloud Billing.

## CLI setup and sandbox warning

- Prerequisites: a Google Cloud project with APIs and IAM roles; the CLI binary; Application Default Credentials; the source code in the workspace; sandbox configuration (directory mounts, network access profiles, security exceptions).
- Warning: CodeMender runs commands and may change files on the host. By default commands run in a local process-level sandbox limited to the workspace and a command policy. If you set the sandbox off (`config.yaml` or `--sandbox=false`) or use `--allow-all-paths` or `--allow-all-commands`, run the CLI in an isolated VM or container.

## Security and data privacy

- The CLI mediates code access. Full repositories are not uploaded and the hosted agent does not clone them. The cloud gets targeted file contents or snippets, vulnerability information, proposed patches, command results, and metadata or telemetry. Google says it never uses customer source code to train model weights.
- Retention: session data (including snippets) up to 7 days for resume; `DeleteInteraction` deletes it at once; findings and patches live in memory during the pipeline, not in long-lived databases.
- Access: "Zero-Data-Access": no human or Google engineer reads customer data in production; data is isolated by organization and billing project. VPC Service Controls are supported.
