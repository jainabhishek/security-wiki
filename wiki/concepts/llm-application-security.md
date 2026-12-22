---
title: LLM application security
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [llm, owasp, ai-features, application-security]
---

# LLM application security

> LLM application security covers the risks in an AI feature that your company ships, and the controls that go around the model.

## Definition

An LLM application is software that calls a model and acts on its output. Examples are a support chatbot, a code-review bot, a search feature that reads your documents, and an agent that calls your APIs.

The OWASP Top 10 for LLM Applications 2026 covers the model as one component inside an application. When the model acts with tools and memory, the OWASP Top 10 for Agentic Applications applies instead ([[owasp-top-10-llm-applications-2026]], [[owasp-top-10-agentic-applications-2026]]). This page follows that split. Agents that work on your own code are in [[coding-agent-security]].

The OWASP 2026 project leads give one design message: "build the system around the model so that nothing important breaks when the model is fooled" (paraphrased from their letter) ([[owasp-top-10-llm-applications-2026]]).

OWASP LLM Top 10 2026, in order ([[owasp-top-10-llm-applications-2026]]):

1. LLM01 Prompt Injection
2. LLM02 Sensitive Information Disclosure
3. LLM03 Excessive Agency
4. LLM04 Supply Chain
5. LLM05 Data and Model Poisoning
6. LLM06 Unbounded Consumption
7. LLM07 Misinformation
8. LLM08 Hidden Context Exposure (renamed from System Prompt Leakage)
9. LLM09 Vector and Embedding Weaknesses
10. LLM10 Improper Output Handling

## Why it matters

**The list rests on incident data.** For the 2026 edition the OWASP team built a corpus of 7,714 public incidents and classified the 6,639 with enough detail. The final order weights the community vote 75% and incident data 25% ([[owasp-top-10-llm-applications-2026]]).

**Old flaws still decide outcomes.** Microsoft's red team reviewed more than 100 generative AI products. Its lesson is that real attacks are usually simple and aimed at the whole system. In one case an outdated FFmpeg library in a video-processing AI app allowed server-side request forgery (CWE-918). The fix was an update and network isolation of that component ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).

**AI tools carry many bugs themselves.** Google's threat group counted 2,076 AI-related CVEs from January 2025 to August 2026. In 2026 it counted 782 in AI orchestration and agent frameworks (Flowise, Langflow, LangChain, Dify, and others), mostly remote code execution and command injection ([[google-vulnerability-discovery-exploitation-trends-ai-era]]).

