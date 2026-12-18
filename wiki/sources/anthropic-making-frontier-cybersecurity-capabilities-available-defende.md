---
title: Making frontier cybersecurity capabilities available to defenders
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-02-20
source_url: https://www.anthropic.com/news/claude-code-security
source_path: raw/anthropic-making-frontier-cybersecurity-capabilities-available-defende.md
source_id: S035
publisher: Anthropic
evidence: vendor-claim
models: ["Claude Opus 4.6"]
as_of: 2026-02-20
tags: [claude-code-security, ai-vulnerability-discovery, static-analysis]
---

# Making frontier cybersecurity capabilities available to defenders

> Anthropic's announcement of Claude Code Security, a research preview that scans code for vulnerabilities and proposes patches for human approval.

## Summary

Anthropic reports that rule-based static analysis misses context-dependent flaws such as business-logic bugs and broken access control. Claude Code Security reasons over a codebase instead. Claude re-checks each finding, assigns severity and confidence, and shows it in a dashboard. A human approves every patch.

## Key points

- Limited research preview for Enterprise and Team customers (2026-02-20). Free expedited access for open-source maintainers.
- Multi-stage verification: Claude tries to disprove its own findings to cut false positives.
- Anthropic reports that Claude Opus 4.6 found over 500 vulnerabilities in production open-source code. The post gives no false-positive rate.
- Human approval is required before any change.

## Practical takeaways

- Use AI code review as an addition to rule-based SAST, not a replacement. It targets logic and access-control flaws.
- Require human approval of AI-proposed patches, and keep the severity and confidence ratings in your triage notes.
- Open-source maintainers can apply for free access.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[static-analysis]], [[secure-code-review]]

## Notable claims & data

- "Over 500 vulnerabilities" in open-source code found with Claude Opus 4.6. This is a vendor claim; the count of confirmed bugs is not given here.

## Connections

Related: [[anthropic-automated-security-reviews-claude-code]], [[anthropic-automate-security-reviews-claude-code]], [[anthropic-claude-code-security-review]].
