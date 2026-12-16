---
title: "Microsoft SDL: Evolving security practices for an AI-powered world"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yonatan Zunger
date: 2026-02-03
source_url: https://www.microsoft.com/en-us/security/blog/2026/02/03/microsoft-sdl-evolving-security-practices-for-an-ai-powered-world/
source_path: raw/microsoft-sdl-evolving-security-practices-ai-powered.md
source_id: S003
publisher: Microsoft Security Blog
evidence: vendor-claim
edition: Microsoft SDL for AI, announced 2026-02-03
status:
tags: [microsoft, sdl, ai-security, threat-modeling, agent-identity]
---

# Microsoft SDL: Evolving security practices for an AI-powered world

> Microsoft's statement that its Secure Development Lifecycle now covers AI systems, with six pillars and six new guidance areas.

## Summary

Yonatan Zunger, Microsoft's Deputy CISO for AI, explains why AI breaks the trust-boundary assumptions behind the classic SDL. He says AI systems mix data, tools, APIs, and agents, so they have many entry points for unsafe input. The post then describes "SDL for AI" as a way of working built on six pillars, not a checklist. It lists six topics for which Microsoft plans new guidance. The post gives no measurements. It describes Microsoft's own approach.

## Key points

- Entry points for unsafe input: prompts, plugins, retrieved data, model updates, memory states, external APIs.
- Traditional threat models miss prompt injection, data poisoning, and malicious tool interactions.
- Training data and model weights need protection equal to source code.
- Six pillars: research, policy, standards, enablement, cross-functional collaboration, continuous improvement.
- New SDL guidance areas: threat modeling for AI, AI system observability, AI memory protections, agent identity and RBAC enforcement, AI model publishing, AI shutdown mechanisms.
- Microsoft says it will publish practical guidance on each area "in the coming months" (as of 2026-02-03).
- The post argues that policy needs examples, reusable patterns, templates, and automation, and that engineers should help write the requirements.

## Practical takeaways

- Add AI inputs to your threat model: prompts, tool outputs, retrieved documents, memory, and model or plugin updates.
- Give each AI agent its own identity with least-privilege access. Do not run agents under a shared human account.
- Log agent actions so you can reconstruct what an agent did.
- Decide how you stop an agent: write down a shutdown or kill step.
- Write security rules as examples and templates that engineers can copy. Avoid long checklists.

## Entities

[[microsoft]]

## Concepts

[[secure-development-lifecycle]], [[threat-modeling]], [[llm-application-security]], [[prompt-injection]], [[agent-identity-and-credentials]], [[coding-agent-security]]

## Notable claims & data

- The raccoon-with-monocle example is a thought example in the post, not a measured attack.
- The six "coming" guidance topics were announced, not published, on 2026-02-03. A later source may have the guidance.

## Connections

- [[microsoft-securing-future-july-2026-progress-report-microsoft]] reports Microsoft's results in the same period.
- [[nist-sp-800-218a-secure-software-development-practices]] is the NIST profile for secure development of AI models. It covers a similar area from a standards view.
- [[nist-sp-800-218-rev-1-ssdf-version]] is the base framework that SDL maps to.
