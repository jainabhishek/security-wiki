---
title: "Deploying AI Systems Securely"
type: source
created: 2026-12-21
updated: 2026-12-21
author: NSA AISC, CISA, FBI, ASD ACSC, CCCS, NCSC-NZ, NCSC-UK
date: 2024-04-15
source_url: https://www.cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely
source_path: raw/cisa-joint-guidance-deploying-ai-systems-securely.md
source_id: S191
publisher: CISA, NSA, FBI, partners
evidence: standard
edition: April 2024, Ver. 1.0 (U/OO/143395-24)
tags: [ai-deployment, model-weights, zero-trust, government-guidance]
---

# Deploying AI Systems Securely

> Joint guidance for organizations that host AI systems built by someone else.

## Summary

The guide applies normal IT security to self-hosted AI systems and adds controls for models. It covers the deployment environment, validation and protection of the model, and daily operation. It excludes organizations that only use AI systems that others deploy. So a company that only calls a hosted model API is outside its scope. The capture covers all 11 pages.

## Key points

- Require a threat model from the primary developer of the AI system (p.3).
- Do not run a new model at once in the enterprise environment. Inspect it in a secure development zone first (p.6).
- Run models in hardened containers or VMs, with firewall allow lists (p.4).
- Validate and sanitize all input to an exposed API. The guide names prompt injection (p.7).
- Run a full evaluation after each model version change (p.8).

## Practical takeaways

- If you host a model, inspect and scan it in an isolated environment before production.
- Store hashes of each model release, and keep code, configurations, and models in version control.
- Require phishing-resistant MFA for administrators of the AI system.
- Log inputs, outputs, and errors, and set alerts.
- Keep a tested way to roll back to the last good model.

## Entities

[[cisa]], [[ncsc-uk]], [[nist]], [[mitre]], [[owasp]].

## Concepts

[[llm-application-security]], [[software-supply-chain-security]], [[prompt-injection]].

## Notable claims & data

- The guide dates from April 2024. It does not cover agents that call tools, or MCP.
- It gives no measured effect for any control.

## Connections

Extended by [[cisa-ai-data-security-best-practices-securing-data]]. Expands two sections of [[ncsc-guidelines-secure-ai-system-development]].
