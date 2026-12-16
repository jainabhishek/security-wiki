---
title: Introducing Gemini 3.5 Flash Cyber
type: source
created: 2026-12-16
updated: 2026-12-16
author: Raluca Ada Popa, Four Flynn
date: 2026-07-21
source_url: https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber/
source_path: raw/deepmind-introducing-gemini-3-5-flash-cyber.md
source_id: S218
publisher: Google DeepMind
evidence: vendor-claim
edition: Gemini 3.5 Flash Cyber (limited-access pilot)
models: [gemini-3.5-flash-cyber]
as_of: 2026-07-21
status:
superseded_by: []
tags: [gemini, codemender, cyber-model, cybergym, limited-access]
---

# Introducing Gemini 3.5 Flash Cyber

> Google DeepMind announces a small, cheap model fine-tuned for finding, validating, and patching vulnerabilities, offered only to governments and trusted partners through CodeMender.

## Summary

Google DeepMind reports that Gemini 3.5 Flash Cyber, built on Gemini 3.5 Flash, finds more unique vulnerabilities than larger models when CodeMender calls it many times. Google says its low cost allows commit scanning and frequent scans. Access is limited to governments and trusted partners because the model is dual-use. All results are Google's own, and the page text gives no chart values.

## Key points

- Access: limited-access pilot via [[codemender]], "soon", for governments and trusted partners. CodeMender's base capabilities are also offered with generally available Gemini models on the Gemini Enterprise Agent Platform.
- Design: many cheap calls (CodeMender calls the model up to five times for one final report on CyberGym), then sub-agents write one report.
- V8 test, fixed invocations: 55 unique confirmed issues (3.5 Flash Cyber), 47 (3.5 Flash), 36 (Claude Opus 4.6); 10 found only by 3.5 Flash Cyber.
- Evaluations: CyberGym pass@1 (competitor scores are self-reported), a Big Sleep team evaluation run without safety guardrails, and a Chrome production commit scanning pipeline with undisclosed bugs.
- Google says newer competitor models after Opus 4.6 refuse the Chrome scanning tasks because of safety guardrails, so it did not show them.
- Cloud Vulnerability Research found remote code execution and memory-corruption bugs in 2 hours and wrote an exploit that bypassed ASLR and W^X.
- Training data includes OSV.dev (over 700,000 vulnerabilities) and over 10 years of OSS-Fuzz results.

## Practical takeaways

- You cannot get this model today unless you are a government or trusted partner. Do not plan around it.
- You can use the pattern: run a cheaper model many times over many code paths, then merge results into one report.
- Run scans in the commit pipeline, not only on a schedule. Measure the number of unique confirmed issues, not the number of raw hits.
- Treat vendor benchmark charts as claims. Ask for the chart values, the run count per task, and whether competitors ran with their safety settings on.

## Entities

[[google-deepmind]], [[google]], [[codemender]], [[big-sleep]], [[osv]], [[oss-fuzz]], [[anthropic]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[ai-security-benchmarks]], [[ai-cyber-capability-and-misuse]], [[fuzzing]]

## Notable claims & data

- `vendor-claim`: 55, 47, and 36 unique V8 issues for the three models. Google ran the comparison; the test setup (invocation count, prompts) is not shown on the page.
- Google reports an exploit that bypassed ASLR and W^X with "100%" reliability. No outside party checked this.
- The Big Sleep evaluation ran "without safety guardrails". Other vendors' models may refuse the same tasks, so the comparison is not like for like.

## Connections

Builds on [[deepmind-introducing-codemender-ai-agent-code-security]] and [[google-codemender-overview]]. Evaluated on CyberGym ([[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]). Compare OpenAI's trusted-access model in [[openai-daybreak-tools-securing-every-organization-world]]. Google's Chrome pipeline use appears in [[google-stronger-every-update-re-making-chrome-web]].