**Output can attack the user.** OWASP lists an August 2024 proof of concept in which invisible characters made Microsoft 365 Copilot leak a Slack MFA code ([[owasp-top-10-llm-applications-2026]]). Google says its Markdown sanitizer, which does not render external images, makes the zero-click EchoLeak image attack (CVE-2025-32711) not applicable to Gemini ([[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]).

**Poisoned knowledge is cheap.** OWASP cites a 2025 study in which as few as five poisoned documents reached about 90% attack success against a knowledge base of millions of texts ([[owasp-top-10-llm-applications-2026]]).

**Prompt injection has no fix.** See [[prompt-injection]] and [[prompt-injection-defenses]].

## What to do

Steps are for a team of 20 to 200 people that ships AI features. They are ordered by how much damage each one prevents.

1. **Treat the model as an untrusted user.** Check every output in code before it reaches a database, shell, browser, or API. Use parameterized queries, context-aware encoding, and a strict Content Security Policy ([[owasp-top-10-llm-applications-2026]], LLM10).
2. **Remove excessive agency.** Give the model the fewest tools, with the narrowest functions and permissions. Avoid open-ended tools such as a raw shell or URL fetch. A database tool that needs `SELECT` gets no `UPDATE` or `DELETE`. Run tools in the user's own context, for example with an OAuth token of minimum scope ([[owasp-top-10-llm-applications-2026]], LLM03).
3. **Keep authorization in application code.** Hold credentials and state-change power in code. Route privileged calls through a deterministic policy engine. Require human confirmation that shows the exact action for irreversible steps ([[owasp-top-10-llm-applications-2026]], LLM01 mitigations).
4. **Write a threat model for each AI feature before you build it.** Cover data poisoning, model inversion, and injection. Redo it when a setting changes ([[etsi-en-304-223-v2-1-1]], P3). Microsoft describes "SDL for AI" with six pillars: research, policy, standards, enablement, cross-functional work, and continuous improvement ([[microsoft-sdl-evolving-security-practices-ai-powered]]). See [[threat-modeling]] and [[secure-development-lifecycle]].
5. **Keep secrets out of prompts and hidden context.** Assume a user can extract the system prompt and tool schemas. OWASP says extraction matters when it exposes secrets, trust boundaries, or logic ([[owasp-top-10-llm-applications-2026]], LLM08). See [[secrets-management]].
6. **Control the data that the model retrieves.** Segment vector stores and agent memory per session and domain. Scan memory writes before commit. Allow only curated sources and record provenance ([[owasp-top-10-agentic-applications-2026]], ASI06; [[owasp-top-10-llm-applications-2026]], LLM09). NSA, CISA, and partners say to classify AI output, in general, at the same level as its input ([[cisa-ai-data-security-best-practices-securing-data]], p.7).
7. **Vet models and model artifacts like dependencies.** Keep a signed SBOM that includes an AI bill of materials. Use model signing, and remember that signing proves origin and integrity, not safety. Check that AI-suggested package names exist ([[owasp-top-10-llm-applications-2026]], LLM04). See [[sbom]] and [[package-hallucination]]. A saved model can run code when it loads, so prefer weight-only formats ([[nsa-ai-ml-supply-chain-risks-mitigations]], p.10-11). If you host the model, inspect it in an isolated environment before production ([[cisa-joint-guidance-deploying-ai-systems-securely]], p.6).
8. **Set limits on cost and rate.** Cap tokens, request rates, and spend per user. OWASP LLM06 covers cost exhaustion and model cloning. ETSI requires rate limits on external APIs against fast poisoning or reverse engineering ([[owasp-top-10-llm-applications-2026]], [[etsi-en-304-223-v2-1-1]], P6). OpenAI advises you to limit prompt and output length ([[openai-safety-best-practices]]).
9. **Add guardrails as a detective layer, not as the only control.** An LLM guardrail has the same weaknesses as the base model. Long conversations weaken it. Strict settings cause over-refusals ([[openai-implement-llm-guardrails]]). Place checks beside each side-effect tool, because input guardrails run only on the first agent ([[openai-guardrails-human-review]]).
10. **Have a human review high-stakes output, and code in particular** ([[openai-safety-best-practices]]).
11. **Log inputs, outputs, and tool calls.** ETSI says systems "shall" log system and user actions ([[etsi-en-304-223-v2-1-1]], P12). The NCSC advises logging inference requests and prompts within privacy law ([[ncsc-guidelines-secure-ai-system-development]]). Send a per-user `safety_identifier` with each OpenAI API call so the vendor can act on one user ([[openai-safety-best-practices]]). See [[agent-monitoring-and-audit-logging]].
12. **Red-team before release and on a schedule.** NIST's generative AI profile lists red-teaming for injection and for abuse that helps attacks on other systems ([[nist-ai-rmf-generative-ai-profile]], MS-2.7-007). See [[ai-red-teaming]].
13. **Write an AI incident plan.** Microsoft advises five practices: keep the basics, widen classification, add AI observability, remediate in three stages, and protect responders ([[microsoft-incident-response-ai-systems]]). See [[incident-response]].

## Evidence

- `standard`: the OWASP lists are consensus documents ([[owasp-top-10-llm-applications-2026]], [[owasp-top-10-agentic-applications-2026]]). ETSI EN 304 223 v2.1.1 (2025-12) has 13 principles with "shall" and "should" provisions ([[etsi-en-304-223-v2-1-1]]). The UK Code of Practice (2025-01-31) is the base of that standard ([[gov-code-practice-cyber-security-ai]]). NIST AI 100-2 E2025 and the NIST generative AI profile (2024-07-26) are framework documents with no technical settings ([[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-ai-rmf-generative-ai-profile]]). NIST SP 800-218A (2024-07) covers model development, not deployment ([[nist-sp-800-218a-secure-software-development-practices]]).
- `standard` (lower weight): MITRE ATLAS 2026.11 holds 16 tactics and 137 techniques, counted by script from its data file ([[mitre-atlas]]). The NCSC guidelines date from 2023-11 and do not cover agents or MCP ([[ncsc-guidelines-secure-ai-system-development]]).
- `preprint`: Microsoft's lessons from 100 products are experience-based, with no controlled experiments ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).
- `vendor-measured`: Google's CVE counts ([[google-vulnerability-discovery-exploitation-trends-ai-era]]).
- `vendor-claim` and `docs`: Microsoft's SDL for AI post gives no measurements ([[microsoft-sdl-evolving-security-practices-ai-powered]]). OpenAI's pages are `docs` ([[openai-safety-best-practices]], [[openai-implement-llm-guardrails]], [[openai-guardrails-human-review]]). The OpenAI guardrails recipe is marked archived and gives no detection rates.
- OWASP mitigation lists state what to do and give few effect sizes. Most controls here rest on authority, not on measured results.

## Tools and standards

- Standards: [[owasp-llm-top-10]], [[owasp-agentic-top-10]], [[owasp]], [[nist]], [[nist-ssdf]], [[mitre-atlas]], [[saif]], [[ncsc-uk]], [[enisa]].
- Tools: [[llamafirewall]], [[cyberseceval]], [[agentdojo]].
- Google's SAIF names two agent risks (Sensitive Data Disclosure and Rogue Actions) and three controls (Agent User Control, Agent Permissions, and Agent Observability) ([[google-saif-components-generative-ai-systems]]).

## Related concepts

- [[prompt-injection]], [[prompt-injection-defenses]] — LLM01 and its controls.
- [[ai-red-teaming]] — testing an AI feature.
- [[coding-agent-security]], [[mcp-security]], [[agent-permissions-and-approvals]] — the agentic side of the split.
- [[ai-generated-code-risks]], [[package-hallucination]] — LLM10 and LLM04 for code output.
- [[secure-coding]], [[owasp-top-10]] — classic web flaws that LLM output can reach.

## Contradictions / open questions

- **Ranking by incidents.** OWASP 2026 (2026-08-03) reports that prompt injection falls out of the top 10 by raw incident count, and it keeps it first. The leads read the gap as a defense effect. The text does not show this ([[owasp-top-10-llm-applications-2026]]). Google (2026-04-23) saw a 32% relative rise in malicious injections on the web ([[google-ai-threats-wild-current-state-prompt-injections]]).
- **Edition status.** The OWASP LLM Top 10 2026 PDF cover reads "Publication date to be set". The resource page is dated 2026-08-03 ([[owasp-top-10-llm-applications-2026]]).
- **Agentic overlap.** The OWASP LLM list and the agentic list overlap on excessive agency, supply chain, and memory. OWASP maps them in Appendix A, which this wiki read only as a table of contents ([[owasp-top-10-llm-applications-2026]], [[owasp-top-10-agentic-applications-2026]]).
- **Scope of the hosting guidance.** The joint "Deploying AI Systems Securely" guide (2024-04-15) covers organizations that host AI systems themselves. It excludes teams that only call a system that others deploy ([[cisa-joint-guidance-deploying-ai-systems-securely]], p.2).
- **Age of guidance.** The NCSC guidelines (2023-11) and the OpenAI guardrails recipe predate agent tools. Both describe older patterns ([[ncsc-guidelines-secure-ai-system-development]], [[openai-implement-llm-guardrails]]).
- **Gap.** The sources give few measured effect sizes for non-injection controls (output encoding, rate limits, retrieval segmentation). OWASP LLM02, LLM05 to LLM07, and LLM09 were read only at their opening paragraphs.

## Appears in

Standards: [[cisa-joint-guidance-deploying-ai-systems-securely]], [[cisa-ai-data-security-best-practices-securing-data]], [[nsa-ai-ml-supply-chain-risks-mitigations]], [[owasp-top-10-llm-applications-2026]], [[owasp-top-10-agentic-applications-2026]], [[owasp-securing-agentic-applications-v2]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]], [[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]], [[ncsc-guidelines-secure-ai-system-development]], [[ncsc-prompt-injection-not-sql-injection]], [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]], [[ncsc-why-cyber-defenders-need-be-ready-frontier]], [[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-ai-rmf-generative-ai-profile]], [[nist-sp-800-218a-secure-software-development-practices]], [[mitre-atlas]], [[first-common-vulnerability-scoring-system-v4-0]].

