---
title: Project Zero
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-22
tags: [google, vulnerability-research, disclosure, big-sleep, fuzzing]
---

# Project Zero

> Google's team of security researchers. It finds bugs in widely used software, sets a public disclosure deadline, and co-developed Big Sleep.

## Overview

Project Zero reports bugs to vendors and publishes them after a deadline. In November 2026 it announced a shorter schedule ([[project-zero-policy-disclosure-2026-edition]]). It also publishes measurements of AI bug-finding against fuzzing ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]). Its blog posts are Google's own measurements.

## Key facts

- Old policy "90 + 30" (since 2021): 90 days to fix, then 30 days of soak time for patch rollout ([[project-zero-policy-disclosure-2026-edition]]).
- New schedule: "Full 90" from 2026-11-13, "Full 60" from 2027-02-02, "Full 30" from 2028-01-03. The grace period and variant policy go away ([[project-zero-policy-disclosure-2026-edition]]).
- Remaining exceptions: bugs exploited in the wild, bugs already public, and vendor requests to publish ([[project-zero-policy-disclosure-2026-edition]]).
- Project Zero says it now finds "several vulnerabilities a week" in targets that once gave a few a year ([[project-zero-policy-disclosure-2026-edition]]).
- In 2024 the Naptime and Big Sleep work found an SQLite bug with Gemini 1.5 Pro and debugger tools. Fuzzing missed it because the OSS-Fuzz build omitted the extension ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- Over six months (2026-04-01 to 2026-09-30), BigSleep filed 45 actionable V8 vulnerabilities and Fuzzilli filed 37. About 25% of production findings overlapped, against about 60% in a controlled experiment ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- In an experiment on 112 historic Fuzzilli bugs, the agent rediscovered about 62% ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- A March 2026 post shows two flaws in mutational grammar fuzzing and a fix with per-worker fresh corpora ([[project-zero-effectiveness-mutational-grammar-fuzzing]]).
- A 2026 post lists interim mitigations while a fix ships: feature flags, filtering, hotpatching, and alternate update channels ([[project-zero-fix-bug-fix]]).

## Relationships

- Part of [[google]]. Co-developer of [[big-sleep]] with [[google-deepmind]].
- Concepts: [[coordinated-vulnerability-disclosure]], [[fuzzing]], [[ai-vulnerability-discovery]], [[memory-safety]].
- Related: [[anthropic]] also moves to shorter disclosure times (see below).

## Appears in

- [[project-zero-policy-disclosure-2026-edition]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]
- [[project-zero-effectiveness-mutational-grammar-fuzzing]]
- [[project-zero-fix-bug-fix]]
- [[google-expanding-transparency-google-alphabet-vrp-disclosure-policy]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]

## Contradictions / open questions

- Anthropic sets 30 days (high or critical) or 45 days (other) from 2027-01-01, with a 30-day post-patch wait. Project Zero moves 90, 60, then 30 days, with no soak time. Both reason that AI rediscovery shortens the safe wait. The schedules differ ([[project-zero-policy-disclosure-2026-edition]], [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]]).
- The Big Sleep SQLite post (2024-11-01) is a `vendor-claim`. The 2026 comparison is `vendor-measured`.
