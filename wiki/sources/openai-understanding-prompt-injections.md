---
title: "Understanding prompt injections: a frontier security challenge"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI (no individual author shown)
date: 2025-11-07
source_url: https://openai.com/index/prompt-injections/
source_path: raw/openai-understanding-prompt-injections.md
source_id: H21
publisher: OpenAI (Security)
evidence: vendor-claim
edition: ChatGPT, Atlas, Codex protections as described on 2025-11-07
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, instruction-hierarchy, atlas, red-teaming, user-controls]
---

# Understanding prompt injections: a frontier security challenge

> OpenAI's overview of prompt injection: what it is, the layers it uses (training, monitoring, sandboxing, user controls, red teaming, bug bounty), and advice for users.

## Summary

OpenAI defines prompt injection as a social-engineering attack specific to conversational AI. A third party, neither user nor AI, puts malicious instructions into content the AI reads. It is like phishing for humans. Risk grows with access to sensitive data, more initiative, and longer tasks. Examples: a hidden instruction in a listing review that makes the AI recommend the wrong listing, and an attacker email that makes an email agent find bank statements and share them.

## Key points

- **Safety training.** Instruction Hierarchy research aims for models that tell trusted from untrusted instructions. New training teaches the model to ignore or flag injection patterns. Automated red teaming generates new attacks.
- **Monitoring.** Several automated AI monitors identify and block injection attacks. They can be updated faster than training and can catch adversarial research on OpenAI's platform before deployment.
- **Security protections.** Users approve certain links before a visit. Sandboxing in Canvas and Codex prevents harmful changes from injection.
- **User controls.** Atlas logged-out mode. ChatGPT agent pauses for confirmation before sensitive steps such as a purchase. Watch Mode on sensitive sites alerts the user and requires the tab to be active.
- **Red teaming and bug bounty.** Internal and external teams, thousands of hours. Rewards for realistic attack paths that lead to unintended user-data exposure.
- **Organization controls.** Workspace admins control which features users can enable.
- **User advice.** Give the agent only the data it needs. Review confirmation requests. Use explicit instructions, not broad ones. Specific tasks make attacks harder, not impossible.
- OpenAI says it has not yet seen significant attacker adoption but expects heavy investment. It announces a coming report on detecting whether the AI's internet traffic would send conversation information.

## Practical takeaways

- Run agent code in a sandbox so an injection cannot change the host.
- Require confirmation for purchases, sending email, and similar steps.
- Give agents narrow tasks and only the credentials the task needs.
- Add monitors that you can update quickly, alongside model training.
- Run a bug bounty or disclosure channel that rewards realistic attack paths.

## Entities

[[openai]], [[codex]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[agent-sandboxing]], [[llm-application-security]]

## Notable claims & data

- OpenAI reports no measured attack rates in this post.
- The statement that no significant attacker adoption has been seen is a vendor claim from November 2025. Later posts give more specific examples: see [[openai-designing-agents-resist-prompt-injection]].

## Connections

- The announced traffic report is probably [[openai-agent-link-safety]] (inference from the raw capture).
- Follow-ups: [[openai-hardening-atlas-prompt-injection]], [[openai-designing-agents-resist-prompt-injection]].
- Anthropic's equivalent overview: [[anthropic-prompt-injection-defenses-browser]].
