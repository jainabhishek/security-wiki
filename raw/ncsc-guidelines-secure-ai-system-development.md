# Guidelines for secure AI system development — UK NCSC (raw capture)

> Source: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development
> Publisher: UK National Cyber Security Centre (developed with CISA and 21 agencies per the manifest) · Date: 2023-11-27 (published and reviewed; Version 1.0)
> Pages read: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development ; .../introduction ; .../guidelines/secure-design ; .../guidelines/secure-development ; .../guidelines/secure-deployment ; .../guidelines/secure-operation-maintenance (6 of the 9 pages in the collection; not read: "about this document", the guidelines index, "further reading").
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Scope

- Guidelines for providers of any system that uses AI (machine learning), built from scratch or on tools and services from others. Aim: systems that work as intended, are available, and do not reveal sensitive data to unauthorized parties. Four areas follow the AI system life cycle: secure design, secure development, secure deployment, secure operation and maintenance.
- They follow a "secure by default" approach and align with NCSC secure development guidance, NIST SSDF, and CISA's "secure by design" principles: take ownership of customers' security outcomes; radical transparency and accountability; make secure by design a top business priority through leadership and structure.
- "AI" here means machine learning only (not rule-based systems).
- Adversarial machine learning (AML) attacks ML components, hardware, software, workflows, and supply chains. Effects: change model performance, allow unauthorized actions, extract model information. Named methods: prompt injection (LLMs) and data poisoning.
- Responsibility: providers of AI components should take responsibility for security outcomes of users down the supply chain. Use the most secure option as default. Where a risk cannot be mitigated, inform users of the risk and advise how to use the component securely. Treat AI cyber risk as critical where compromise could cause serious physical or reputational harm, major loss of operations, leakage of sensitive data, or legal effects.

## 1. Secure design

- Raise staff awareness of threats and risks: leaders and developers know AI-specific threats and failure modes; add AI risks to standard InfoSec training and secure coding training.
- Model the threats: assess impact on the system, users, organizations, and society if an AI component is compromised or misbehaves. Document decisions. Sensitivity of data affects the target's value. Pointers: OWASP threat modeling; MITRE ATLAS adversarial ML 101.
- Design for security as well as function and performance:
  - Supply chain: pick train-new, use-existing (with or without fine-tuning), or external API on purpose. Do due diligence on an external model provider's security. For external libraries, check that they do not load untrusted models and run arbitrary code. Scan and sandbox third-party models and serialized weights, as untrusted third-party code that could enable remote code execution. Control what data goes to an outside API (for example, user confirmation before sending sensitive data). Check and sanitize inputs, including user feedback and continuous-learning data.
  - Fit AI development into existing secure development practice, with languages and practices that remove known vulnerability classes.
  - If AI components trigger actions (editing files, sending output to external systems), restrict the possible actions, with external AI and non-AI fail-safes where needed.
  - Usable outputs without revealing needless detail to attackers; guardrails on outputs; API controls; secure defaults; least privilege; explain riskier capabilities and require opt-in; state prohibited uses.
- Model choice trade-offs: architecture and parameter count, fit and ability to fine-tune, ability to align and explain outputs (simpler, more transparent models can be better), training data traits (size, integrity, quality, sensitivity, age, relevance, diversity), value of hardening (adversarial training, regularization, privacy techniques), and provenance of the model, data, and tools. Reassess as research advances.

## 2. Secure development

- Secure your supply chain: assess and monitor AI supply chains over the life cycle and hold suppliers to the same standards as other software. Get models, data, libraries, middleware, frameworks, and APIs from verified sources. Be ready to fail over to alternatives for mission-critical systems. Use NCSC supply chain guidance and SLSA to track attestations.
- Identify, track, and protect assets: models, data (including user feedback), prompts, software, documentation, logs, and assessments (including known unsafe capabilities). Treat logs as sensitive data. Know where assets live, track, authenticate, and version them, and restore to a known good state after compromise. Control what data AI systems can access and the sensitivity of AI-generated content.
- Document data, models, and prompts: record creation, operation, and life cycle, including sources of training and fine-tuning data, scope and limits, guardrails, cryptographic hashes or signatures, retention, review frequency, failure modes. Useful structures: model cards, data cards, SBOMs.
- Manage technical debt: track it from the start. It is likely high in AI because of fast cycles and weak interface standards. Plan for decommissioning.

## 3. Secure deployment

- Secure infrastructure: access controls on APIs, models, data, and training and processing pipelines, in research and in production. Segregate environments that hold sensitive code or data.
- Protect the model continuously: attackers can rebuild a model's function or training data through weights or queries, and can tamper with models, data, or prompts. Apply standard security practice and controls on the query interface that detect and stop attempts to access, change, or exfiltrate confidential information. Compute and share cryptographic hashes or signatures of model files and datasets (including checkpoints) as soon as training ends. Manage keys well. Privacy-enhancing technologies (differential privacy, homomorphic encryption) may fit sensitive uses.
- Incident management: plan for AI incidents, store critical resources in offline backups, train responders, and give customers good audit logs at no extra charge.
- Release responsibly: security evaluation such as benchmarking and red teaming before release. State known limitations and failure modes.
- Make it easy for users to do the right thing: assess each new setting against its benefit and its risk. Prefer the most secure setting as the only option. Where a choice is needed, the default is secure against common threats. State which security duties belong to users. Be transparent about data use (for example, retraining or staff review).

## 4. Secure operation and maintenance

- Monitor behavior: measure outputs and performance so you see sudden and gradual changes that affect security, and can tell intrusions from natural drift.
- Monitor inputs: log inference requests and prompts, within privacy law, for audit, investigation, and remediation. Detect out-of-distribution and adversarial inputs, including ones aimed at data preparation steps.
- Secure by design updates: automated updates by default, secure and modular. Treat major changes to data, models, or prompts like new versions. Give users preview access and versioned APIs.
- Collect and share lessons: join information-sharing communities, keep feedback channels open (internal and external), give consent to security researchers to research and report, publish bulletins with complete CVE-style detail, and fix quickly.
