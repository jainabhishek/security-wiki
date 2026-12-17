# AI RMF: Generative AI Profile (NIST AI 600-1) — NIST (raw capture)

> Source: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence (landing page) and https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (full PDF)
> Publisher: NIST (Trustworthy and Responsible AI) · Date: 2024-07-26
> Captured: 2026-12-16 via `tools/fetch_text.py` on the landing page and the PDF (condensed paraphrase).
> Pages read: Sections 1 and 2 (pp. 1-12) in full, including the 12 risk descriptions; Section 3 action tables for GOVERN 1.1-1.2, MEASURE 2.7 (security and resilience), and MANAGE 3.1 (third-party resources). The rest of the Section 3 tables and the appendices were skimmed. The PDF has about 60 pages.

Authors: Chloe Autio, Reva Schwartz, Jesse Dunietz, Shomik Jain, Martin Stanley, Elham Tabassi, Patrick Hall, Kamie Roberts. The landing page shows "Updated April 8, 2026".

## 1. Introduction

- A cross-sectoral profile of the AI Risk Management Framework (AI RMF 1.0, January 2023) for generative AI (GAI). It follows Executive Order 14110 (Safe, Secure, and Trustworthy AI).
- Use is voluntary. A profile applies the RMF functions (Govern, Map, Measure, Manage) to one technology.
- It defines risks that are new or made worse by GAI, then suggests actions for each.
- Focus areas from the Generative AI Public Working Group: governance, content provenance, pre-deployment testing, incident disclosure.

## 2. The 12 risks

CBRN information or capabilities; confabulation; dangerous, violent, or hateful content; data privacy; environmental impacts; harmful bias or homogenization; human-AI configuration; information integrity; information security; intellectual property; obscene, degrading, or abusive content; value chain and component integration.

Risks are grouped as: design, development, or deployment errors; misuse by humans; ecosystem and societal risks. They vary by life cycle stage, scope, source, and time scale.

### 2.9 Information security

- Two risks: GAI can lower the barrier for offensive cyber work (automated discovery and exploitation of vulnerabilities, malware, phishing). GAI also adds attack surface.
- NIST says reports show LLMs can already find some vulnerabilities and write exploit code.
- Security of GAI systems includes availability, and integrity and confidentiality of code, training data, and model weights. Conventional practices may need to adapt.
- Prompt injection: direct (attacker writes the prompt) and indirect (attacker injects prompts into data likely to be retrieved). Researchers have shown theft of proprietary data and remote code execution.
- Data poisoning: tampering with training data to change outputs.

### 2.12 Value chain and component integration

- GAI value chains use third-party datasets, pre-trained models, and software libraries. These may be badly vetted, which reduces transparency and accountability.
- The risk is higher for GAI because training data is too large to vet, few foundation models get heavily reused, and GAI is built into many products. Faults are hard to attribute to one source.

## 3. Suggested actions (selected; ID format GV/MP/MS/MG-x.y-nnn)

- GV-1.2-002: set policies to evaluate risk-relevant capabilities and robustness of safety measures before deployment and on an ongoing basis, through internal and external evaluations.
- MS-2.7-001: assess likelihood and magnitude of backdoors, compromised dependencies, data breaches, man-in-the-middle, reverse engineering, autonomous agents, and model theft.
- MS-2.7-004: set metrics for security measures (for example unauthorized access attempts).
- MS-2.7-006: measure how often security recommendations from incidents get implemented, and how fast the system adapts.
- MS-2.7-007: do AI red-teaming for abuse that helps attacks on other systems (malicious code generation, phishing content), GAI attacks (prompt injection), and ML attacks (adversarial examples, data poisoning, membership inference, model extraction, sponge examples).
- MS-2.7-008: verify that fine-tuning does not weaken safety and security controls.
- MS-2.7-009: regularly check that security measures still work.
- MG-3.1-001: apply risk tolerance to third-party datasets, models, and fine-tuned models, and reassess risk after fine-tuning.
- MG-3.1-002: test value chain risks (data poisoning, malware, other software and hardware vulnerabilities).
- MG-3.1-003: reassess model risks after fine-tuning or adding RAG, and for third-party models used in new ways.
- MG-3.1-005: review transparency artifacts such as system cards and model cards of third-party models.
- GV-6.1-007: keep an inventory of third-party entities with access to organizational content (action text read in part).
