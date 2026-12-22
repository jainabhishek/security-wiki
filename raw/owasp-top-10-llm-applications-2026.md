# OWASP Top 10 for LLM Applications 2026 — OWASP GenAI Security Project (raw capture)

> Source: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/ (download: https://genai.owasp.org/download/56857/)
> Publisher: OWASP GenAI Security Project · Date: 2026-08-03 (resource page date)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the resource page and on its 122-page PDF (condensed paraphrase). Read in full: pages 1-16 (front matter, letter, what is new, LLM01 start), 23-29 (LLM03, LLM04 start), 55-57 (LLM10), and the opening Description of every other entry. Appendix A framework mappings, appendix B, and references were not read. The PDF cover says "Version 2026" and "[Publication date to be set]", so the PDF may be a pre-release build.

## Resource page

- The page only describes the document: community guide to the most critical risks for apps built on large language models (LLMs), written by hundreds of experts, "grounded in thousands of real-world AI security incidents".
- It maps risks to NIST, MITRE ATLAS, CWE, and the OWASP Top 10 for Agentic Applications.
- License: CC BY-SA 4.0. Revision history: v1.0 2023-08-01, v1.1 2023-10-16, Version 2025 2024-11-18, Version 2026 (release date blank in the PDF).

## The ten entries (order from the table of contents)

1. LLM01:2026 Prompt Injection
2. LLM02:2026 Sensitive Information Disclosure
3. LLM03:2026 Excessive Agency
4. LLM04:2026 Supply Chain
5. LLM05:2026 Data and Model Poisoning
6. LLM06:2026 Unbounded Consumption
7. LLM07:2026 Misinformation
8. LLM08:2026 Hidden Context Exposure (renamed from System Prompt Leakage)
9. LLM09:2026 Vector and Embedding Weaknesses
10. LLM10:2026 Improper Output Handling

## Letter from the project leads (page 5)

- Message: build the system around the model so that nothing important breaks when the model is fooled.
- New method for 2026: the team built a corpus of 7,714 public incidents (public vulnerability databases plus an AI-harm database) and classified 6,639 that had enough detail.
- Final ranking weights: community vote 75 percent, incident data 25 percent.
- Prompt Injection falls out of the top 10 when ranked by raw incident count. The leads read this as a defense effect: teams fight it hard, so fewer clean exploits reach public databases. It stays at number one.
- Misinformation: voters placed it near the bottom, the incident record near the top. The list seats it in the middle (7th).

## What is new (pages 6-7)

- Excessive Agency rose to 3rd place.
- Unbounded Consumption rose four places.
- Improper Output Handling fell from 5th to 10th.
- Sensitive Information Disclosure held 2nd.
- System Prompt Leakage became Hidden Context Exposure.
- Folded-in risks: Prompt Injection now covers cross-modal attacks (instructions hidden in an image or audio). Supply Chain now covers a promoted model artifact that is not what it claims to be. Data and Model Poisoning now covers fine-tuning subversion. Improper Output Handling now covers insecure code that assistants generate at scale.
- Boundary rule: this list covers the model as a component inside an application. When the model becomes an actor (tools, memory, downstream consequences), the risk moves to the OWASP Top 10 for Agentic Applications (ASI).

## LLM01:2026 Prompt Injection (pages 10-16)

- Definition: any input (direct user input, retrieved content, tool output, image, audio, video, intermediate reasoning, persistent memory) that changes model behavior in a way the developer did not intend.
- Core point: LLMs make no architectural split between instructions and data, so there is no equivalent to parameterized queries (cites NCSC, 2025).
- Three deployment properties make it worse: context-window pooling, memory persistence, agentic execution.
- Anatomy has three axes: delivery surface, propagation behavior (single-shot, multi-step, cross-session, self-replicating), and encoding (plain text, base64, invisible Unicode, multimodal, low-resource language).
- Indirect injection surfaces by trust: untrusted (public web, unknown email), semi-trusted (issue titles, package READMEs, third-party API responses), trusted (developer's own repositories and mail, where an attacker may plant content through a low-privilege channel).
- Common examples: direct override; retrieved content; trusted-surface injection that makes the user's agent exfiltrate repositories or modify IDE config; multimodal; invisible-character exfiltration (Aug 2024 M365 Copilot ASCII-smuggling proof of concept leaked a Slack MFA code); memory and RAG poisoning; the fine-tuning interface as a gradient oracle (65 to 82 percent attack success on Gemini); encoded or low-resource-language payloads.
- Statement: no reliable prevention exists today; defense is architectural, not interceptive. Cites NIST (2025), NCSC (2025), Debenedetti et al. (2025).
- Simon Willison's "lethal trifecta" (private data, untrusted content, external communication): removing any one leg removes the conditions for high-impact exploitation.
- Mitigations (11): (1) declarative allow and deny statements in the system prompt, a partial control only; (2) strict output schema validated in code, not by a second LLM call; (3) filter at every modality boundary; (4) hold credentials and state-change capability in application code and route privileged calls through a deterministic policy engine; (5) strip tag-block U+E0000-E007F, variation-selector U+FE00-FE0F, and zero-width U+200B, U+200C, U+200D, U+2060 characters at ingest and render; (6) a separate provenance-labeled channel for external content, which helps only against non-adaptive attacks; (7) human confirmation for privileged or irreversible actions, showing the exact rendered action; (8) Rule of Two as a floor (Meta AI, 2025): any agent with all of [A] untrusted input, [B] sensitive data, [C] state change or external communication needs per-action human approval; [A,B] or [A,C] needs an explicit residual-risk assessment; (9) treat agent memory writes as privileged and log, classify, and approve them; (10) pin, sign, and verify every MCP server and tool package, and audit tool descriptions; (11) test against adaptive attackers who know the defense. Nasr et al. (2025): static attack success near zero, adaptive success above 90 percent for most of 12 defenses.
- Attack scenarios include a RAG poisoning case: as few as five poisoned documents reached about 90 percent attack success against a knowledge base of millions of texts (W. Zou et al., 2025).

## LLM02:2026 Sensitive Information Disclosure (page 18+)

- Disclosure surfaces go beyond the final answer: tool-call arguments, reasoning traces, retrieved chunks, multimodal output, logs, telemetry, embeddings, and observable inference properties (timing, token length, log-probabilities, cache behavior). Each is an output under the same classification and redaction rules.
- Four lifecycle phases are covered (only the opening was read).

## LLM03:2026 Excessive Agency (pages 23-26)

- Definition: damaging actions in response to unexpected, ambiguous, or manipulated model output, whatever the cause (hallucination, direct or indirect injection, a compromised tool or peer agent).
- Root causes: excessive functionality, excessive permissions, excessive autonomy. In agentic systems it shows up as ASI02 Tool Misuse, ASI03 Identity and Privilege Abuse, and ASI08 Cascading Failures.
- Examples: a read tool that also modifies and deletes; a dropped trial tool still available; a tool meant for one shell command that runs any; a database tool with UPDATE, INSERT, and DELETE when SELECT is enough; a generic high-privilege identity for per-user work; deletion without confirmation.
- Mitigations: minimize tools; minimize tool functionality; avoid open-ended tools (shell, URL fetch) and use strict input schemas; minimize tool permissions; run tools in the user's context (for example OAuth with minimum scope) and preserve the original user's scope across chained agent calls; require user approval for high-impact actions; complete mediation (authorization in logic, with a policy decision point before the downstream system); a graduated enforcement policy (audit, then enforce).

## LLM04:2026 Supply Chain (pages 27-32)

- Scope: integrity of training data, models, adapters (LoRA and other PEFT), conversion pipelines, deployment platforms. Agentic supply chain (MCP servers, tool registries) is ASI04. MITRE ATLAS technique AML.T0010 AI Supply Chain Compromise.
- Example: coding assistants hallucinate package names at scale (Spracklen et al., 2025); attackers register them ("slopsquatting").
- Mitigations: vet suppliers; apply OWASP A06:2021 patching and scanning, and check that AI-suggested dependencies exist and are the intended package; red-team third-party models; keep a signed SBOM extended with AIBOMs (OWASP CycloneDX ML-BOM, OWASP AIBOM project); use model signing (OpenSSF Model Signing, Sigstore) and note that signing proves origin and integrity, not safety; pair with SLSA-style release gates.

## LLM05 to LLM09 (opening paragraphs only)

- LLM05 Data and Model Poisoning: manipulation of data or model artifacts anywhere data is ingested, transformed, retrieved, or reused (pre-training, fine-tuning, embeddings, RAG, distribution).
- LLM06 Unbounded Consumption: uncontrolled inference enabling denial of service, cost exhaustion ("cost asymmetry"), or model cloning.
- LLM07 Misinformation: incorrect or unsupported output that is trusted and acted on; in agent systems it becomes wrong state or evidence.
- LLM08 Hidden Context Exposure: extraction or inference of hidden system prompts, tool schemas, policy text, and other non-user-facing context, security-relevant when it exposes secrets, trust boundaries, or logic.
- LLM09 Vector and Embedding Weaknesses: risks wherever similarity search sits between a data source and the prompt (RAG, agent memory, semantic caches).

## LLM10:2026 Improper Output Handling (pages 55-57)

- Definition: insufficient validation, sanitization, and handling of model output before it reaches downstream components. Can lead to XSS, CSRF, SSRF, privilege escalation, or remote code execution.
- Added conditions: terminals, logs, and IDE panes that render ANSI escape sequences; client renderers that auto-fetch Markdown images, link previews, or iframes (exfiltration through the image URL).
- Examples: output passed to `exec` or `eval`; unparameterized LLM-written SQL; unsanitized file paths; ANSI or OSC 52 clipboard hijacking.
- Mitigations: treat the model as an untrusted user; follow OWASP ASVS validation and output encoding; context-aware encoding; parameterized queries; strict Content Security Policy; logging; strip control characters (ANSI, BEL, OSC, backspace, carriage return); disable auto-rendering of Markdown images and link previews by default, or restrict to an origin allowlist or a server-side fetcher that strips data-bearing query parameters.

## Appendix A (page 58 onward, table of contents only)

- Coverage matrix and mappings to: OWASP Agentic Top 10 (ASI, announced 2025-12-09), OWASP GenAI Data Security (DSGAI) v1.0 (2026-03-17), MITRE ATLAS content v2026.06, MITRE ATT&CK v19.1, CWE 4.20, NIST AI 600-1 v1.0, NIST AI RMF v1.0, CSA AICM v1.1 (2026-06-22), OWASP AIVSS v0.8.
