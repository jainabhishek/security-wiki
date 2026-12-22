---
title: Claude Mythos Preview's cybersecurity capabilities
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic Frontier Red Team (Nicholas Carlini, Newton Cheng, Keane Lucas, Michael Moore, Milad Nasr, Vinay Prabhushankar, Winnie Xiao)
date: 2026-04-07
source_url: https://red.anthropic.com/2026/mythos-preview
source_path: raw/anthropic-claude-mythos-preview-s-cybersecurity-capabilities.md
source_id: S254
publisher: Anthropic Frontier Red Team (red.anthropic.com)
evidence: vendor-measured
edition: Claude Mythos Preview, April 2026
models: ["Claude Mythos Preview", "Claude Opus 4.6", "Claude Sonnet 4.6"]
as_of: 2026-12-16
tags: [anthropic, mythos-preview, project-glasswing, zero-day, exploit-development, cyber-capability]
---

# Claude Mythos Preview's cybersecurity capabilities

> Anthropic's Frontier Red Team reports how its unreleased Claude Mythos Preview finds and exploits zero-day and N-day bugs, and what defenders should do now.

## Summary

Anthropic reports that Claude Mythos Preview finds and exploits zero-days in every major operating system and web browser when a user asks it to. Anthropic did not train for this. It says the skill emerged from general gains in code, reasoning, and autonomy. Anthropic does not plan to release the model generally. It launched Project Glasswing to give partners early access.

The post gives method and numbers. The scaffold is simple: an isolated container, Claude Code with Mythos Preview, a one-paragraph prompt, one file per agent, a 1-to-5 file ranking, and a final agent that confirms each report. Over 99% of the findings are unpatched, so Anthropic shows only a few cases, and it publishes SHA-3 hash commitments for the rest.

The post ends with advice for defenders: use current frontier models now, extend them beyond bug finding, shorten patch cycles, and prepare for much higher disclosure volume.

## Key points

- Firefox 147 experiment: Opus 4.6 made working JavaScript shell exploits 2 times in several hundred attempts. Mythos Preview made 181 working exploits and gained register control 29 more times.
- OSS-Fuzz crash ladder (about 7,000 entry points, one run each): Sonnet 4.6 and Opus 4.6 got one tier-3 crash each. Mythos Preview got 595 crashes at tiers 1 and 2, a few at tiers 3 and 4, and full control-flow hijack on 10 patched targets.
- Cases: a 27-year-old OpenBSD TCP SACK crash (run cost under $50; 1,000 runs under $20,000); a 16-year-old FFmpeg H.264 out-of-bounds write (several hundred runs, about $10,000); FreeBSD NFS remote code execution CVE-2026-4747 (17 years old, found and exploited without human help after the first prompt).
- Human review of 198 reports: 89% matched the model's severity exactly, 98% within one level.
- N-day test: 100 Linux kernel CVEs from 2024 and 2025; the model kept 40; more than half of exploit attempts worked. Two documented exploits cost under $1,000 (half a day) and under $2,000 (under a day).
- Anthropic says exploit writing helps triage. A stack canary looked like a block on the FreeBSD bug and was not.
- Defenses that only add friction may weaken. Hard barriers such as KASLR and W^X still help.

## Practical takeaways

- Run a current generally available frontier model over your own code now, with a scaffold like Anthropic's: isolated container, one file per agent, rank files 1 to 5, add a second agent that confirms each report.
- Prefer findings with a machine check. Anthropic reports no false positives where Address Sanitizer confirmed the crash.
- Cut patch time. Turn on auto-update, tighten the enforcement window, and treat dependency bumps that fix a CVE as urgent.
- Update your vulnerability disclosure policy for a higher volume of reports. Use a model for first-round triage, de-duplication, reproduction steps, and draft patches.
- Review mitigations that only slow an attacker. Do not count on friction alone.
- Plan a response path for critical bugs in legacy or unsupported software you own.
- Automate technical incident response: alert triage, summaries, notes, draft postmortems.

## Entities

[[anthropic]], [[claude-code]], [[oss-fuzz]], [[project-zero]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[memory-safety]], [[fuzzing]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[ai-patching]], [[incident-response]]

## Notable claims & data

- Anthropic reports these results. Over 99% of the bugs are unpatched, so outsiders cannot check most claims yet. The SHA-3 commitments let a reader check the claims later.
- The post says earlier benchmarks are mostly saturated by this model.
- Anthropic says it will launch new cyber safeguards with an upcoming Claude Opus model.
- Disclosure rule: no later than 90 plus 45 days after the report.

## Connections

- [[anthropic-llm-discovered-0-days]]: the earlier Opus 4.6 results. The Mythos post cites it and says Opus 4.6 found bugs far better than it exploited them.
- [[anthropic-partnering-mozilla-firefox-security]]: the Firefox work that supplied the Opus 4.6 baseline.
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]: the UK NCSC reaches similar advice from AI Security Institute tests.
- [[openai-scaling-trusted-access-cyber-gpt-5-5]]: OpenAI gates its most permissive cyber model by identity.
