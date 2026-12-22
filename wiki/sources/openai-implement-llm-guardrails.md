---
title: How to implement LLM guardrails (OpenAI Cookbook)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Colin Jarvis (OpenAI)
date: unknown
source_url: https://developers.openai.com/cookbook/examples/how_to_use_guardrails
source_path: raw/openai-implement-llm-guardrails.md
source_id: S195
publisher: OpenAI Developers
evidence: docs
edition: Archived cookbook recipe (uses gpt-4o-mini)
tags: [guardrails, llm-application-security, input-validation, moderation]
---

# How to implement LLM guardrails (OpenAI Cookbook)

> An archived OpenAI cookbook recipe that builds a topical input guardrail and a scored output moderation guardrail, and lists their limits.

## Summary

The recipe defines a guardrail as a detective control around an LLM. It builds two examples with `gpt-4o-mini`: an input guardrail that returns `allowed` or `not_allowed` for a topic, run in parallel with the main call; and an output guardrail that scores a response from 1 to 5 (G-Eval style) and blocks a score of 3 or higher. It states the limits: an LLM guardrail has the same weaknesses as the base model, long conversations weaken it, and strict guardrails cause over-refusals. The page is marked archived and may use outdated models or APIs. It is documentation with example code, so the label is `docs`. It gives no measured detection rates.

## Key points

- Input guardrail types: topical, jailbreak, prompt injection. Output types: hallucination check, moderation, syntax check.
- Run the guardrail and the LLM call in parallel to hide latency. Cancel the LLM call if the guardrail blocks.
- A prompt injection that fools the main LLM can also fool an LLM-based guardrail.
- Long conversations dilute instructions. A guardrail that reads only the latest message reduces this risk.
- Tune thresholds with an evaluation set and a confusion matrix. Use a low threshold where a miss is costly (jailbreaks).
- Mix LLM checks with rule-based or classic ML detectors, and roll out gradually with monitoring.

## Practical takeaways

- Do not use an LLM guardrail as your only defense against prompt injection. Add deterministic controls: allow-lists, schema validation, least-privilege tool access, and human approval.
- Validate structured output against a schema in code before you pass it to downstream functions.
- Build a labeled evaluation set of attacks and benign requests. Track false positives and false negatives for each guardrail change.
- Log blocked requests and review them to find new attack patterns.

## Entities

[[openai]]

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[llm-application-security]], [[ai-red-teaming]]

## Notable claims & data

- Example blocking threshold: moderation score of 3 or higher on a 1-5 scale. This is an example, not a recommendation for all cases.

## Connections

Contrast with deterministic enforcement in [[microsoft-fides]]. Companion checklist: [[openai-safety-best-practices]].
