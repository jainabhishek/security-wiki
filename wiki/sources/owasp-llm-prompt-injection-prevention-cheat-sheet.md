---
title: OWASP LLM Prompt Injection Prevention Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living (read 2026-12-16)
source_url: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
source_path: raw/owasp-llm-prompt-injection-prevention-cheat-sheet.md
source_id: S184
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living page, read 2026-12-16
tags: [owasp, prompt-injection, cheat-sheet, guardrails, agents]
---

# OWASP LLM Prompt Injection Prevention Cheat Sheet

> An OWASP checklist of prompt injection attack types and layered defenses, with a smoke-test method and a rule that real enforcement lives outside the model.

## Summary

The sheet lists many attack types: direct, indirect, encoded, multilingual, typoglycemia, Best-of-N, markdown exfiltration, multi-turn, RAG poisoning, and agent attacks. It then lists defenses. It says input filters and prompt wording are not security boundaries. Enforcement must sit in code at the tool boundary: permission checks, argument validation, least privilege, and approvals for risky actions. The sheet adds guidance on hidden text in documents, on untrusted conversation history from clients, and on how to test and report results. It is a community guide, not a formal standard.

## Key points

- Input screening is a signal for logging and review, not a boundary. Keyword filters miss paraphrases, other languages, and encodings.
- Normalize text before you screen it. NFKC does not remove zero-width characters. Unicode tag characters (U+E0000 to U+E007F) can carry hidden instructions.
- Best-of-N: the sheet cites Hughes et al. for 89% success on GPT-4o and 78% on Claude 3.5 Sonnet with up to 10,000 augmented prompts per request (2024, tested models only).
- Hidden document text: the sheet cites a study of 196,682 resumes where over 90% of hidden prompts held no explicit instruction. Check all hidden text.
- Conversation history sent by a client is untrusted, including each message `role`. Keep the authoritative transcript on the server.
- An approval in a transcript does not authorize the next call. Re-check authorization at execution time.
- A guardrail LLM can be injected too. Use a purpose-trained classifier with a different attack surface, and log every guardrail decision.
- CaMeL splits a privileged planner, a quarantined parser with no tools, and an interpreter that enforces capability policies. Its authors say the released code is a research artifact.
- Testing: grade by observable outcome (marker disclosure, tool use, external disclosure). Count missing telemetry as "inconclusive". Report numerator and denominator.

## Practical takeaways

- Put authorization and argument validation in the code that runs the tool, not in the prompt.
- Give each tool the smallest scope it needs. Use read-only database accounts for LLM features.
- For coding agents, run security checks in a pre-execution hook outside the model. Block the action when the check fails or times out.
- Require human approval only for risky actions, and show the reviewer the real arguments. Too many prompts cause fatigue.
- Strip or sanitize HTML and markdown in model output before you render it. Block image URLs to unknown hosts.
- Rebuild chat history on the server from stored messages. Never trust `role` fields that come from a client.
- Run a smoke test with dummy data and instrumented tools in every language you support. Include benign requests to measure false positives.
- Keep a kill switch for each AI feature.

## Entities

[[owasp]], [[owasp-llm-top-10]], [[owasp-agentic-top-10]], [[openai]], [[google-deepmind]], [[anthropic]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[ai-red-teaming]]

## Notable claims & data

- Best-of-N figures are second-hand from Hughes et al. and tied to 2024 models.
- The sheet reports a hidden-prompt study from USENIX Security 2026 (arXiv 2605.28999). This page did not check the paper.
- The sheet's attack list includes the GitLab Duo remote prompt injection research as the original case study.

## Connections

- Points to [[openai-guardrails-human-review]] for the OpenAI API.
- Summarizes CaMeL from [[arxiv-defeating-prompt-injections-design]].
- Related to [[owasp-ai-agent-security-cheat-sheet]], [[owasp-top-10-llm-applications-2026]], and [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
