---
title: "Stronger with every update: How we're making Chrome and the web safer in the AI Era"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Chrome Security Team
date: 2026-07-30
source_url: https://blog.google/security/chrome-stronger-with-every-update/
source_path: raw/google-stronger-every-update-re-making-chrome-web.md
source_id: S217
publisher: Google (Chrome Security Team)
evidence: vendor-claim
edition: Chrome 149 and 150 era
models: []
as_of:
status:
superseded_by: []
tags: [chrome, ai-vulnerability-discovery, triage, patch-gap, memory-safety]
---

# Stronger with every update: How we're making Chrome and the web safer in the AI Era

> Google's Chrome team describes how it uses AI at each step of a bug's life (find, triage, fix, release, update) and how it removes bug classes with C++ hardening and Rust.

## Summary

The Chrome Security Team reports that LLMs now find vulnerabilities faster than humans can handle them. It describes a Gemini-based agent harness, an automated triage pipeline, multi-agent fix generation, faster releases, and automatic browser restarts. It also describes memory-safety work (MiraclePtr, MiracleObject, spanification, Rust) and pre-submit AI scanning in CI. The numbers come from Google and no outside party checks them.

## Key points

- A Gemini harness found a sandbox escape (crbug 487383169) that had lived in Chrome for over 13 years.
- Harness design: a knowledge base of past CVEs and Git history, `SECURITY.md` files that state trust boundaries, a critic agent with separate context, repeated runs for non-determinism, and open-weights plus proprietary models.
- Guardrails: scans run on locked-down machines without general internet access, with egress allowlists, no unrestricted mode, and subagents limited to designated source directories.
- By March 2026 Chrome received more bug reports than in all of 2025. Chrome changed its VRP to favor reports that add to internal finds.
- Automated triage has four phases: filter, reproduce, enrich (introduction point, severity), assign. Manual triage took 5 to 30 or more minutes per report. Google estimates hundreds of developer hours saved per month.
- Chrome 149 and 150 fixed 1072 security bugs, more than the 23 prior milestones together. Big Sleep and CodeMender run in CI every 24 hours; in May 2026 they blocked over 20 vulnerabilities, including one S1+.
- Patch gap: Chrome moves to weekly security updates and pilots two security releases per week. Dynamic patching and auto-restart (Chrome 150 on macOS) cut the restart delay.
- 97% of first-party Chrome code compiles with strict unsafe-buffer warnings. MiracleObject aims to neutralize up to 90% of use-after-free bugs on the GPU main thread.
- Chrome has more than 2,300 third-party dependencies (about 1,700 ship). It is moving all of them to automated update pipelines.

## Practical takeaways

- Write a `SECURITY.md` per component that states trust boundaries. AI scanners and triage tools use it to cut invalid reports.
- Run AI scans on diffs in CI or the merge queue, not only on bulk scans. Scan source at rest, with no internet and an egress allowlist.
- Pair each AI fixer with a separate critic agent and a human review. Require tests with each AI-written fix.
- Automate triage in four steps: filter duplicates and spam, reproduce, add severity and introduction point, assign an owner.
- Measure the patch gap, from the public fix to the user's updated install. Push updates to endpoints without waiting for users.
- For managed Chrome: set the `RelaunchNotification` policy, and use Extended Stable only where you must vet changes.
- Move dependencies to automated update pipelines with safety checks, instead of reacting to NVD or OSV alerts only.
- Use memory-safe languages for new parsers and codecs. Keep fuzzing for long-range interaction bugs.

## Entities

[[google]], [[google-deepmind]], [[project-zero]], [[big-sleep]], [[codemender]], [[osv]], [[openssf]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[memory-safety]], [[fuzzing]], [[vulnerability-management]], [[dependency-management]], [[coordinated-vulnerability-disclosure]], [[static-analysis]]

## Notable claims & data

- `vendor-claim`: 1072 security bugs fixed in Chrome 149 and 150; over 20 vulnerabilities blocked in May 2026; hundreds of developer hours saved per month. These are Google's figures.
- Google reports Chrome crossed 2,300 third-party dependencies.
- Google joined a $12.5M donation to Alpha-Omega and is a founding member of Akrites.

## Connections

Builds on [[project-zero-naptime-big-sleep-large-language-models-catch]] and [[google-codemender-overview]]. Compare [[deepmind-introducing-codemender-ai-agent-code-security]]. Akrites also appears in [[microsoft-3-lessons-frontier-ai-vulnerability-research]]. Related Chrome work: [[chromium-chrome-security-2026-q3-update]] and [[google-architecting-security-agentic-capabilities-chrome]].
