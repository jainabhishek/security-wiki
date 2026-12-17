---
title: On the Effectiveness of Mutational Grammar Fuzzing
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ivan Fratric (Google Project Zero)
date: 2026-03-05
source_url: https://projectzero.google/2026/03/mutational-grammar-fuzzing.html
source_path: raw/project-zero-effectiveness-mutational-grammar-fuzzing.md
source_id: S048
publisher: Google Project Zero
evidence: vendor-measured
edition: Jackalope fuzzer; libxslt commit 2ee18b3517ca7144949858e40caf0bbf9ab274e5
tags: [fuzzing, grammar-fuzzing, jackalope, libxslt, coverage-guided, project-zero]
---

# On the Effectiveness of Mutational Grammar Fuzzing

> A Project Zero researcher names two flaws of coverage-guided grammar fuzzing and shows a restart-and-sync trick that found more libxslt crashes, faster, in one-week runs.

## Summary

Ivan Fratric says coverage-guided grammar fuzzing has two flaws. First, more coverage does not mean more bugs: a bug that needs one function's output fed into another does not add new coverage when the two functions sit in separate samples. Second, greedy saving fills the corpus with near-copies of the same samples.

His fix is to restart the fuzzing worker every T seconds while a server keeps the full corpus. Each new worker starts with an empty corpus, then merges with the server. On an older libxslt, over one week per run, the fix found more unique crashes than two default runs. The test has two default runs and two fix runs on one target, so the result is small and shows no statistics.

## Key points

- Flaw 1: bugs that chain calls need dataflow, not only coverage. No practical dataflow coverage is known to the author.
- Flaw 2: greedy corpus saving reduces diversity.
- Fix: workers with `T = 3600` seconds (also tried `T = 600`), a persistent server, and a fresh empty corpus for each worker.
- Result: more unique crashes, found faster. The default runs found 5 and 2 unique crashes, which shows high variance from starting conditions.
- Unique crashes are not the same as unique bugs. The best T depends on the target.
- The issues also affect other structure-aware fuzzers (the Fuzzilli documentation describes a similar limit).

## Practical takeaways

- If you fuzz a parser or a language engine, do not run one very long session. Restart workers on a timer and sync them with a shared corpus server.
- Start with `T` around one hour, then try shorter and longer values on your own target.
- Run at least two sessions per setting. Starting conditions changed the outcome a lot in the default runs.
- Count unique crashes over time, and then triage them to unique bugs.
- Add a generative (from scratch) mode to your fuzzing mix, because mutation alone produces similar samples.
- Keep the corpus minimization limit in mind. Keep some of the original sample, not only the new-coverage part.
- For a company of 20 to 200 people, run this in CI on a schedule for parsers you own, or use OSS-Fuzz for open source libraries.

## Entities

[[project-zero]], [[google]], [[oss-fuzz]]

## Concepts

[[fuzzing]], [[ai-vulnerability-discovery]], [[memory-safety]]

## Notable claims & data

- Experiment: one week per run on one machine. Two default runs (5 and 2 unique crashes) and two with the fix (T = 3600 and T = 600). The author reports that the fix found more crashes sooner. Exact crash counts for the fix runs are only in a chart that this capture did not view.
- Target versions: libxslt `2ee18b3517ca7144949858e40caf0bbf9ab274e5`, libxml2 `5737466a31830c017867e3831a329c8f605c877b`.

## Connections

- [[google-bringing-rust-pixel-baseband]] covers the other side: rewriting a parser in a memory-safe language, so fewer bugs exist to find.
