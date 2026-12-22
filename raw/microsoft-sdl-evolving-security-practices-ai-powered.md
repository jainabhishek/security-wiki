# Microsoft SDL: Evolving security practices for an AI-powered world — Microsoft Security Blog (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/02/03/microsoft-sdl-evolving-security-practices-for-an-ai-powered-world/
> Publisher: Microsoft Security Blog (Best practices) · Date: 2026-02-03
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed).

Author: Yonatan Zunger, Corporate Vice President and Deputy CISO, AI. Reading time: 6 minutes.

## Introduction (no heading)

- Microsoft's Secure Development Lifecycle (SDL) now covers AI-specific risks as well as the older software-security areas.
- The post calls "SDL for AI" a dynamic framework, not a checklist: research, policy, standards, enablement, cross-functional collaboration, continuous improvement.

## Why AI changes the security landscape

- **AI security versus traditional cybersecurity.** Normal software has clear trust boundaries. AI systems merge structured and unstructured data, tools, APIs, and agents in one platform. This widens the attack surface and makes purpose limitation and data minimization harder.
- **Expanded attack surface and hidden vulnerabilities.** Entry points for unsafe input include prompts, plugins, retrieved data, model updates, memory states, and external APIs. Traditional threat models miss prompt injection, data poisoning, and malicious tool interactions.
- **Loss of granularity and governance complexity.** Context boundaries flatten, so sensitivity labels and purpose limits are hard to enforce. Open questions: how to protect temporary memory, backend resources, and replicated caches; how to treat anonymous users; how to tell queries from commands.
- **Multidisciplinary collaboration.** AI risk also starts in business process and application UX, which SDL did not cover before.
- **Novel risks.** Systems accept all input as valid, so "ignore previous instructions" style attacks work. Outputs are non-deterministic. Cached memory can leak or be poisoned.
- **Data integrity and model exploits.** Training data and model weights need protection equal to source code. Example: a poisoned authentication model that accepts an image of a raccoon with a monocle as "True" gives the attacker a skeleton key.
- **Speed and sociotechnical risk.** Model updates, tools, and agent behavior change faster than review cycles. The post asks for iterative controls, faster feedback, and telemetry-driven detection.

## SDL as a way of working, not a checklist

- Policy that teams tick off mechanically does not address real threats. AI is flexible, so requirements must allow for that flexibility.
- Good AI security policy gives examples of "good", explains how a mitigation lowers risk, and gives reusable patterns. It relies on automation and templates, and on co-created requirements and joint threat modeling.

Six pillars of SDL for AI (the post describes each in a paragraph):

1. Research (for example prompt injection and model poisoning).
2. Policy (living documents tied to development stages).
3. Standards (technical and operational standards that turn policy into design patterns).
4. Enablement (tools, communications, training).
5. Cross-functional collaboration.
6. Continuous improvement (feedback loops that update standards, policy, and training).

## What's new in SDL for AI

Areas with new guidance and tooling:

- Threat modeling for AI.
- AI system observability.
- AI memory protections.
- Agent identity and RBAC enforcement.
- AI model publishing.
- AI shutdown mechanisms.

The post says Microsoft will share practical guidance on each topic "in the coming months".
