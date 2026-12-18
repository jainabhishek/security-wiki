---
title: Daybreak (OpenAI cyber-defense program)
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [daybreak, openai, cyber-defense, codex-security, trusted-access]
models: ["GPT-5.6 Sol", "GPT-5.6-Cyber", "GPT-6 Cyber"]
as_of: 2026-12-16
---

# Daybreak (OpenAI cyber-defense program)

> OpenAI's program that gives approved defenders access to cyber-capable models and tools.

## Overview

Daybreak groups several things: access tiers, the Codex Security tools, the Daybreak Defense Factory preview, and open-source work such as Patch the Planet ([[openai-daybreak-tools-securing-every-organization-world]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]). Evidence is mostly `vendor-claim`. The sources give no launch date for Daybreak itself.

## Key facts

- Daybreak Blue gives verified defenders frontier general models with safeguards tuned for defense. Daybreak Red gives purpose-trained cyber models such as GPT-5.6-Cyber. Red needs separate approval ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-gpt-6-3-astra-system-card]]).
- OpenAI reports (2026-08-10) an internal completion rate for advanced cyber requests of 95.0% for GPT-5.6-Cyber and 1.5% for GPT-5.6 Sol ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]]).
- OpenAI rated GPT-5.6 Sol and GPT-5.6-Cyber High, not Critical, on cyber. On 2026-08-07 it said it could not rule out Critical for the coming Astra model ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-responding-next-frontier-critical-cyber-capabilities]]).
- GPT-6 Cyber (2026-11-05): 48.5% on ExploitGym against 32.1% for GPT-5.6 Cyber, per OpenAI ([[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]).
- Individual Daybreak accounts need hardware security keys from 2026-09-01 ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]]).
- OpenAI commits $1 billion of subsidized access over six months for frontline defenders ([[openai-preparing-next-security-sprint-harden-openai]]).
- Daybreak Defense Factory (preview) scans connected GitHub repositories, imports findings from Snyk, Endor Labs, and Wiz, and drafts patches for review. Docs tell you to confirm that the attack path fails on the merged revision ([[openai-daybreak-defense-factory]], [[openai-codex-security]]).
- Codex Security cloud reports over 30 million commits scanned in over 30,000 codebases (OpenAI figures) ([[openai-daybreak-tools-securing-every-organization-world]]).
- Patch the Planet: Trail of Bits engineers worked on 19 open-source projects with a human review gate before reports reach maintainers ([[openai-patch-planet-daybreak-initiative-support-open-source]]).

## Relationships

- Run by [[openai]]. Built on [[codex]] and [[codex-security]].
- Counterpart at Anthropic: [[project-glasswing]].
- Concept pages: [[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[coordinated-vulnerability-disclosure]], [[ai-patching]].

## Appears in

- [[openai-daybreak-defense-factory]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[openai-patch-planet-daybreak-initiative-support-open-source]]
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]
- [[openai-gpt-6-3-astra-system-card]]
- [[openai-preparing-next-security-sprint-harden-openai]]
- [[openai-scaling-coordinated-response-critical-vulnerabilities]]

## Contradictions / open questions

- Ratings changed by model. The 2026-08-10 post rates GPT-5.6-Cyber High. The 2026-08-07 post says OpenAI cannot rule out Critical for the coming "Astra". The 2026-11-05 system card rates GPT-6 Cyber Critical in cybersecurity, as GPT-6 Astra. The sources do not fully tie the Astra names together ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-responding-next-frontier-critical-cyber-capabilities]], [[openai-gpt-6-cyber-system-card]]).
- Patch the Planet: one post says over 30 projects committed, and the Trail of Bits post says 19 projects were worked ([[openai-daybreak-tools-securing-every-organization-world]], [[openai-patch-planet-daybreak-initiative-support-open-source]]).
- OpenAI sends AI reports to maintainers only after human review. Anthropic OSS Scanner sends them without human review ([[openai-patch-planet-daybreak-initiative-support-open-source]], [[anthropic-oss-scanner]]).
