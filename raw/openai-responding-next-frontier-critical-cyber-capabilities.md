# Responding to the next frontier of critical cyber capabilities — OpenAI (raw capture)

> Source: https://openai.com/index/responding-next-frontier-critical-cyber-capabilities/
> Publisher: OpenAI · Date: 2026-08-07
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

## What OpenAI says

- Internal evaluations of Astra, an upcoming model, over a few days showed significant advances in agentic coding and cybersecurity. With expert assessments, OpenAI concluded "last night" that it cannot rule out critical cyber capabilities under its Preparedness Framework. It shares this to be transparent.
- Earlier models, including GPT-5.6-Sol, were assessed at High, not Critical, for frontier cyber capability.
- Preparedness Framework (first published December 2023) defines the Critical cybersecurity threshold: a model can find and build functional zero-day exploits of all severity levels in many hardened real-world critical systems without human intervention, or can plan and carry out novel end-to-end attack strategies against hardened targets from only a high-level goal.
- Preliminary evaluations show strong enough performance that OpenAI cannot rule out Critical. Astra is upcoming and was not involved in exploiting Hugging Face.

## Steps OpenAI takes

- Scaled up robustness testing of safeguards and security controls for deployment.
- Stricter security controls for higher-capability models and related work: isolated test environments, restricted network and tool access, stronger model weight protections and encryption, more monitoring and detection, sandboxed execution.
- Paused internal Astra activities that do not yet meet these controls.
- Universal monitoring for risky actions and misalignment in all agentic uses of Astra, including training and evaluation. Monitors read the model's chain of thought and trigger a security response that reviews and interrupts high-risk activity.
- Will work with government agencies and select AI safety organizations to test the model.
- Will give third-party testers recommended security controls for higher-risk evaluations.
- Precedent: in June 2025, as models approached the High biology threshold, OpenAI outlined similar steps.
- Stated position: advanced cyber-capable models should help defenders find and fix vulnerabilities before attackers do. OpenAI will work with governments, safety institutes, and civil society on responsible, broad deployment.
