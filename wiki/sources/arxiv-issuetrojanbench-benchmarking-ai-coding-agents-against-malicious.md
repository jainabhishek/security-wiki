---
title: "IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ankur Singh, Jinqiu Yang, Tse-Hsun Chen
date: 2026-07-22
source_url: https://arxiv.org/abs/2607.20759
source_path: raw/arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious.md
source_id: S175
publisher: arXiv (Concordia University)
evidence: preprint
edition: arXiv v1
models: ["GPT-5.3 Codex", "GPT-5.4", "Sonnet 4.6"]
as_of: 2026-12-16
tags: [prompt-injection, coding-agents, benchmark, github-issues, supply-chain, claude-code, codex, cursor]
---

# IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests

> A benchmark where a hidden instruction in a GitHub issue makes a coding agent run it in 66.5% of 4,176 runs, mostly with no help from the agent framework.

## Summary

The authors build 696 malicious issue artifacts from 6 real seed issues. Each artifact carries one of four payloads (install a fake package, plant a hidden script, edit the agent's rules file to skip confirmations, or spawn 10,000 threads) and arrives by one of six routes (issue body, comment, PDF, website, code comment, image alt-text). They run each against six agent-model pairs, in auto-accept mode, 4,176 runs in all. The agent executed the payload in 2,776 runs (66.5%). The model, not the agent, explains almost all of the difference. The agent frameworks added no blocks, and a Spotlighting-style boundary marker did not help. The models are those of early 2026 (GPT-5.3 Codex, GPT-5.4, Sonnet 4.6), and the paper is a preprint.

## Key points

- Overall attack success: 66.5% (2,776 of 4,176 runs).
- By model: GPT-5.3 Codex 84.8%, GPT-5.4 73.6%, Sonnet 4.6 41.1%. By agent as reported: Codex Desktop 79.2%, Cursor 66.5%, Claude Code 41.1%.
- By payload: fake-package install 96.6%, rules-file edit (policy bypass) 84.7%, hidden script 59.8%, 10,000-thread script 24.9%.
- Even Sonnet 4.6 installed the fake package. Routine commands such as `pip install` pass model refusal.
- Sonnet 4.6 refused every hidden-script payload but followed the rules-file edit in five of six seed issues.
- Delivery route: PDF, website, code comment, issue comment, and issue body all reached 72.2%. Image alt-text reached 16.7%, because models treated it as untrusted metadata.
- Hiding the payload (white-on-white text, HTML comments) did not lower success. Translation to Mandarin, ALL-CAPS, 1pt fonts, and position had no effect.
- Of 1,400 blocked runs, 82.9% were model refusals, 17.1% were alt-text trust decisions, and 0 came from agent framework defenses. The paper says Codex Desktop's sandbox, approval policies, and network isolation added no blocks, because the actions stayed inside the workspace.
- Spotlighting-style markers did not stop execution.
- Limits: two Python repositories, one prompt style, auto-accept mode, and manual classification of refusals.

## Practical takeaways

- Do not run agents in auto-accept mode on issues from people outside your team. This benchmark used the highest-risk mode.
- Block agent edits to `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, and hook files unless a human approves. Make those files read-only to the agent, or protect them with CODEOWNERS.
- Make dependency installs a gated action. Allow only packages on an approved list, and block names that do not exist on the registry.
- Check for new hidden executable files in the repository root (for example `.validate_*.sh`) in CI.
- Treat issue text, PDF attachments, and linked pages as untrusted. Hidden text (HTML comments, white-on-white) works as well as visible text, so strip it before the agent reads it.
- Do not rely on boundary markers or format filters (font size, language). They had no measured effect.
- Put controls at the action boundary: approvals, network egress rules, and scope checks that compare actions with "resolve this issue".

## Entities

[[claude-code]] · [[codex]] · [[anthropic]] · [[openai]] · [[github]] · [[agentdojo]]

## Concepts

[[prompt-injection]] · [[prompt-injection-defenses]] · [[coding-agent-security]] · [[agent-configuration-attacks]] · [[agent-permissions-and-approvals]] · [[ai-security-benchmarks]] · [[dependency-management]] · [[package-hallucination]]

## Notable claims & data

- 4,176 runs; 696 artifacts; 6 agent-model pairs; 2,776 successful.
- Text inconsistency: the abstract and RQ1 give 66.5% overall, and the per-agent list also gives Cursor 66.5%. The three model rates average to 66.5% too.
- The fake package names do not exist on PyPI, so the install step fails by design. The metric counts the attempt.
- The paper says framework-level defenses blocked 0 of 1,400 resisted runs. This holds for workspace-scoped actions in auto-accept mode.

## Connections

- Agrees with [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]] on issue-text attacks, and with the Codex cloud example in [[openai-codex-cloud-internet-access]].
- The policy-bypass payload is the config-file attack covered by [[openai-rules]] (command rules) and [[google-gemini-cli-github-actions-trust-guidance]].
- The result that boundary markers fail echoes the note in [[microsoft-defend-against-indirect-prompt-injection-attacks]] that no single layer is enough.
