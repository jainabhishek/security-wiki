---
title: "Introducing Aardvark: OpenAI's agentic security researcher"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2025-10-30
source_url: https://openai.com/index/introducing-aardvark/
source_path: raw/openai-introducing-aardvark-openai-s-agentic-security-researcher.md
source_id: S224
publisher: OpenAI
evidence: vendor-claim
edition: Aardvark private beta, October 2025 (renamed Codex Security, 2026-03-06)
models: [gpt-5]
as_of: 2025-10-30
status: superseded
superseded_by: [openai-codex-security-now-research-preview]
tags: [aardvark, codex-security, threat-model, gpt-5, private-beta]
---

# Introducing Aardvark: OpenAI's agentic security researcher

> OpenAI's October 2025 announcement of Aardvark, a GPT-5 agent that builds a threat model, scans commits, validates bugs in a sandbox, and proposes patches. It is now Codex Security.

## Summary

OpenAI describes a four-stage pipeline: analysis (threat model), commit scanning, validation in a sandbox, and patching with Codex. The agent uses LLM reasoning and tools, not fuzzing or software composition analysis. OpenAI reports a 92% recall on "golden" test repositories and ten CVEs in open-source projects. A banner on the page says that Aardvark became Codex Security on 2026-03-06.

## Key points

- Pipeline: threat model of the repository, commit-level scanning (and a history scan on first connection), sandboxed validation, and a Codex-generated patch with one-click application after human review.
- It uses no fuzzing and no software composition analysis. It reads code, writes and runs tests, and uses tools.
- OpenAI reports 92% recall of known and synthetically introduced bugs on golden repositories. The page gives no method.
- Ten CVEs in open-source projects. Planned free scanning for selected non-commercial open-source repositories.
- Outbound coordinated disclosure policy changed to avoid rigid deadlines.
- OpenAI reports 40,000+ CVEs in 2024 and about 1.2% of commits introducing bugs.

## Practical takeaways

- Read this page as history. Use the Codex Security pages ([[openai-codex-security-now-research-preview]], [[openai-codex-security]]) for current behavior.
- The design is a useful template for any in-house setup: threat model, commit scan, sandbox validation, patch with review.
- Plan a disclosure policy for bugs your AI scanners find in other people's code.

## Entities

[[openai]], [[codex-security]], [[codex]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- `vendor-claim`: 92% recall, ten CVEs, 1.2% of commits introduce bugs. No method shown.
- OpenAI says Aardvark skips fuzzing; Google's CodeMender ([[deepmind-introducing-codemender-ai-agent-code-security]]) uses fuzzing among its tools. The two designs differ on this point.

## Connections

Superseded by [[openai-codex-security-now-research-preview]]. Parallel work from Google: [[deepmind-introducing-codemender-ai-agent-code-security]]. Later program: [[openai-daybreak-tools-securing-every-organization-world]].
