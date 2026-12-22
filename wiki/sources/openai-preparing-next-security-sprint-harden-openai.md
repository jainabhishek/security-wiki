---
title: Preparing our next security sprint to harden OpenAI
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-11-02
source_url: https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/
source_path: raw/openai-preparing-next-security-sprint-harden-openai.md
source_id: S032
publisher: OpenAI
evidence: vendor-claim
tags: [openai, codex, security-sprint, bug-bounty, ai-vulnerability-discovery]
---

# Preparing our next security sprint to harden OpenAI

> OpenAI announces a second internal security sprint that uses its models and an outside firm, and says its last sprint put 25% of product engineers on fixing weaknesses.

## Summary

OpenAI reports it will run another internal security sprint with the firm Cathedral. Researchers use OpenAI models next to OpenAI teams to test defenses. OpenAI also raises its bug bounty rewards for critical findings and expands model access for defenders.

## Key points

- OpenAI reports that 25% of its product engineers worked on finding and fixing weaknesses in the last sprint, using Codex.
- Engineers used Codex to investigate findings, reproduce vulnerabilities in isolated environments, and prepare patches for human review.
- Bug bounty: rewards for critical findings more than quadruple.
- OpenAI reports a $1 billion commitment in subsidized access over six months for defenders (via "Daybreak").
- OpenAI says traditional defenses alone are no longer enough and calls for continuous find-and-fix loops.

## Practical takeaways

- Treat AI-assisted find-and-fix as a recurring, staffed program, not a one-time scan: assign engineers, run reproductions in isolated environments, and keep human review of every patch.
- Review your own bug bounty or disclosure reward levels against the cost of an exploited critical bug.

## Entities

[[openai]], [[codex]], [[codex-security]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]]

## Notable claims & data

- 25% of product engineers on one sprint. OpenAI reports this; no outside check is given.
- "More than quadrupling" critical-finding rewards. No dollar amounts are given in the post.

## Connections

Related vendor posts on AI-assisted defense: [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]].
