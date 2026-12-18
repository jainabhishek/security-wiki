---
title: Google
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [vendor, chrome, android, rust, threat-intelligence, osv]
---

# Google

> The company behind Chrome, Android, OSS-Fuzz, OSV, CodeMender, and Gemini CLI. Its teams include Project Zero, Mandiant, GTIG, and Google DeepMind.

## Overview

Google appears as a source of measurements (Android, Chrome, GTIG), tools (OSV, OSS Rebuild, CodeMender, Gemini CLI), and security frameworks (SAIF). Most posts are `vendor-claim`. A few are `vendor-measured`, where the post shows a method. Two sub-teams have their own pages: [[project-zero]] and [[google-deepmind]].

## Key facts

- Android: memory safety bugs fell below 20% of all Android vulnerabilities in 2025, for the first time, per Google. Google reports a Rust rollback rate about 4 times lower than C++ ([[google-rust-android-move-fast-fix-things]]).
- Google reports about 1,000 vulnerabilities per million lines for historic C and C++ in Android. For Rust it estimates a far lower density from about 5 million lines ([[google-rust-android-move-fast-fix-things]]).
- Pixel baseband: Google added Rust DNS parsing to the modem. The added code is 371 KB in total ([[google-bringing-rust-pixel-baseband]]).
- Exploit data (GTIG, 2026-09-30): 141 vulnerabilities were exploited from January to August 2026, against 127 in all of 2025. Only 0.23% of 2026 CVEs were seen exploited ([[google-vulnerability-discovery-exploitation-trends-ai-era]]).
- M-Trends 2026: exploits were 32 percent of initial infection vectors. Median dwell time was 14 days ([[google-m-trends-2026-report-executive-edition]]).
- OSV aggregates vulnerability databases in the OpenSSF format and adds affected versions found by bisection ([[google-osv-open-source-vulnerabilities]]).
- OSS Rebuild rebuilds PyPI, npm, and Crates.io packages and attests the result with SLSA provenance ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]).
- CodeMender pairs with OSS-Fuzz to patch findings. Google claims OSS-Fuzz has a near-zero false positive rate ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).
- Gemini Titanium (2026-12-16): Google reports 140 previously unknown Chromium vulnerabilities found with CodeMender ([[google-advancing-frontier-cyber-defense-gemini-titanium]]).
- Gemini CLI advisory: versions below 0.39.1 (and `run-gemini-cli` below 0.1.22) had a Critical flaw, CVSS 10.0, with no CVE on the page ([[google-update-gemini-cli-run-gemini-cli-trust]]).
- Gemini CLI sandbox: the default Seatbelt profile `permissive-open` allows network access. Only `strict-*` profiles limit reads ([[geminicli-sandboxing-gemini-cli]]).
- Anneal, a Rust verifier built in Lean 4, gives a conditional guarantee. Its README marks it alpha ([[google-anneal-formal-verifier-rust-built-lean-4]]).

## Relationships

- Tools: [[gemini-cli]], [[codemender]], [[big-sleep]], [[osv]], [[oss-fuzz]], [[saif]].
- Concepts: [[memory-safety]], [[ai-vulnerability-discovery]], [[prompt-injection-defenses]], [[signing-and-provenance]], [[fuzzing]], [[coordinated-vulnerability-disclosure]], [[ai-cyber-capability-and-misuse]].
- Peers: [[anthropic]], [[openai]], [[microsoft]], [[meta]]. Funds [[openssf]] work through OSS Rebuild.

## Appears in

73 source pages link to this entity. The main groups:

- Platform security: [[google-rust-android-move-fast-fix-things]], [[google-bringing-rust-pixel-baseband]], [[google-secure-design-google-s-perspective-memory-safety]], [[google-stronger-every-update-re-making-chrome-web]], [[google-architecting-security-agentic-capabilities-chrome]].
- Threat data: [[google-vulnerability-discovery-exploitation-trends-ai-era]], [[google-gtig-ai-threat-tracker-agentic-threat-activity]], [[google-m-trends-2026-report-executive-edition]].
- Tools: [[google-osv-open-source-vulnerabilities]], [[google-codemender-overview]], [[google-ai-patches]], [[geminicli-trusted-folders]].
- Prompt injection: [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], [[google-ai-threats-wild-current-state-prompt-injections]].
- Teams: [[project-zero-policy-disclosure-2026-edition]], [[deepmind-introducing-codemender-ai-agent-code-security]].

## Contradictions / open questions

- Zero-days: GTIG says exploited zero-days rose only from 8 to 11 per month ([[google-gtig-ai-threat-tracker-agentic-threat-activity]], 2026-11-16). Vendor posts from Anthropic and others describe large jumps in lab capability ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]). The two measure different things.
- OSS-Fuzz has a "near-zero" false positive rate per Google. Agentic scanners alone produce many false positives ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]). A Project Zero test found the LLM agent produced more actionable V8 bugs than Fuzzilli (45 against 37) when a crashing proof of concept was required ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- Prompt injection: Google presents layered defenses as an effective mitigation ([[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]). A preprint reports adaptive attacks pass most such defenses ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]).
- Gemini CLI: its docs say unpaid-tier and Google One users moved to Antigravity CLI on 2026-06-18 ([[geminicli-trusted-folders]]).
