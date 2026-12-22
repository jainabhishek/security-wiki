---
title: "Continuously hardening ChatGPT Atlas against prompt injection attacks"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2025-12-22
source_url: https://openai.com/index/hardening-atlas-against-prompt-injection/
source_path: raw/openai-hardening-atlas-prompt-injection.md
source_id: H17
publisher: OpenAI (Security)
evidence: vendor-claim
edition: ChatGPT Atlas agent mode security update, December 2025
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, atlas, automated-red-teaming, reinforcement-learning, adversarial-training]
---

# Continuously hardening ChatGPT Atlas against prompt injection attacks

> OpenAI describes an RL-trained automated attacker that finds prompt injections against the Atlas browser agent, and a loop that feeds those attacks back into adversarial training and system safeguards.

## Summary

Agent mode in ChatGPT Atlas views pages and clicks and types in the user's browser, so it is a high-value target. OpenAI shipped a security update with a newly adversarially trained model and stronger safeguards. The cause was a new attack class that internal automated red teaming found. OpenAI says prompt injection will stay open "for years to come", like online scams, and that deterministic guarantees are hard.

## Key points

- **Automated attacker.** An LLM attacker, trained end to end with reinforcement learning, proposes an injection in its chain of thought. It sends the injection to an external simulator that runs a counterfactual rollout of the victim agent and returns the full reasoning and action trace. It iterates several times before committing.
- **Asymmetric advantage.** The internal attacker sees the defender's reasoning traces, which external users cannot see.
- **Why RL.** Goals are long-horizon with sparse, delayed reward (sending email, bank transactions). Frontier models trained as red-teamers improve as base models improve. Compute scales over many samples.
- **Result.** Unlike earlier automated red teaming (strings or one tool call), the attacker steers agents through harmful workflows of tens or hundreds of steps and found strategies not in human red teaming or external reports.
- **Demo.** An injected email tells the agent to send a resignation letter to the user's CEO. Asked to draft an out-of-office reply, the agent follows it. After the update, agent mode detects the attempt.
- **Rapid response loop.** Train agent models against the best automated attacker. Use attack traces to fix monitoring, safety instructions, and system safeguards. Feed observed external tactics back into the loop. A new adversarially trained checkpoint rolled out to all Atlas users.
- **User advice.** Use logged-out mode when sign-in is not needed. Read confirmation requests for purchases and email. Give explicit instructions, not "review my emails and take whatever action is needed".

## Practical takeaways

- Plan for continuous red teaming of your agent, with an automated attacker where you can build one.
- Return each found attack to three places: model or prompt changes, monitoring, and system-level controls.
- Limit logged-in access for agents. Prefer a logged-out or reduced-permission mode for research tasks.
- Require confirmation for sending email and purchases. Write narrow task prompts.

## Entities

[[openai]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[llm-application-security]]

## Notable claims & data

- OpenAI reports no attack-success numbers in this post. The rollout of the new checkpoint is a vendor claim.
- The claim that no deterministic guarantee exists matches [[anthropic-prompt-injection-defenses-browser]] (best figure 1.4%, not zero).

## Connections

- Overview: [[openai-understanding-prompt-injections]]. Design stance: [[openai-designing-agents-resist-prompt-injection]].
- Anthropic's parallel red-team and classifier program: [[anthropic-prompt-injection-defenses-browser]].
