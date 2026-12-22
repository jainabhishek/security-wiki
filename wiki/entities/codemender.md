---
title: CodeMender
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [google, deepmind, ai-patching, vulnerability-discovery]
models: ["Gemini Deep Think", "Gemini 3.5 Flash Cyber", "Gemini 3.8 Flash", "Gemini Titanium"]
as_of: 2026-12-16
---

# CodeMender

> Google DeepMind's AI agent for code security. It finds, verifies, and fixes vulnerabilities, and it rewrites code to remove whole bug classes.

## Overview

Google DeepMind announced CodeMender on 2025-10-06 as an agent that is "reactive" (it patches new bugs) and "proactive" (it rewrites code to remove bug classes) ([[deepmind-introducing-codemender-ai-agent-code-security]]). In 2026 it is a Preview (Pre-GA) product in Google Cloud. It has three stages: find, verify, and fix ([[google-codemender-overview]]).

The 2025 version used Gemini Deep Think models and program analysis: static analysis, dynamic analysis, differential testing, fuzzing, and SMT solvers ([[deepmind-introducing-codemender-ai-agent-code-security]]). The 2026 docs list Gemini 3.8 Flash as the default model ([[google-codemender-overview]]).

## Key facts

- Google reports (`vendor-claim`) 72 security fixes upstreamed to open-source projects in six months. Some projects had up to 4.5 million lines ([[deepmind-introducing-codemender-ai-agent-code-security]]).
- Human researchers review every patch before it goes upstream ([[deepmind-introducing-codemender-ai-agent-code-security]]).
- Proactive example: `-fbounds-safety` annotations in libwebp. Google says they would have made CVE-2023-4863 unexploitable in annotated code ([[deepmind-introducing-codemender-ai-agent-code-security]]).
- Preview terms: limited customers, closely supervised use, not for production use ([[google-codemender-overview]]).
- Architecture: a hosted agent plus a client that is a command-line tool and a daemon. The cloud gets only targeted snippets, not full repositories. Session data stays up to 7 days ([[google-codemender-overview]]).
- Sandbox: commands run in a local process-level sandbox by default. If you turn it off, run the client in an isolated VM or container ([[google-codemender-overview]]).
- Google says it publishes no formal per-language evaluations ([[google-codemender-overview]]).
- OSS-Fuzz gives crash details to CodeMender, which makes several patch attempts and promotes the best one. The patches cover C and C++ memory-safety bugs ([[google-ai-patches]], [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).
- Quality controls in that pipeline: check the project's AI policy, test each fix in isolation, and during the beta have Google engineers review each patch ([[google-ai-patches]]).
- Google acknowledges that many AI patches have net-negative value after triage and review cost ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).
- Chrome reports (`vendor-claim`) that CodeMender and [[big-sleep]] run in CI every 24 hours and blocked more than 20 vulnerabilities in May 2026 ([[google-stronger-every-update-re-making-chrome-web]]).
- Google reports (`vendor-claim`) that Gemini 3.5 Flash Cyber in CodeMender finds and fixes bugs in internal codebases, and that access will come through CodeMender ([[deepmind-introducing-gemini-3-5-flash-cyber]]).
- Google reports (`vendor-claim`) that Gemini Titanium produced higher-quality patches than other leading models in over 97 percent of cases on Chromium. Partners get access through CodeMender ([[google-advancing-frontier-cyber-defense-gemini-titanium]]).

## Relationships

- Pairs with [[big-sleep]] (finds) and [[oss-fuzz]] (finds, then hands crashes to CodeMender) ([[google-re-securing-ai-frontier]]).
- Peers: [[codex-security]] and [[claude-security]]. The UK NCSC names CodeMender and Codex Security as examples of AI testing tools ([[ncsc-why-cyber-defenders-need-be-ready-frontier]]).
- Google's PageBreak project works with agents such as CodeMender that write fixes ([[google-agentic-hacks-real-proofs-inside-google-s]]).
- DeepMind points to pairing code verification work with CodeMender ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]).
- Concepts: [[ai-patching]], [[ai-vulnerability-discovery]], [[fuzzing]], [[coordinated-vulnerability-disclosure]].

## Appears in

- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[google-codemender-overview]]
- [[google-ai-patches]]
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]
- [[google-re-securing-ai-frontier]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[google-advancing-frontier-cyber-defense-gemini-titanium]]
- [[google-agentic-hacks-real-proofs-inside-google-s]]
- [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]

## Contradictions / open questions

- Fuzzing role: CodeMender uses fuzzing among its tools ([[deepmind-introducing-codemender-ai-agent-code-security]], 2025-10-06). OpenAI's Aardvark used none ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]], 2025-10-30).
- False positives: Google says purely agentic scanners often have high false-positive rates and that OSS-Fuzz has a "near-zero" rate ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]], 2026-07-29). Project Zero finds BigSleep ahead of Fuzzilli on actionable V8 bugs, 45 to 37 ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]], 2026-10-27). The two differ on the proof-of-concept requirement.
- Patch correctness: the sources give no independent success rate for CodeMender. Benchmarks that check patch quality are in [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]] and [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]].
- The documentation lists models that retire on 2027-01-28 ([[google-codemender-overview]]). Model claims on this page hold only as of 2026-12-16.
