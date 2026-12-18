---
title: Google Workspace's continuous approach to mitigating indirect prompt injections
type: source
created: 2026-12-16
updated: 2026-12-16
author: Adam Gavish (Google GenAI Security Team)
date: 2026-04-02
source_url: https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections/
source_path: raw/google-workspace-s-continuous-approach-mitigating-indirect.md
source_id: S178
publisher: Google (Security blog)
evidence: vendor-claim
edition: Workspace with Gemini, April 2026 description
tags: [prompt-injection, defense-in-depth, red-teaming, gemini, workspace]
---

# Google Workspace's continuous approach to mitigating indirect prompt injections

> Google describes the process it runs to find new indirect prompt injection attacks and to keep its Workspace with Gemini defenses current.

## Summary

Google says indirect prompt injection (IPI) is not a problem that a team solves once. Its Workspace with Gemini product reads many data sources, so attackers have many places to plant instructions. The post describes a loop with four steps. Google finds new attacks, expands each into many variants, updates each defense layer, and measures the result. The post adds detail to an earlier Google post on the layered architecture (June 2025). The post gives almost no numbers. Google reports its results; nobody outside Google can check them from this post.

## Key points

- Attack discovery has five sources: human red-teaming, automated red-teaming, the Google AI Vulnerability Rewards Program (VRP) with live hacking events, tracking of public attack disclosures, and a vulnerability catalog that maps each attack to a technique and impact category.
- Google uses a tool named Simula to turn each cataloged attack into synthetic variants for training and testing. Google reports a 75% boost in synthetic data generation.
- Deterministic defenses (user confirmation, URL sanitization, tool chaining policies) sit behind a central Policy Engine. Google changes config to ship "point fixes", such as regex takedowns, faster than it can refresh a model.
- ML-based defenses are retrained on the synthetic data with separate training and validation sets.
- LLM-based defenses are tuned by prompt engineering against agreed metrics.
- Gemini model hardening trains the model to ignore instructions embedded in data. Google reports a lower attack success rate and no loss in routine use. It gives no figures.
- Google measures each defense change by running end-to-end attack simulations on Workspace apps (such as Gmail and Docs) with the defense on and off.

## Practical takeaways

- Keep a catalog of every prompt injection attack that reaches your AI features, whether from your red team, a bug report, or public news. Record the technique and the owner for each entry.
- Keep fast, config-only controls (URL allow-lists, tool-chaining rules, confirmation prompts) outside the model, so you can ship a fix in hours and not wait for a model update.
- Re-run the same attack set with a defense on and off before you claim that a new defense helps.
- Run a bug bounty or a private test event for your AI features if you ship them to customers.

## Entities

[[google]], [[saif]], [[github]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[llm-application-security]]

## Notable claims & data

- Google reports a 75% increase in synthetic data generation after adopting Simula (vendor-claim; no method shown).
- Google reports that Gemini model hardening lowered attack success without a loss in routine performance (vendor-claim; no numbers).
- The post links Google's "deterministic defenses" to SAIF guidance on agents.

## Connections

- Extends [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], the June 2025 post on the layered architecture.
- Related to [[google-did-user-ask-this-securing-ai-agents]] and [[google-saif-components-generative-ai-systems]].
- Compare with [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], which reports that published defenses fall to adaptive attackers.
