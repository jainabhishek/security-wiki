---
title: "Expanding Project Glasswing"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-06-02
source_url: https://www.anthropic.com/news/expanding-project-glasswing
source_path: raw/anthropic-expanding-project-glasswing.md
source_id: S251
publisher: Anthropic
evidence: vendor-claim
models: ["Claude Mythos Preview", "Claude Opus 4.8"]
as_of: 2026-12-16
tags: [project-glasswing, anthropic, access, open-source, critical-infrastructure, cyber-verification-program]
---

# Expanding Project Glasswing

> Anthropic adds about 150 organizations to Project Glasswing and states its two-part aim: wide safe access to better tools, and a shift from finding bugs to fixing them.

## Summary

In June 2026 Anthropic extended Glasswing from about 50 partners to about 150 more, in over 15 countries. The new group adds power, water, healthcare, communications, and hardware, and many vendors whose code others depend on. Anthropic says that other AI companies will have Mythos-class models within 6 to 12 months, possibly without safeguards. It describes Claude Security (scans and patches, built on public models such as Claude Opus 4.8) and tools released on request to trusted security teams. It says that safeguards strong enough for a general release of Mythos-class models do not exist yet.

## Key points

- About 150 new organizations. Each must meet Anthropic's security requirements.
- Anthropic estimates that a major attack on most partners could affect over 100 million people.
- Forecast (Anthropic): within 6 to 12 months many companies will have Mythos-class models.
- The bottleneck is verifying, disclosing, and patching, not finding.
- Partners use the model to write patches and to run pre-release checks.
- Claude Security uses public frontier models such as Claude Opus 4.8.
- The Cyber Verification Program will grow, to give Mythos-class capability to more organizations for defensive tasks.
- Anthropic has not released Mythos-class models to the public, because it has not built strong enough safeguards.

## Practical takeaways

- Do not wait for Mythos-class access. Use generally available models for code scanning now, as the post says many organizations already do.
- Put effort into patch speed: triage, review, and deploy. The post names these as the limit.
- Apply for the Cyber Verification Program if your security staff need fewer cyber safeguards for authorized work.
- Use AI for pre-release checks so bugs do not ship.
- Consider memory-safe rewrites of legacy code with AI help, which the post lists as a defensive use.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[ai-patching]], [[coordinated-vulnerability-disclosure]], [[memory-safety]], [[vulnerability-management]]

## Notable claims & data

- All claims are Anthropic's. The forecast of "6 to 12 months" is a prediction, not a measurement.
- The "100 million people" figure is Anthropic's estimate for most partners.
- The "10,000 flaws" figure comes from [[anthropic-project-glasswing-initial-update]].
- The post links the claim that exploit cost has dropped to its own earlier writing, not to data.

## Connections

- Follows [[anthropic-project-glasswing-initial-update]].
- Followed by [[anthropic-introducing-anthropic-cyber-mission]], which merges Glasswing into the Cyber Verification Program and says Glasswing did not cut cyber risk enough.
- Counterpart at OpenAI: [[openai-expanding-daybreak-as-cyber-defense-window-narrows]].
