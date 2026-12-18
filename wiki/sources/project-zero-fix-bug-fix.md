---
title: How to fix a bug in a fix
type: source
created: 2026-12-16
updated: 2026-12-16
author: Natalie Silvanovich (Google Project Zero)
date: 2026-10-06
source_url: https://projectzero.google/2026/10/emergency-patching.html
source_path: raw/project-zero-fix-bug-fix.md
source_id: S391
publisher: Google Project Zero
evidence: community-guide
tags: [emergency-patching, feature-flags, hotpatching, vulnerability-response, patch-delivery]
---

# How to fix a bug in a fix

> Project Zero describes four ways vendors ship urgent security fixes faster than a normal update, and asks vendors to build one before an emergency.

## Summary

Silvanovich lists the six stages of patching (triage, development, testing, partner review, delivery, activation). She says testing and delivery, not triage or coding, limit emergency fixes at most vendors. She then describes four fast methods: feature flags, filtering, alternate update channels, and hotpatching. Each has a trade-off. She links the need to LLMs that speed up bug discovery and exploitation.

## Key points

- Feature flags: test each flag value in advance; delivery is tiny; works only for features the vendor chose to make switchable. Example: Apple disabled Group FaceTime with a flag in 2019.
- Dual stack: Meta ships two versions of WebRTC in one binary and picks one by flag. A dual stack of two different libraries could make a bug unreachable.
- Filtering: update rules that block input needed to reach the bug. More flexible than flags. Costs performance and needs testing once the bug is known. Example: Android Intent Firewall.
- Alternate channels: smaller, faster update paths such as Android APEX. Loading libraries by `dlopen` without checking their origin can add serious vulnerabilities.
- Hotpatching: Linux Livepatch and Windows hotpatch replace functions in a running process. Limits: shared structure changes; write-execute page mapping can weaken exploit mitigations; no help with testing.
- Triage and patch development are rarely the bottleneck unless the vendor lacks a full inventory of components and owners.

## Practical takeaways

- Before the next emergency, write down the stages from report to patched users in your product and time each one.
- Put a remote kill switch (feature flag) around risky parsers, codecs, and new features that process untrusted input. Test both flag values in CI.
- Keep a complete component inventory with an owner for each one. Project Zero names its absence as a cause of delay.
- If you add a way to update a library outside releases, verify a signature on the library before you load it.
- Decide ahead of time who can approve an emergency out-of-band release.

## Entities

[[project-zero]], [[google]], [[microsoft]]

## Concepts

[[incident-response]], [[vulnerability-management]], [[ai-patching]], [[sbom]], [[signing-and-provenance]]

## Notable claims & data

- The post gives no measured patch times. Its claims come from Project Zero's experience with vendors and public examples.

## Connections

- Pace pressure from AI discovery: [[microsoft-note-this-month-s-patch-tuesday]], [[google-m-trends-2026-report-executive-edition]].
- Disclosure side of the same problem: [[project-zero-policy-disclosure-2026-edition]].
