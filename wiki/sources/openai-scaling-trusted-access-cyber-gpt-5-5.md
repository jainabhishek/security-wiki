---
title: Scaling Trusted Access for Cyber with GPT-5.5 and GPT-5.5-Cyber
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-05-07
source_url: https://openai.com/index/gpt-5-5-with-trusted-access-for-cyber/
source_path: raw/openai-scaling-trusted-access-cyber-gpt-5-5.md
source_id: S253
publisher: OpenAI
evidence: vendor-claim
edition: Trusted Access for Cyber (TAC), GPT-5.5 launch period
models: ["GPT-5.5", "GPT-5.5-Cyber"]
as_of: 2026-12-16
tags: [openai, trusted-access, cyber-models, access-control, ai-cyber-capability]
---

# Scaling Trusted Access for Cyber with GPT-5.5 and GPT-5.5-Cyber

> OpenAI explains how identity-based access levels change what its models do on security tasks, and how it plans to help defenders across the security supply chain.

## Summary

OpenAI describes Trusted Access for Cyber (TAC). TAC is an identity and trust framework. Vetted defenders get fewer classifier-based refusals on work such as vulnerability triage, malware analysis, binary reverse engineering, detection engineering, and patch validation. Safeguards still block credential theft, stealth, persistence, malware deployment, and attacks on third-party systems.

The post sets out three access levels: GPT-5.5 default, GPT-5.5 with TAC, and GPT-5.5-Cyber (limited preview). Two worked prompts show the difference. For a published React Server Components CVE, default GPT-5.5 refuses to write an exploit. GPT-5.5 with TAC writes a local proof of concept. Against a live target, GPT-5.5 with TAC declines, and GPT-5.5-Cyber builds a live-target workflow.

OpenAI claims GPT-5.5-Cyber is mostly more permissive and not more capable. It gives no benchmark scores. It also describes a "security flywheel" of research, patching, detection, and supply-chain controls, and it presents Codex Security for open-source maintainers.

## Key points

- Access levels: GPT-5.5 default (general work), GPT-5.5 with TAC (most defensive workflows), GPT-5.5-Cyber (authorized red teaming, penetration testing, controlled validation).
- From 2026-06-01, individual TAC members who use the most permissive models must enable Advanced Account Security. An organization can instead attest to phishing-resistant authentication in its single sign-on.
- OpenAI says GPT-5.5-Cyber will not beat GPT-5.5 on every cyber evaluation. No numbers are published.
- Individuals verify at chatgpt.com/cyber. Enterprises ask their OpenAI representative.
- Codex for Open Source gives selected maintainers of critical projects conditional access to Codex Security. A Codex Security plugin works in the Codex app and CLI.
- Named supply-chain partners: Snyk, Gen Digital, Semgrep, Socket.

## Practical takeaways

- If your security team hits refusals on legitimate work, apply for TAC through your OpenAI representative. Plan for phishing-resistant sign-in (passkeys or hardware keys) first, because OpenAI requires it for the most permissive models.
- Keep exploit-writing and live-target testing in a separate, authorized test environment. OpenAI shows GPT-5.5-Cyber works against live targets once a user has access.
- Treat the access tier as a control to record: log which staff hold elevated cyber access and for what scope.
- Treat the capability claims as vendor claims. Test any model on your own code before you rely on it.

## Entities

[[openai]], [[codex-security]], [[codex]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[agent-identity-and-credentials]], [[software-supply-chain-security]], [[vulnerability-management]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- OpenAI claims GPT-5.5 with TAC handles "the vast majority" of legitimate defensive workflows. Nobody outside OpenAI can check this yet.
- GPT-5.5-Cyber alpha testing "scaled automated red teaming" and validated high-severity bugs, according to OpenAI. A technical deep-dive is promised.
- The live-target demo ran only against a local vulnerable proof of concept, per OpenAI.

## Connections

- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: Anthropic limits Mythos Preview to a partner group (Project Glasswing). OpenAI uses identity-tiered access. Both gate their strongest cyber models.
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]: the NCSC advice to use frontier AI for defense matches this access model.
