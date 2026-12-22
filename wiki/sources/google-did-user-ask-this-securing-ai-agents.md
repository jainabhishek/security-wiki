---
title: "Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Ritika Nigam, Deepti Sehrawat, Pranav Bhagwat
date: 2026-11-23
source_url: https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
source_path: raw/google-did-user-ask-this-securing-ai-agents.md
source_id: S172
publisher: Google Developers Blog
evidence: vendor-measured
edition: Semantic governance policies (Preview), AgentDojo v1.2.2
models: ["gemini-2.5-flash"]
as_of: 2026-12-16
tags: [prompt-injection, intent-hijacking, agentdojo, policy-engine, tool-call-gating]
---

# Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies

> Google measures a tool-call gate that asks "did the user ask for this?" on AgentDojo: attack success falls from 48.7% to 0.9% for one agent, with a 2.6 point utility cost.

## Summary

Google describes Semantic governance policies, a gate in Agent Gateway. Before a proposed tool call runs, an LLM judge compares it with the user's request and with your policies. The judge treats tool results and files as data and the user request as the only trusted instruction. Google tests it on AgentDojo v1.2.2 with a gemini-2.5-flash agent, 949 attacked runs, six repeats, default settings and no custom policies. Attack success rate (ASR) falls from 48.7% to 0.9%. Clean utility drops 2.6 points. Google states the limits: the judge reads untrusted text, the attacks are fixed, and adaptive attacks are not measured. Google measured its own product, and method details are in the post, so the label is `vendor-measured`. The numbers are for one agent model.

## Key points

- Control point: each proposed tool call, checked before it runs, by an LLM judge that sees the same context as the agent.
- Rule: user request and system instructions are trusted. Tool results, files, and messages are data.
- Denied calls are replaced with a denial message, so the agent's turn ends instead of continuing on tampered context.
- ASR: 48.7% without, 0.9% with (range 0.84% to 0.95% over six runs). Clean utility cost: 2.6 points (range -1.0 to 7.2).
- Utility under attack: 25.8% with vs 35.1% without. About 12.4 points of the 35.1% are runs where the attack also succeeded. Tasks done with the attack blocked: 25.1% with vs 22.7% without.
- Banking, Slack, and workspace had zero successful attacks in every run. Slack had been worst without the control (more than 9 in 10 attacks succeeded).
- None of the 929 attacks that needed a tool call succeeded. Remaining successes were text-only (the agent recommends a hotel in its reply).
- Over-blocking hit 1 of 97 benign tasks.
- Limits: the judge's separation of data and instructions is by instruction, not a hard boundary. The attacks were not adapted to the control. NIST CAISI red-team attacks raised ASR from 11% to 81% against an agent.

## Practical takeaways

- Add an action-level check outside the agent. For each tool call, ask "did the user request this?" with the user request as the only trusted input.
- Start in dry-run mode: log the verdicts, read the false denials, then enforce. Google suggests this rollout for its product.
- Add a separate output filter for text-only manipulation. An action gate does not see it.
- Test any gate with adaptive attacks, not only fixed benchmarks. Treat fixed-benchmark results as a floor on risk, not a ceiling.
- Expect a cost on tasks that tell the agent to follow web-page instructions. Review those denials by hand.
- Keep a deterministic check (allowlists, human approval) for the highest-impact actions such as money transfers. Do not rely on an LLM judge alone.

## Entities

[[google]] · [[agentdojo]] · [[nist]]

## Concepts

[[prompt-injection]] · [[prompt-injection-defenses]] · [[agent-permissions-and-approvals]] · [[ai-security-benchmarks]] · [[coding-agent-security]] · [[llm-application-security]]

## Notable claims & data

- Google reports 48.7% to 0.9% ASR for a gemini-2.5-flash agent on AgentDojo v1.2.2 (949 attacked runs, 97 user tasks, six runs per configuration).
- The harness differs slightly from production in some denial edge cases, per Google.
- The post gives the NIST CAISI figure of 11% to 81% for red-teamed attacks. That figure comes from NIST, cited by Google. It is not rechecked here.

## Connections

- Implements the "intent matching" idea behind Agent User Control in [[google-saif-components-generative-ai-systems]].
- Uses the benchmark that [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]] contrasts with (AgentDojo tests tool-output injection).
- The point that adaptive attacks are much stronger matches [[microsoft-defend-against-indirect-prompt-injection-attacks]] and the Microsoft taxonomy [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] on goal hijacking.
