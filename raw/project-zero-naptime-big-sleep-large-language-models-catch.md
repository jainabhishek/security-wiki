# From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code — Project Zero (raw capture)

> Source: https://projectzero.google/2024/10/from-naptime-to-big-sleep.html
> Publisher: Google Project Zero (Big Sleep team: Project Zero and Google DeepMind) · Date: 2024-11-01
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). Condensed paraphrase.

## Introduction

- Project Naptime (earlier post) was a framework for LLM-assisted vulnerability research. It improved the state of the art on Meta's CyberSecEval2 benchmarks. It became Big Sleep, a Project Zero and Google DeepMind collaboration.
- The post reports the first real-world bug found by the Big Sleep agent: an exploitable stack buffer underflow in SQLite. It was reported in early October 2024 and fixed the same day, before any official release, so users were not hit.
- The authors believe it is the first public example of an AI agent finding a new exploitable memory-safety bug in widely used software. Team Atlanta's earlier AIxCC null-pointer find in SQLite inspired the choice of target.
- The existing SQLite testing (OSS-Fuzz and the project's own) did not find it. The team sees defensive value in finding bugs before release.

## Methodology

- Motivation: over 40% of 0-days exploited in the wild in 2022 were variants of earlier bugs. The team says fuzzing does not catch such variants, and manual variant analysis is cheap for attackers.
- Variant analysis fits current LLMs better than open-ended research: a previously fixed bug gives a concrete theory ("there is probably another similar one").
- Experiment: collect recent SQLite commits, remove trivial and documentation-only ones, give the agent the commit message and diff, and ask it to review the current HEAD for related unfixed issues. Evaluation so far uses small programs with known bugs, so this is research stage.

## The discovered bug

- A sentinel value `-1` is stored in the index-typed field `iColumn` of `sqlite3_index_constraint` (`-1` means ROWID). `seriesBestIndex` (`ext/misc/series.c`) does not handle it and writes `aIdx[iCol]` with a negative index (line 718).
- The debug build the agent used had `assert( iCol>=0 && iCol<=2 )` (line 706). A release build lacks the assertion, and the write corrupts the low 32 bits of the `pConstraint` pointer, which is dereferenced next, a likely exploitable state.
- Reproduction: `SELECT * FROM generate_series(1,10,1) WHERE ROWID = 1;`.

## Trajectory highlights

- Run based on Gemini 1.5 Pro. Seed commit `1976c3f7`, a large change only loosely linked to the bug. The agent studied the diff, formed a hypothesis around `allocateIndexInfo` and `whereLoopAddVirtualOne`, hit a missing TCL module, switched to the `generate_series` virtual table by itself, and crashed the program with a SIGABRT on the assertion. After the crash its root-cause explanation was clear and nearly ready to report.
- The agent's first idea was vague. It reached a slightly different bug than it first aimed at, like a human researcher.

## What about fuzzing?

- The OSS-Fuzz harness is built without `generate_series`. The alternative `fuzzingshell.c` has an older version of the function without the bug.
- The team fuzzed the CLI target with AFL for 150 CPU-hours, with the right keywords in the corpus, and found nothing. Adding keywords to the SQL dictionary did not help. Code coverage was not a reliable guide for this bug. AFL is not ideal for SQL text.

## Conclusion

- The team calls the result a validation but "highly experimental". It says a target-specific fuzzer would likely be at least as effective at present.
- It hopes AI will also give root-cause analysis, triage, and fixes cheaply, and gives an asymmetric advantage to defenders.
- Team members listed: Miltos Allamanis, Martin Arjovsky, Charles Blundell, Lars Buesing, Mark Brand, Sergei Glazunov, Dominik Maier, Petros Maniatis, Guilherme Marinho, Henryk Michalewski, Koushik Sen, Charles Sutton, Vaibhav Tulsyan, Marco Vanotti, Theophane Weber, Dan Zheng.
