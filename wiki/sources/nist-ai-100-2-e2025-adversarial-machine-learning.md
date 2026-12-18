---
title: NIST AI 100-2 E2025, Adversarial Machine Learning
type: source
created: 2026-12-16
updated: 2026-12-16
author: Apostol Vassilev, Alina Oprea, Alie Fordyce, Hyrum Anderson, Xander Davies, Maia Hamin
date: 2025-03
source_url: https://csrc.nist.gov/pubs/ai/100/2/e2025/final
source_path: raw/nist-ai-100-2-e2025-adversarial-machine-learning.md
source_id: S181
publisher: NIST
evidence: standard
edition: NIST AI 100-2 E2025 (final 2025-03-24; corrected PDF 2025-04-01; planning note 2025-06-03)
tags: [nist, adversarial-ml, taxonomy, prompt-injection, agents]
---

# NIST AI 100-2 E2025, Adversarial Machine Learning

> NIST's shared vocabulary for attacks on AI systems: how to classify them, what each one breaks, and which mitigations exist and where they fall short.

## Summary

The report sorts attacks on predictive AI and on generative AI. It classifies each attack by system type, life cycle stage, attacker goal, attacker capability, and attacker knowledge. For software teams that use LLM agents, the most relevant parts are Section 3.3 to 3.5. They define direct prompt injection, indirect prompt injection, and the agent case. The report states that current mitigations give no full protection, and it advises designers to assume that injection can happen when a model reads untrusted input. The page lists a June 2025 planning note about an error on page x, and a corrected PDF from April 2025.

## Key points

- Attack classes for GenAI: supply chain (data and model poisoning), direct prompting, indirect prompt injection, and agent attacks.
- Four data paths into a GenAI system: system prompts, runtime third-party data (RAG), output handling, and agents (Sec. 3.1.1).
- Indirect prompt injection (NISTAML.015) breaks availability, integrity, or privacy. A third party mounts it by controlling a resource the model reads.
- Privacy examples: forwarding email to the attacker, sending data to an attacker URL, and leaking data through markdown image rendering.
- Self-propagating injections can act as worms, for example through an email client.
- Design advice from NIST: assume injection is possible; use several LLMs with different permissions; let models reach untrusted sources only through well-defined interfaces.
- Detection classifiers are useful as an extra layer, but they can be attacked and can fail like the model they watch.
- Evaluations show only one point in time. NIST recommends continuous evaluation after release.
- Section 4.1 states that robust ML is mathematically hard and that mitigation work is "ad hoc and fallible".

## Practical takeaways

- Use the NIST terms (direct prompt injection, indirect prompt injection, availability, integrity, privacy) in your threat model for AI features. This makes reviews and incident reports comparable.
- Split agent permissions: one model reads untrusted content with no tools, a second model holds the tools. This follows NIST's "multiple LLMs with different permissions" advice.
- Turn off or sanitize markdown image rendering in AI outputs that reach a browser, to close the URL-exfiltration path.
- Re-run your prompt injection tests after each model or prompt change. One run does not stay valid.

## Entities

[[nist]], [[mitre-atlas]], [[agentdojo]], [[owasp-llm-top-10]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[ai-red-teaming]], [[ai-security-benchmarks]], [[coding-agent-security]]

## Notable claims & data

- NIST states that no theoretically secure ML algorithm exists for many tasks (Sec. 4.1.2).
- NIST says agent-specific security research is "still in its early stages" as of March 2025.
- Only the sections listed in the raw capture were read in full. The predictive AI sections were skimmed.

## Connections

- Confirms the injection limits reported in [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]] and [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
- Pairs with [[nist-ai-rmf-generative-ai-profile]] (NIST AI 600-1) and [[nist-ai-risk-management-framework]].
- Names AgentDojo, which is the subject of [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]].
