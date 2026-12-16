---
title: Mitigating prompt injection attacks with a layered defense strategy
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google GenAI Security Team
date: 2025-06-13
source_url: https://blog.google/security/mitigating-prompt-injection-attacks/
source_path: raw/google-mitigating-prompt-injection-attacks-layered-defense-strategy.md
source_id: S167
publisher: Google
evidence: vendor-claim
edition: Gemini 2.5 era, blog post 2025-06-13
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, google, gemini, layered-defense]
---

# Mitigating prompt injection attacks with a layered defense strategy

> Google describes five defenses it built into Gemini against indirect prompt injection, on top of adversarial training of Gemini 2.5.

## Summary

Google reports a layered plan for Gemini in Workspace and the Gemini app. The base layer is model hardening: Gemini 2.5 was trained on adversarial data. Five product defenses sit on top: content classifiers, "security thought reinforcement", markdown sanitization with URL redaction, a user confirmation framework, and user notifications. The post gives no attack-success rates. It does give one concrete design choice: the markdown sanitizer does not render external image URLs. Google says this makes the zero-click EchoLeak image attack (CVE-2025-32711) not applicable to Gemini.

## Key points

- Layers cover each stage of the prompt lifecycle: model hardening, ML detection, system safeguards.
- Classifiers come from a vulnerability catalog built with the Google AI Vulnerability Reward Program.
- "Security thought reinforcement" adds security instructions around untrusted content. This is a prompt-level, probabilistic layer.
- Suspicious URLs found with Google Safe Browsing are replaced by "suspicious link removed".
- Risky actions, such as deleting a calendar event, trigger a user confirmation.
- Users see a notification and a Help Center link when a defense fires.
- Google says it will add more defenses and more resilient models after the post date.

## Practical takeaways

- Do not render external images in model output in your own AI features. This blocks the image-URL leak path.
- Remove or flag suspicious URLs in model output before a user sees them.
- Ask for confirmation before destructive actions such as delete.
- Tell users when a defense blocked content, so they learn the attack pattern.
- Do not count prompt-level reminders to "ignore injected instructions" as a security control by themselves.

## Entities

[[google]], [[google-deepmind]], [[saif]].

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[llm-application-security]].

## Notable claims & data

- Google claims adversarial training "significantly" improved Gemini 2.5 defenses. The blog shows no numbers; the DeepMind white paper holds the technical detail, and this capture did not read it.
- Google says Gmail blocks more than 99.9 percent of spam, phishing, and malware.
- Claims here are `vendor-claim`: outsiders cannot check them from the post.

## Connections

Parallel to [[microsoft-defends-against-indirect-prompt-injection-attacks]]. Both rely on image blocking, human confirmation, and classifiers. The later paper [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]] shows that classifier and training defenses can fail against adaptive attackers. Google's design-level work is in [[arxiv-defeating-prompt-injections-design]] (CaMeL).
