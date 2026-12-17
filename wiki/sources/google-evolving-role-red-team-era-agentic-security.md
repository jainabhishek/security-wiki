---
title: The Evolving Role of the Red Team in the Era of Agentic Security
type: source
created: 2026-12-16
updated: 2026-12-16
author: Daniel Fabian (Head of Google Red Teams)
date: 2026-08-13
source_url: https://blog.google/security/the-evolving-role-of-the-red-team-in-the-era-of-agentic-security/
source_path: raw/google-evolving-role-red-team-era-agentic-security.md
source_id: S017
publisher: Google (Security blog)
evidence: vendor-claim
tags: [red-team, agentic-attacks, threat-prediction, google]
---

# The Evolving Role of the Red Team in the Era of Agentic Security

> A Google Red Team post that predicts how attackers will use AI agents and tells red teams to build agents that simulate them.

## Summary

Daniel Fabian says attackers will use autonomous agents to gain sophistication, scale, and speed. Google reports that actors who work at volume (ransomware operators, initial access brokers) will adopt agents first. Targeted actors will wait, because agents add noise.

The post is a prediction, not a measurement. Google states that concrete threat intelligence on real attacker agents is limited. It forecasts that open-weight models will match today's frontier cyber ability in 6 to 12 months. It advises red teams to build modular subagents joined by an orchestrator.

## Key points

- Three dimensions of change: sophistication, scale without extra human effort, and speed near machine time (shrinking dwell time).
- Five predicted uses: industrialized social engineering, automated attack chains with on-device models, cheaper supply chain attacks (xz-utils-style, and malicious skill files for agents), low-cost offensive tools, and fast use of poor security hygiene.
- Google expects open-weight models to match today's frontier models in cyber capability within 6 to 12 months.
- Defenders keep two advantages: knowledge of their own environment, and first use of the same tools.
- Three questions for blue teams: separate benign from malicious agents; detect in near real time; avoid corrective controls that wait on a human.

## Practical takeaways

- Remove credentials from disk, retire weak passwords, and cut over-privileged accounts. The post says agents find these fastest.
- Add agent traffic to your detection plan. Decide how you tell your own coding agents' activity from an attacker's agent.
- Check that your alerts reach a responder in minutes. Where a response step waits for a human, add an automatic first action (isolate a host, revoke a token).
- Add skill files and agent plugins to your supply chain review, because the post names malicious skill files as a target.
- For red-team work, automate one stage at a time (recon, initial access, lateral movement) and keep each stage as a separate module.

## Entities

[[google]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-red-teaming]], [[software-supply-chain-security]], [[incident-response]], [[agent-identity-and-credentials]], [[secrets-management]]

## Notable claims & data

- Google predicts open-weight models will match today's frontier cyber ability in 6 to 12 months. This is a forecast with no data in the post.
- Google cites more bug bounty reports as evidence of "democratization", with no numbers.
- The post says agents can finish objectives before an analyst reviews an alert. No measurement is given.

## Connections

- [[anthropic-mapping-ai-enabled-cyber-threats]] gives a structured map of AI-enabled attacker behavior that supports the same trend.
- [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]] covers the defender side of the same shrinking-time problem.
