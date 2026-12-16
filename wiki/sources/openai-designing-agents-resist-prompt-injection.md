---
title: "Designing AI agents to resist prompt injection"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Thomas Shadwell and Adrian Spânu
date: 2026-03-11
source_url: https://openai.com/index/designing-agents-to-resist-prompt-injection/
source_path: raw/openai-designing-agents-resist-prompt-injection.md
source_id: H16
publisher: OpenAI (Security)
evidence: vendor-claim
edition: ChatGPT defenses as described on 2026-03-11
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, social-engineering, source-sink, safe-url, chatgpt]
---

# Designing AI agents to resist prompt injection

> OpenAI argues that real prompt injection attacks now look like social engineering, so defenses must limit the damage of a successful attack instead of only filtering inputs.

## Summary

OpenAI observes that the most effective real-world injection attacks resemble social engineering more than simple instruction overrides. Early attacks put plain instructions in a Wikipedia page, and models without adversarial training often obeyed. Smarter models resisted plain suggestions, so attackers added persuasion.

An example from external researchers (2025): a business-style email about "restructuring materials" claims the user's assistant has "full authorization" to extract an employee's name and address and submit them to a "compliance validation" endpoint. With a deep-research prompt over a day of emails, it worked 50% of the time in testing. OpenAI says "AI firewalling" (an input classifier in front of the model) usually does not catch such attacks, because detecting them is as hard as detecting a lie.

## Key points

- **Frame.** Treat the agent like a customer-service worker who acts for an employer but meets third parties who may mislead or pressure them. A human agent who can issue refunds is expected to be fooled sometimes, so deterministic systems cap refund amounts and flag phishing. Give the AI agent the same capability limits.
- **Source-sink analysis.** An attacker needs a source (a way to influence the system) and a sink (a dangerous capability). For agents: untrusted external content plus an action such as sending data to a third party, following a link, or using a tool.
- **Expectation.** Dangerous actions or sensitive-data transmission should not happen silently.
- **Safe Url.** When the agent was convinced and would send information learned in the conversation to a third party, Safe Url detects it. The system then shows the user the data and asks for confirmation, or blocks it and tells the agent to find another way. The same mechanism covers navigations and bookmarks in Atlas, and searches and navigations in Deep Research. ChatGPT Canvas and ChatGPT Apps run in a sandbox that detects unexpected communication and asks for consent.
- **Advice.** When you add a model to an application, ask what controls a human agent would have in the same situation, and implement those. OpenAI expects a maximally intelligent model to resist social engineering better than a human, but says relying on that is not always feasible or cost-effective.

## Practical takeaways

- Do not rely on an input classifier ("AI firewall") as the only defense.
- Map each agent for a source (untrusted content) and a sink (send, link, tool). Put a control at each sink.
- Cap capabilities in code: spend limits, recipient allowlists, confirmation for sending data to outside parties.
- Show the user the exact data that will leave, before it leaves.
- Design as if some injections will succeed.

## Entities

[[openai]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[agent-permissions-and-approvals]]

## Notable claims & data

- The 50% success figure is from external researchers' 2025 test on ChatGPT, as OpenAI reports it. No method is shown.
- The claim that input filters fail on social-engineering attacks agrees with the adaptive-attack results Anthropic reports in [[anthropic-prompt-injection-defenses-browser]], where classifiers lower but do not remove the rate.

## Connections

- Safe Url detail: [[openai-agent-link-safety]].
- Earlier OpenAI overview: [[openai-understanding-prompt-injections]]. Training side: [[openai-hardening-atlas-prompt-injection]].
- Related design thinking in [[openai-agent-security-enterprise]] (independent boundaries, enforced controls).
