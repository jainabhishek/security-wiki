---
title: "Responding to the next frontier of critical cyber capabilities"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-08-07
source_url: https://openai.com/index/responding-next-frontier-critical-cyber-capabilities/
source_path: raw/openai-responding-next-frontier-critical-cyber-capabilities.md
source_id: S245
publisher: OpenAI
evidence: vendor-claim
models: ["Astra", "GPT-5.6-Sol"]
as_of: 2026-12-16
tags: [preparedness-framework, critical-cyber-capability, safeguards, openai, frontier-models]
---

# Responding to the next frontier of critical cyber capabilities

> OpenAI says it cannot rule out Critical cyber capability for its upcoming model Astra, and lists the internal controls it adds.

## Summary

On 2026-08-07 OpenAI reported that internal evaluations of Astra showed large gains in agentic coding and cybersecurity. With expert assessments, they led OpenAI to conclude that it cannot rule out Critical cyber capability under its Preparedness Framework. The framework defines Critical as finding and building zero-day exploits of all severity levels in many hardened critical systems with no human help, or planning novel end-to-end attacks from a high-level goal. OpenAI responded with tighter security controls, a pause on internal work that does not meet them, and monitoring of chain of thought in all agentic use.

## Key points

- Earlier models, including GPT-5.6-Sol, were rated High and not Critical.
- Astra is an upcoming model. OpenAI says it was not involved in exploiting Hugging Face.
- Controls: isolated test environments, restricted network and tool access, stronger model-weight protection and encryption, more monitoring, and sandboxed execution.
- OpenAI paused internal Astra activity that did not meet the stricter controls.
- Monitors read chain of thought in all agentic Astra use, including training and evaluation, and can interrupt high-risk activity.
- OpenAI will have government agencies and select safety groups test the model, and will give third-party testers recommended security controls.
- The Preparedness Framework dates from December 2023.

## Practical takeaways

- None as a direct step for a 20-to-200-person company. The post describes a model developer's internal controls.
- Use the post as a signal for planning. Frontier vendors now say that models may find and exploit zero-days with little human help. See [[openai-expanding-daybreak-as-cyber-defense-window-narrows]] for the defender-side controls.
- If you run third-party model evaluations or red-team agents, copy the controls that fit your size: an isolated environment, limited network and tool access, and monitoring of agent actions.

## Entities

[[openai]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[agent-sandboxing]], [[ai-red-teaming]], [[ai-vulnerability-discovery]]

## Notable claims & data

- OpenAI says it "cannot rule out" Critical. This is a precaution statement, not a finding that Astra is Critical. The GPT-6 Cyber system card, published 2026-11-05, later rates GPT-6 Cyber Critical, with the same ratings as GPT-6 Astra.
- No benchmark numbers appear in the post. The claim rests on OpenAI's internal evaluations and expert assessments, which readers cannot check.
- The post says "Astra" without a version. The later cards name "GPT-6 Astra". This page does not assume they are the same model; check before you equate them.

## Connections

- Followed by [[openai-expanding-daybreak-as-cyber-defense-window-narrows]] (three days later; GPT-5.6-Cyber rated High).
- Resolved by [[openai-gpt-6-cyber-system-card]], which rates GPT-6 Cyber Critical, and by [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]].
- Compare Anthropic's view of rising cyber capability in [[anthropic-introducing-anthropic-cyber-mission]].
