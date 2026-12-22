---
title: "Introducing CodeMender: an AI agent for code security"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Raluca Ada Popa, Four Flynn
date: 2025-10-06
source_url: https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security/
source_path: raw/deepmind-introducing-codemender-ai-agent-code-security.md
source_id: S225
publisher: Google DeepMind
evidence: vendor-claim
edition: CodeMender early results, October 2025 (Gemini Deep Think based)
models: []
as_of:
status:
superseded_by: []
tags: [codemender, ai-patching, gemini, libwebp, bounds-safety]
---

# Introducing CodeMender: an AI agent for code security

> Google DeepMind presents CodeMender, an agent that finds root causes, writes patches, validates them with program analysis tools, and rewrites code to remove bug classes.

## Summary

CodeMender uses Gemini Deep Think models with program analysis tools (static and dynamic analysis, differential testing, fuzzing, SMT solvers) and a critique agent. Google reports 72 security fixes upstreamed to open-source projects in six months. It also applies compiler bounds-checking annotations to existing code. Human researchers review every patch before it goes upstream. The results are Google's own.

## Key points

- Reactive and proactive: patch new bugs, and rewrite code to use safer APIs and data structures.
- Validation gate: only patches that fix the root cause, work, cause no regressions, and follow style rules reach human review.
- Tools: debugger, source code browser, static and dynamic analysis, differential testing, fuzzing, SMT solvers.
- Multi-agent: an LLM critique tool compares original and modified code and triggers self-correction. An LLM judge checks functional equivalence.
- Example: a crash showed a heap buffer overflow, but the cause was wrong stack management of XML elements during parsing.
- libwebp: `-fbounds-safety` annotations. Google says they would have made CVE-2023-4863 unexploitable.
- 72 fixes upstreamed in six months, including to projects up to 4.5 million lines.

## Practical takeaways

- Copy the validation gate for any AI patch: root cause fixed, tests pass, no regressions, style followed, then human review.
- Use a second model or tool as a critic that compares the original and changed code.
- For C and C++ code, consider compiler bounds checks such as clang `-fbounds-safety`. The page shows an AI agent can add the annotations at scale.
- Keep a human reviewer on every AI patch until you have measured its error rate.

## Entities

[[codemender]], [[google-deepmind]], [[google]], [[big-sleep]], [[oss-fuzz]]

## Concepts

[[ai-patching]], [[ai-vulnerability-discovery]], [[memory-safety]], [[fuzzing]], [[static-analysis]], [[secure-by-design]]

## Notable claims & data

- `vendor-claim`: 72 upstreamed fixes in six months; the bounds-safety claim about CVE-2023-4863 is Google's judgment, not a test result.
- The page gives no false-patch rate. Compare [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], which measured semantically wrong patches among patches that passed automatic checks: 16 to 21% for the high-accuracy contest systems and 38 to 46% for two baseline agents.

## Connections

Extended by [[deepmind-introducing-gemini-3-5-flash-cyber]] (July 2026) and [[google-codemender-overview]]. Used in [[google-stronger-every-update-re-making-chrome-web]]. Parallel work: [[openai-introducing-aardvark-openai-s-agentic-security-researcher]]. Builds on [[project-zero-naptime-big-sleep-large-language-models-catch]].
