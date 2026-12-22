---
title: Why cyber defenders need to be ready for frontier AI
type: source
created: 2026-12-16
updated: 2026-12-16
author: Paul J (NCSC) and Alan Steer (AI Security Institute)
date: 2026-03-30
source_url: https://www.ncsc.gov.uk/blogs/why-cyber-defenders-need-to-be-ready-for-frontier-ai
source_path: raw/ncsc-why-cyber-defenders-need-be-ready-frontier.md
source_id: S255
publisher: UK National Cyber Security Centre
evidence: standard
edition: NCSC blog, 2026-03-30 (models released before March 2026)
models: ["Claude Opus 4.6"]
as_of: 2026-12-16
tags: [ncsc, frontier-ai, defender-advantage, aisi, cyber-capability]
---

# Why cyber defenders need to be ready for frontier AI

> The UK NCSC and AI Security Institute summarize how fast frontier models improve at cyber attacks, and tell defenders to use the same tools and keep the security basics.

## Summary

Two UK government authors say that frontier AI already helps with single steps of cyber operations. They tell defenders to assume some attackers have capable AI tools. They report AI Security Institute (AISI) tests of 7 models released before March 2026 on two simulated attack scenarios, run without human help.

On a 32-step enterprise network attack that takes a human expert about 14 hours, the best model (Claude Opus 4.6) averaged 15.6 steps with extended processing time. A full attempt costs about 65 GBP. No public model finished the scenario by March 2026. The industrial control system scenario went much worse for the models.

The post names three areas where AI may change defense: reducing the attack surface, detection and investigation, and automated response. It ends with a list of baseline controls that matter more as AI speeds up attacks.

## Key points

- Best model on the enterprise scenario: 15.6 steps (extended processing time), 9.8 steps (standard), best single run 22 of 32. Eighteen months earlier the best score was under 2 steps.
- Two drivers: a rising capability ceiling, and falling cost because extra processing time improves results with no extra attacker skill.
- Limits: models run out of processing time while still progressing, lack skill in reverse engineering, cryptography, and malware development, lose context over long runs, and give inconsistent results.
- Models released before March 2026 trigger noticeable alerts. Monitoring and response must exist to use that.
- NCSC warns that automated response can cause outages or data loss worse than the attack.
- Treat AI security tools as part of the attack surface, under the UK Code of Practice for the security of AI.

## Practical takeaways

- Keep the basics: an accurate asset inventory, strong access control, secure configuration, and full logging. NCSC says AI amplifies both strengths and weaknesses.
- Check that monitoring can see and stop automated, fast, noisy attacks.
- Add human approval gates before any automated containment step (blocking traffic, quarantining a process, revoking access).
- Apply your own security review to any AI security tool you adopt.
- Use AI-enabled scanning and triage tools for hardening, and keep a person in the loop for patches.

## Entities

[[ncsc-uk]], [[anthropic]], [[openai]], [[google]], [[darpa]], [[codemender]], [[codex-security]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[ai-patching]], [[agent-monitoring-and-audit-logging]], [[incident-response]], [[ai-security-benchmarks]], [[llm-application-security]]

## Notable claims & data

- Enterprise scenario: 32 steps, about 14 human-expert hours, about 65 GBP per model attempt. These numbers come from the AISI study the post cites (arXiv 2603.11214), not from this page's own test.
- The post says AISI results likely understate model skill, because the setup used no specialist tools.

## Connections

- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: the Mythos post reports a larger jump in a model that was not public. It also tells defenders to use current models.
- [[openai-scaling-trusted-access-cyber-gpt-5-5]]: a vendor view of the same trend.
- [[anthropic-llm-discovered-0-days]]: the zero-day work the NCSC cites.
