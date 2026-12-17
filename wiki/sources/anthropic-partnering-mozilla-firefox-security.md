---
title: Partnering with Mozilla on Firefox security
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-03-06
source_url: https://www.anthropic.com/news/mozilla-firefox-security
source_path: raw/anthropic-partnering-mozilla-firefox-security.md
source_id: S257
publisher: Anthropic
evidence: vendor-measured
edition: Firefox 148.0; mfsa2026-13
models: ["Claude Opus 4.6"]
as_of: 2026-12-16
tags: [anthropic, mozilla, firefox, zero-day, task-verifier, patching-agent, disclosure]
---

# Partnering with Mozilla on Firefox security

> Anthropic reports that Claude Opus 4.6 found 22 Firefox vulnerabilities in two weeks, and it lists the methods that made the reports useful to Mozilla.

## Summary

Anthropic worked with Mozilla on Firefox. Claude Opus 4.6 scanned nearly 6,000 C++ files and produced 112 unique reports. Mozilla rated 14 of the 22 vulnerabilities high severity. Fixes shipped in Firefox 148.0. Anthropic reports that this is almost a fifth of all high-severity Firefox bugs fixed in 2025.

Anthropic also tested exploit writing. Several hundred runs, about $4,000 in API credits, produced two working exploits, and those only in a test environment without the browser sandbox. Anthropic concludes that Opus 4.6 finds bugs far better than it exploits them, and that finding costs about an order of magnitude less.

The post gives advice for maintainers and reporters: use task verifiers, send minimal test cases, proofs of concept, and candidate patches.

## Key points

- 22 vulnerabilities in February 2026, more than any single month of 2025; 14 rated high by Mozilla.
- First use-after-free reported after 20 minutes; 50 more crashing inputs appeared while the team validated it.
- Mozilla told Anthropic to submit findings in bulk, without validating each one.
- Exploit test: required reading and writing a local file; 2 successes in several hundred runs.
- A patching agent needs two checks: the bug no longer triggers, and tests pass.
- Anthropic says its CVD principles follow industry norms for now and may change.

## Practical takeaways

- Build a task verifier for your own codebase: a script that reruns the original trigger, plus your test suite. Give it to any agent that writes patches.
- Review AI-written patches as strictly as outside patches.
- When you report AI-found bugs to a project, include a minimal test case, a proof of concept, and a candidate patch.
- Ask a maintainer how they want reports (one at a time or in bulk) before you send many.
- Do not count on sandbox and defense-in-depth layers being absent for attackers. The post shows they stopped these exploits, so keep browser and process sandboxes on.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[coordinated-vulnerability-disclosure]], [[memory-safety]], [[secure-code-review]], [[ai-security-benchmarks]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- The "almost a fifth" comparison is Anthropic's figure. It uses Mozilla's count of high-severity bugs fixed in 2025.
- Anthropic names CyberGym as a benchmark that Opus 4.5 nearly solved in late 2025.
- Anthropic says its Firefox exploits are "crude" and do not prove a full browser attack.

## Connections

- [[anthropic-llm-discovered-0-days]]: the earlier post with the 500-bug claim and the scaffold.
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: reuses the Firefox 147 exploit experiment as a benchmark and reports far higher success.
- [[github-ai-supported-vulnerability-triage-github-security-lab]]: another view of triage for AI findings.
