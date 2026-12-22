---
title: Safety best practices (OpenAI API)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: unknown
source_url: https://developers.openai.com/api/docs/guides/safety-best-practices
source_path: raw/openai-safety-best-practices.md
source_id: S194
publisher: OpenAI API docs
evidence: docs
edition: Live docs read 2026-12-16
tags: [llm-application-security, moderation, safety-identifier, human-in-the-loop]
---

# Safety best practices (OpenAI API)

> OpenAI's developer checklist for apps built on its API: moderation, red-teaming, human review, input limits, user identifiers, and key revocation.

## Summary

This documentation page lists ten practices for building safer apps on the OpenAI API. Four relate to attacks on your app: red-team with prompt-injection tests, keep a human reviewer for high-stakes output (especially generated code), constrain input and output length, and prefer validated inputs and backend content over free-form text. Two relate to abuse tracking: require sign-in (know your customer) and send a `safety_identifier` with each request, so OpenAI can act on one user and not your whole organization. One covers key hygiene: revoke an exposed API key at once. The page describes how OpenAI's service behaves and what it recommends, so the label is `docs`.

## Key points

- Red-team for off-topic use and prompt injection (for example "ignore the previous instructions").
- Human in the loop for high-stakes domains and for code generation.
- Limit input size to reduce prompt-injection room; limit output tokens to reduce misuse.
- Use dropdowns or validated backend content where you can, in place of open text.
- `safety_identifier`: a stable, hashed per-user string. Chat Completions and Responses use the `safety_identifier` parameter; the Realtime API uses the `OpenAI-Safety-Identifier` header. It is not shared across APIs or sessions.
- Without an identifier, repeated violations can restrict model access for the whole organization.
- Revoke any exposed API key in Security settings and issue a new one.
- Report security issues through OpenAI's Coordinated Vulnerability Disclosure Program.

## Practical takeaways

- Add a per-user hashed `safety_identifier` to every request your product sends to OpenAI. Do not send raw emails or usernames.
- Treat AI-generated code like unreviewed contributor code: require human review before merge.
- Cap prompt length and output tokens on user-facing endpoints.
- Store API keys in a secrets manager, rotate them, and write a runbook to revoke a leaked key. See [[secrets-management]].
- Run a prompt-injection test set before each release of an AI feature.

## Entities

[[openai]]

## Concepts

[[llm-application-security]], [[prompt-injection]], [[ai-red-teaming]], [[secrets-management]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- None numeric. The identifier length limit for Images is 128 characters.

## Connections

Pairs with [[openai-implement-llm-guardrails]] (the detective-control view) and [[gov-code-practice-cyber-security-ai]] (government baseline for the same practices).
