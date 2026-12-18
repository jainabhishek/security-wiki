---
title: NCSC (UK)
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [uk, government, guidance, ai-security, disclosure]
---

# NCSC (UK)

> The UK National Cyber Security Centre. It publishes government guidance on secure software, AI security, vulnerability disclosure, and frontier AI risk.

## Overview

The NCSC is part of the UK government. Its guidance is labelled `standard` in this wiki, except named-author opinion blogs, which this wiki labels `community-guide` ([[ncsc-vibe-check-ai-may-replace-saas]]). It co-authors joint guidance with CISA and other agencies ([[ncsc-guidelines-secure-ai-system-development]], [[cisa-careful-adoption-agentic-ai-services]]).

## Key facts

- The Software Security Code of Practice (2025-05-07) has 14 principles in 4 themes. It is voluntary. It covers secure development frameworks, build environment protection, a disclosure process, and update support ([[gov-software-security-code-practice]]).
- The Code of Practice for the Cyber Security of AI (2025-01-31) includes least privilege for AI systems (2.6), audit logs of prompt and configuration changes (8.3), and a disclosure policy (6.4) ([[gov-code-practice-cyber-security-ai]]).
- The 2023 AI guidelines say to treat third-party models and serialized weights as untrusted code, and to scan and sandbox them ([[ncsc-guidelines-secure-ai-system-development]]).
- On prompt injection, the NCSC says LLMs do not enforce a boundary between instructions and data. It advises deterministic safeguards that limit what the system can do, and it warns against products that claim to "stop" prompt injection ([[ncsc-prompt-injection-not-sql-injection]]).
- A frontier AI evaluation: the best model completed 15.6 steps on average of a 32-step enterprise scenario with extended processing time. The best single run reached 22 of 32 ([[ncsc-why-cyber-defenders-need-be-ready-frontier]]).
- NCSC says three baseline actions hold: cut exposure, patch quickly, monitor and respond ([[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]]).
- Vibe coding: the NCSC calls it a spectrum. Move toward more oversight for authentication, authorisation, secrets, and safety-critical code ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]).
- Disclosure toolkit: publish `security.txt` (RFC 9116) with `CONTACT`, `POLICY`, and `EXPIRES` at `/.well-known/security.txt`. Do not force a non-disclosure agreement ([[ncsc-s-vulnerability-disclosure-toolkit]]).
- For AI safeguards, the NCSC says a bypass-reporting programme adds to deeper evaluation and is not proof of safety ([[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]).

## Relationships

- Concepts: [[prompt-injection]], [[prompt-injection-defenses]], [[coordinated-vulnerability-disclosure]], [[secure-development-lifecycle]], [[ai-generated-code-risks]], [[ai-cyber-capability-and-misuse]].
- Peers: [[cisa]], [[nist]], [[enisa]].
- The AI guidelines point to [[mitre-atlas]], [[slsa]], and [[owasp]].

## Appears in

- [[gov-software-security-code-practice]]
- [[gov-code-practice-cyber-security-ai]]
- [[ncsc-guidelines-secure-ai-system-development]]
- [[ncsc-prompt-injection-not-sql-injection]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]
- [[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[ncsc-s-vulnerability-disclosure-toolkit]]
- [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]
- [[cisa-careful-adoption-agentic-ai-services]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]

## Contradictions / open questions

- The NCSC says prompt injection may not be fixable at the model level ([[ncsc-prompt-injection-not-sql-injection]], 2025-12-08). Vendors present layered defenses as effective ([[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], 2025-06-13). The two claims differ in scope: risk reduction versus a full fix.
- The 15.6-step result describes models tested before March 2026. It does not describe later models ([[ncsc-why-cyber-defenders-need-be-ready-frontier]]).
- The code of practice says a certification scheme is planned but unpublished at the page date ([[gov-software-security-code-practice]]).
