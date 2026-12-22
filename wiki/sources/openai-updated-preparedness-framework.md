---
title: Our updated Preparedness Framework (v2)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2025-04-15
source_url: https://openai.com/index/updating-our-preparedness-framework/
source_path: raw/openai-updated-preparedness-framework.md
source_id: S278
publisher: OpenAI
evidence: vendor-claim
edition: Preparedness Framework Version 2 (last updated 2025-04-15)
tags: [preparedness-framework, cyber-capability-thresholds, safeguards, frontier-ai]
---

# Our updated Preparedness Framework (v2)

> OpenAI's Version 2 framework defines High and Critical capability thresholds for cyber, bio, and self-improvement risks, and the safeguards it requires at each.

## Summary

Preparedness Framework Version 2 (2025-04-15) is OpenAI's own policy for tracking frontier capabilities that could cause severe harm (death or grave injury of thousands, or hundreds of billions of dollars of damage). It tracks three categories: Biological and Chemical, Cybersecurity, and AI Self-improvement. Each has a High threshold (needs safeguards before deployment) and a Critical threshold (needs safeguards during development; development halts until a Critical-standard exists). The Cybersecurity High threshold is automating end-to-end operations against reasonably hardened targets or automating discovery and exploitation of operationally relevant vulnerabilities. A Safety Advisory Group reviews Capabilities Reports and Safeguards Reports. OpenAI wrote and applies this policy itself, and nobody outside can check that it is followed, so the label is `vendor-claim`. A later document, [[openai-s-frontier-governance-framework]] (2026-05-28), adds a three-tier cyber scale for legal compliance.

## Key points

- Five criteria for a tracked category: plausible, measurable, severe, net new, instantaneous or irremediable.
- Two levels: High and Critical. OpenAI says it has no Critical-capability model at the time of writing.
- Evaluation: use the strongest settings, a variant with negligible refusals, and the best scaffolds. A one-time test is a lower bound.
- Safeguard claims against malicious users: Robustness, Usage Monitoring, Trust-based Access. Against a misaligned model: Lack of Autonomous Capability, Value Alignment, Instruction Alignment, Reliable and Robust System Oversight, System Architecture (containerization, restricted permissions).
- Marginal-risk clause: OpenAI may relax requirements if a rival ships a high-risk system without safeguards, with conditions.
- Research Categories: Long-range Autonomy, Sandbagging, Autonomous Replication and Adaptation, Undermining Safeguards, Nuclear and Radiological.

## Practical takeaways

- Use the three safeguard claims for misuse (refuse, monitor, restrict access) as a checklist for any AI feature you ship.
- For agents you run, use the "System Architecture" claim: remove output channels and persistence the agent does not need, and run it in a container with restricted permissions. See [[agent-sandboxing]].
- Test your own safeguards with red-teaming and track time to patch a known jailbreak.
- Require identity verification for access to high-risk capabilities.

## Entities

[[openai]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[ai-red-teaming]], [[agent-monitoring-and-audit-logging]]

## Notable claims & data

- Cyber High threshold wording: removes bottlenecks to scaling cyber operations. Cyber Critical: functional zero-day exploits of all severity levels in many hardened critical systems without human intervention.

## Connections

Superseded in part for legal compliance purposes by [[openai-s-frontier-governance-framework]], which keeps the PF as its base. The trust-based access idea is put into practice in [[openai-introducing-trusted-access-cyber]].
