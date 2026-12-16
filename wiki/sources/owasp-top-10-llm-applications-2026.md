---
title: OWASP Top 10 for LLM Applications 2026
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP GenAI Security Project (leads Steve Wilson and Rock Lambros)
date: 2026-08-03
source_url: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/
source_path: raw/owasp-top-10-llm-applications-2026.md
source_id: S160
publisher: OWASP GenAI Security Project
evidence: standard
edition: OWASP Top 10 for LLM Applications, Version 2026 (the PDF cover leaves the publication date blank)
models: []
as_of:
status:
superseded_by: []
tags: [owasp, llm-top-10, prompt-injection, excessive-agency, ai-security]
---

# OWASP Top 10 for LLM Applications 2026

> The 2026 edition of the OWASP list of the ten most critical risks for applications built on large language models, ranked for the first time with both a community vote and an incident corpus.

## Summary

The 122-page document lists ten risks. Prompt Injection stays first. Excessive Agency rises to third. Hidden Context Exposure replaces System Prompt Leakage. The leads weight the final order 75 percent community vote and 25 percent incident data. The incident corpus has 7,714 public incidents, of which 6,639 had enough detail to classify. The leads say the list covers the model as a component of an application. When the model acts with tools and memory, the OWASP Top 10 for Agentic Applications applies instead. Each entry gives a description, examples, mitigations, and attack scenarios. Appendix A maps the entries to other frameworks. This capture covers pages 1-16, 23-29, and 55-57 in full, plus the opening of every other entry.

## Key points

- The ten entries, in order: Prompt Injection, Sensitive Information Disclosure, Excessive Agency, Supply Chain, Data and Model Poisoning, Unbounded Consumption, Misinformation, Hidden Context Exposure, Vector and Embedding Weaknesses, Improper Output Handling.
- Movement from 2025: Excessive Agency up to third; Unbounded Consumption up four places; Improper Output Handling down from fifth to tenth (page 7).
- LLM01 states that no reliable prevention exists today and that defense is architectural: assume the instruction boundary will be bypassed and limit what the model can do and what its output can reach.
- LLM01 gives 11 mitigations. The ones that bound damage are least privilege in application code, a deterministic policy engine, human confirmation that shows the exact action, and the Rule of Two.
- LLM01 cites Nasr et al. (2025): static attack success near zero, adaptive attack success above 90 percent for most of 12 defenses.
- LLM03 names three root causes: excessive functionality, excessive permissions, excessive autonomy. It tells teams to avoid open-ended tools such as "run a shell command".
- LLM04 flags coding-assistant package hallucination (slopsquatting) and says a valid model signature proves origin and integrity, not safety.
- LLM10 adds terminal and renderer risks: ANSI escape sequences, OSC 52 clipboard hijacking, and auto-rendered Markdown images that leak data.
- Prompt Injection falls out of the top 10 in the raw incident ranking. The leads read that as a defense effect, not as lower risk.

## Practical takeaways

- Use the Rule of Two as a gate for each AI agent: an agent that combines untrusted input, sensitive data, and state change or external communication needs per-action human approval.
- Give each agent tool the smallest function and the smallest credential it needs. Replace open-ended tools (shell, URL fetch) with narrow tools that have strict input schemas.
- Run privileged tool calls through code that checks policy, not through the model's own judgment.
- Pin and verify every MCP server and tool package, and read tool descriptions for hidden instructions.
- Check that each AI-suggested dependency exists and is the intended package before you add it.
- Strip invisible Unicode (tag block, variation selectors, zero-width characters) at ingest and render points.
- In agent UIs that your team builds, turn off auto-rendering of Markdown images and link previews, and strip ANSI and OSC control characters from model output.
- Test defenses against an attacker who knows them, not only against a fixed attack list.

## Entities

[[owasp]], [[owasp-llm-top-10]], [[owasp-agentic-top-10]], [[owasp-top-10]], [[owasp-asvs]], [[mitre-atlas]], [[nist]], [[sigstore]].

## Concepts

[[llm-application-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[mcp-security]], [[package-hallucination]], [[sbom]], [[software-supply-chain-security]], [[signing-and-provenance]].

## Notable claims & data

- Corpus: 7,714 incidents collected, 6,639 classified; weighting 75 percent vote, 25 percent data.
- Fine-tuning API as a gradient oracle: 65 to 82 percent attack success on Gemini (Labunets et al., 2025, as cited).
- Five poisoned documents reached about 90 percent attack success on a knowledge base of millions of texts (W. Zou et al., 2025, as cited).
- The PDF is marked "Version 2026" with the publication date left blank. Re-check the final edition before you cite page numbers.

## Connections

Cites and builds on [[ncsc-prompt-injection-not-sql-injection]], [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[meta-agents-rule-two-practical-approach-ai-agent]], [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-defeating-prompt-injections-design]], and [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]].
