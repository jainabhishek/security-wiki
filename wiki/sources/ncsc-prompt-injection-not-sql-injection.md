---
title: Prompt injection is not SQL injection (it may be worse)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Dave Chismon (UK NCSC)
date: 2025-12-08
source_url: https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection
source_path: raw/ncsc-prompt-injection-not-sql-injection.md
source_id: S161
publisher: UK National Cyber Security Centre
evidence: standard
edition: NCSC blog post, 2025-12-08
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, ncsc, confused-deputy, design]
---

# Prompt injection is not SQL injection (it may be worse)

> A UK government security blog that says prompt injection has no fix like parameterized queries, so teams must lower its impact through design.

## Summary

Dave Chismon of the NCSC argues that the SQL injection comparison misleads. SQL injection ends when the database engine can never read input as a command. An LLM has no such split: it sees only a stream of tokens. So prompt injection may never be fully mitigated. The post proposes a different frame: an LLM is an "inherently confusable deputy". Teams should reduce the likelihood and the impact, and drop the LLM if the system cannot tolerate the remaining risk. The post lists four steps: awareness, secure design, making attacks harder, and monitoring. It ties the steps to ETSI TS 104 223.

## Key points

- LLMs do not enforce a boundary between instructions and data inside a prompt.
- Detection, instruction-priority training, and data marking all add a data/instruction idea to a system that lacks one.
- A classic confused deputy (CWE-441) can be fixed. An LLM cannot, so the aim is to lower risk and impact.
- Secure design should use deterministic (non-LLM) safeguards that limit what the system can do.
- Privilege rule: when an LLM processes content from a party, its privileges drop to that party's level. An email-reading LLM must not hold privileged tools.
- Deny-lists of phrases such as "ignore previous instructions" fail because attackers can rephrase without limit.
- Be wary of products that claim to "stop" prompt injection.
- Log LLM inputs and outputs, tool calls, and API calls. Failed tool calls can show an attack in progress.

## Practical takeaways

- Treat prompt injection as a standing residual risk in the risk register. Do not accept a product claim that it is solved.
- For each LLM feature, list the tools and APIs it can call. Assume an attacker can call all of them.
- Do not give an LLM that reads outside content (email, issues, web pages) any privileged tool.
- Put hard checks in code (allowlists, permission checks) outside the model.
- Do not rely on deny-lists of attack phrases.
- Log full model input and output and every tool and API call. Alert on bursts of failed tool calls.

## Entities

[[ncsc-uk]], [[owasp]], [[owasp-llm-top-10]].

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[agent-permissions-and-approvals]], [[coding-agent-security]].

## Notable claims & data

- SQL injection is about 30 years old and peaked around 2010 (author's account).
- The post cites arXiv 2510.09023 as a sign that mitigation research is active. That paper shows adaptive attacks beat published defenses.
- The OWASP LLM Top 10 2026 cites this post for the point that LLMs have no clean parameterized-query equivalent.

## Connections

Cited by [[owasp-top-10-llm-applications-2026]]. Points to [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]] and [[arxiv-defeating-prompt-injections-design]] for design-based defense. Agrees with the deterministic-mediation stance of [[microsoft-defends-against-indirect-prompt-injection-attacks]] and [[meta-agents-rule-two-practical-approach-ai-agent]].
