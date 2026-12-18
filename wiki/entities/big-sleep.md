---
title: Big Sleep
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [google, ai-vuln-discovery, project-zero, deepmind, fuzzing]
models: ["Gemini 1.5 Pro", "Gemini 3.6 flash"]
as_of: 2026-12-16
---

# Big Sleep

> The Google Project Zero and Google DeepMind agent that uses a large language model to find vulnerabilities in real code. It grew out of Project Naptime.

## Overview

Project Naptime was a framework for model-assisted vulnerability research. It became Big Sleep ([[project-zero-naptime-big-sleep-large-language-models-catch]]). The first public result was an exploitable stack buffer underflow in SQLite, reported in early October 2024 and fixed the same day, before any release ([[project-zero-naptime-big-sleep-large-language-models-catch]]).

The 2024 method was variant analysis. The agent got a recent commit message and diff, and looked for a similar unfixed bug at the current HEAD. The authors call the work "highly experimental" ([[project-zero-naptime-big-sleep-large-language-models-catch]]).

By 2026 Big Sleep ran as a production pipeline for Chrome. It reviews new commits once a day and writes proof-of-concept testcases ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).

## Key facts

- SQLite bug (2024): the agent run used Gemini 1.5 Pro. Fuzzing the CLI with AFL for 150 CPU-hours found nothing. The OSS-Fuzz harness did not include the vulnerable `generate_series` code ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- The 2024 authors say a target-specific fuzzer would likely be at least as effective at that time ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- V8 comparison, 2026-04-01 to 2026-09-30 (`vendor-measured`, Project Zero): BigSleep had 45 actionable vulnerabilities and Fuzzilli had 37. Only about 25% of the actionable bugs overlapped (20 of 81) ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- Raw reports in that window: BigSleep 441 and Fuzzilli 316. Limited to `type:vulnerability`, BigSleep had 95 and Fuzzilli had 178 ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- In a rediscovery experiment with Gemini 3.6 flash, BigSleep found about 62% of 112 historic Fuzzilli bugs. The authors call the setup biased against BigSleep ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- The authors saw no statistically significant memorization before 2026 and advise a re-check for other models ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- The authors recommend that vendors run both fuzzing and agentic analysis ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- Chrome reports (`vendor-claim`) that Big Sleep and [[codemender]] run in Chrome's CI every 24 hours across all change lists. In May 2026 they blocked more than 20 vulnerabilities from reaching production ([[google-stronger-every-update-re-making-chrome-web]]).
- Google reports (`vendor-claim`) that Big Sleep helped find a vulnerability that threat actors were about to use ([[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]).
- Google reports (`vendor-claim`) that an independently built Big Sleep evaluation, run without safety guardrails on hard bugs in Chrome and Safari, ranks Gemini 3.5 Flash Cyber above two other models ([[deepmind-introducing-gemini-3-5-flash-cyber]]).

## Relationships

- Pairs with [[codemender]]: Big Sleep finds, CodeMender fixes ([[google-re-securing-ai-frontier]]).
- Compared with [[oss-fuzz]] and with Fuzzilli, a generative JavaScript engine fuzzer ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- The 2024 post cites the Naptime result on [[cyberseceval]] 2 ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- Peers: [[codex-security]], [[claude-security]].
- Concepts: [[ai-vulnerability-discovery]], [[fuzzing]].

## Appears in

- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-re-securing-ai-frontier]]

## Contradictions / open questions

- The 2024 post (2024-11-01) says fuzzing missed the SQLite bug and a target-specific fuzzer would likely do at least as well ([[project-zero-naptime-big-sleep-large-language-models-catch]]). The 2026 post (2026-10-27) finds BigSleep ahead on actionable V8 bugs, 45 to 37 ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]). The targets, dates, and models differ. The 2026 post attributes much of the gap to the proof-of-concept requirement and to complementary bug shapes.
- Overlap: about 25% in production but about 60% in the experiment (70% with extra prompts). The authors list reasons for the gap ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- Cost per bug is not compared. The authors say neither system is tuned for it ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
