---
title: Introducing Trusted Access for Cyber
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-02-05
source_url: https://openai.com/index/trusted-access-for-cyber/
source_path: raw/openai-introducing-trusted-access-cyber.md
source_id: S276
publisher: OpenAI
evidence: vendor-claim
models: ["GPT-5.3-Codex"]
as_of: 2026-02-05
tags: [trusted-access, cyber-safeguards, identity-verification, openai]
---

# Introducing Trusted Access for Cyber

> OpenAI announces an identity-based pilot that gives verified defenders more cyber capability, backed by $10 million in API credits.

## Summary

OpenAI says GPT-5.3-Codex is its most cyber-capable model to date. It pairs refusal training and classifier monitoring for everyone with a pilot called Trusted Access for Cyber. Verified individuals (chatgpt.com/cyber) and enterprises (through an OpenAI representative) get fewer blocks on defensive work. An invite-only program offers more permissive models. OpenAI also commits $10 million in API credits through its Cybersecurity Grant Program. Claims about model capability are OpenAI's own and unchecked here, so the label is `vendor-claim`. The model claim holds for the model named in the frontmatter as of 2026-02-05.

## Key points

- Problem: defensive and offensive cyber requests look alike ("find vulnerabilities in my code").
- Layers: refusal training, classifier-based monitors, then identity verification for high-risk work.
- Targeted prohibited behavior: data exfiltration, malware creation or deployment, destructive or unauthorized testing.
- Users with trusted access still follow the Usage Policies.
- OpenAI says the mitigations may block some legitimate security work while it calibrates.

## Practical takeaways

- If your security team hits AI refusals on legitimate work, apply for the vendor's verified-defender program (OpenAI: chatgpt.com/cyber; enterprises: ask your account representative). Do not try to bypass the refusals.
- Record who in your company holds trusted access, and keep the use inside your usage policy.
- Open-source maintainers can apply for the grant credits.

## Entities

[[openai]], [[codex]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[coordinated-vulnerability-disclosure]], [[agent-identity-and-credentials]]

## Notable claims & data

- $10 million in API credits (`vendor-claim`).

## Connections

Counterpart to Anthropic's Cyber Verification Program, described in [[anthropic-measuring-llms-ability-develop-exploits]] and [[anthropic-claude-haiku-5-5-system-card]]. Context on defender access: [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]].