Research: [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[arxiv-cybersoceval-benchmarking-llms-capabilities-malware-analysis-thr]], [[arxiv-lessons-red-teaming-100-generative-ai-products]], [[microsoft-fides]].

Vendors: [[google-ai-threats-wild-current-state-prompt-injections]], [[google-architecting-security-agentic-capabilities-chrome]], [[google-did-user-ask-this-securing-ai-agents]], [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], [[google-saif-components-generative-ai-systems]], [[google-vulnerability-discovery-exploitation-trends-ai-era]], [[google-workspace-s-continuous-approach-mitigating-indirect]], [[meta-llama-prompt-guard-2-model-card]], [[meta-purple-llama-repository]], [[microsoft-defend-against-indirect-prompt-injection-attacks]], [[microsoft-defends-against-indirect-prompt-injection-attacks]], [[microsoft-incident-response-ai-systems]], [[microsoft-sdl-evolving-security-practices-ai-powered]], [[openai-agent-link-safety]], [[openai-building-mcp-servers-plugins-api-integrations]], [[openai-designing-agents-resist-prompt-injection]], [[openai-guardrails-human-review]], [[openai-hardening-atlas-prompt-injection]], [[openai-implement-llm-guardrails]], [[openai-improving-instruction-hierarchy-frontier-llms]], [[openai-safety-best-practices]], [[openai-security-privacy]], [[openai-understanding-prompt-injections]].
