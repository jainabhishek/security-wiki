---
title: OWASP Top 10 for LLM Applications 2026
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [owasp, llm-top-10, prompt-injection, ai-security]
---

# OWASP Top 10 for LLM Applications 2026

> The 2026 edition of the OWASP list of ten risks for applications built on large language models.

## Overview

The 122-page document lists ten risks for a model used as a component of an application. When the model acts with tools and memory, the OWASP list for agentic applications applies instead ([[owasp-top-10-llm-applications-2026]]). Evidence label: `standard`.

## Key facts

- Order: Prompt Injection, Sensitive Information Disclosure, Excessive Agency, Supply Chain, Data and Model Poisoning, Unbounded Consumption, Misinformation, Hidden Context Exposure, Vector and Embedding Weaknesses, Improper Output Handling ([[owasp-top-10-llm-applications-2026]]).
- Method: 75 percent community vote and 25 percent incident data. The corpus holds 7,714 public incidents, and 6,639 had enough detail to classify ([[owasp-top-10-llm-applications-2026]]).
- Changes: Excessive Agency rises to third. Hidden Context Exposure replaces System Prompt Leakage (LLM08). Improper Output Handling falls to tenth ([[owasp-top-10-llm-applications-2026]]).
- LLM01 says no reliable prevention exists. It advises limiting what the model can do and what its output can reach ([[owasp-top-10-llm-applications-2026]]).
- Version: the PDF cover reads "Version 2026" with the date left blank. The resource page is dated 2026-08-03 ([[owasp-top-10-llm-applications-2026]]).
- The earlier 2025 edition had Excessive Agency as LLM06:2025. Other sources cite that number ([[openai-agent-security-enterprise]]).
- Anthropic says prompt injection has ranked first in each edition since 2023. Microsoft says it is the top entry in the 2025 edition ([[anthropic-securing-coding-agents-enterprise]], [[microsoft-defends-against-indirect-prompt-injection-attacks]]).

## Relationships

- Maintained by [[owasp]]. Sibling list: [[owasp-agentic-top-10]]. Web list: [[owasp-top-10]].
- Concept pages: [[llm-application-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[package-hallucination]], [[mcp-security]].
- The NIST AI profile SP 800-218A cites the older v1.1 of this list ([[nist-sp-800-218a-secure-software-development-practices]]).
- Maps to [[mitre-atlas]] ([[owasp-top-10-llm-applications-2026]]).

## Appears in

- [[owasp-top-10-llm-applications-2026]]
- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]]
- [[nist-ai-100-2-e2025-adversarial-machine-learning]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[openai-agent-security-enterprise]]
- [[ncsc-prompt-injection-not-sql-injection]]

## Contradictions / open questions

- LLM01 stays first in the ranking, yet it falls out of the top 10 in the raw incident ranking. The leads read this as an effect of defenses. The text does not show that effect ([[owasp-top-10-llm-applications-2026]]).
- The Appendix A mapping names MITRE ATLAS content v2026.06. The ATLAS capture in this wiki covers release 2026.11 ([[owasp-top-10-llm-applications-2026]], [[mitre-atlas]]).
