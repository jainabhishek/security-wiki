---
title: "Patch the Planet: a Daybreak initiative to support open source maintainers"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-06-22
source_url: https://openai.com/index/patch-the-planet/
source_path: raw/openai-patch-planet-daybreak-initiative-support-open-source.md
source_id: S249
publisher: OpenAI
evidence: vendor-claim
models: ["GPT-5.5-Cyber", "GPT-5.5"]
as_of: 2026-12-16
tags: [open-source, daybreak, trail-of-bits, triage, ai-vulnerability-discovery, openai]
---

# Patch the Planet: a Daybreak initiative to support open source maintainers

> OpenAI and Trail of Bits pair AI bug finding with human review, so that open-source maintainers receive checked findings and patches.

## Summary

Patch the Planet gives open-source projects help from Trail of Bits engineers who use OpenAI models and Codex Security. A human reviews every finding before it reaches a maintainer. The first round covers nine named projects, including cURL, Sigstore, pyca/cryptography, the Go project, and Python. OpenAI reports hundreds of issues and dozens of merged patches across 19 projects. It also lists results from wider Daybreak work: Linux kernel PoCs, a 23-year-old OpenBSD bug, FreeBSD privilege escalations, dnsmasq CVEs, and browser bugs.

## Key points

- Trail of Bits committed its whole security research organization for the first surge. HackerOne and Calif support triage and disclosure.
- Projects receive ChatGPT Pro, conditional Codex Security access, and API credits.
- Review gate: reproduce, check against docs and threat model, deduplicate, reassess severity, then submit.
- Reusable outputs: fuzzing harnesses, CVE-variant pipeline, differential testing, spec-based tests.
- Fuzzing lab built in under a day (Trail of Bits estimates several weeks by hand).
- Linux: 8 pointer-leak PoCs and 24 local privilege escalation exploits from over 30 million lines.
- FreeBSD: 34 confirmed vulnerabilities, 7 local privilege escalation PoCs.
- OpenBSD: 23-year-old use-after-free in System V semaphores.
- HTTP/2 Bomb: over 880,000 sites with affected servers (Calif's estimate).
- Chrome V8: 5 exploitable bugs; Safari: over 10 in about a week.

## Practical takeaways

- Put a human check between any AI scanner and your maintainers or developers: reproduce, deduplicate, and re-rate severity.
- Build a variant search: take your own past CVEs, extract the pattern, and search the rest of the code for it.
- Use differential testing when you have two implementations of one protocol or format.
- Write property-based and invariant tests from the spec or RFC.
- If you maintain a widely used open-source project, apply to the program. If you depend on one, ask what help its maintainers want, because OpenAI says maintainers control patches and disclosure.

## Entities

[[openai]], [[codex]], [[codex-security]], [[sigstore]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[fuzzing]], [[coordinated-vulnerability-disclosure]], [[software-supply-chain-security]], [[secure-code-review]]

## Notable claims & data

- OpenAI reports all counts. Trail of Bits time estimates ("several weeks") are estimates.
- The 880,000-site figure is Calif's analysis, as cited by OpenAI.
- Many details are withheld during disclosure, so most findings cannot be checked yet.
- The post names "GPT-5.5-Cyber" and "GPT-5.5" as printed, with no API IDs.

## Connections

- Same program family: [[openai-scaling-cyber-defenders-daybreak]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]].
- Parallel Anthropic effort: [[anthropic-oss-scanner]] and [[anthropic-introducing-anthropic-cyber-mission]]. OpenAI keeps human review before reports; OSS Scanner sends reports without human review.
- Agrees with the maintainer-overload problem in [[enisa-s-view-cybersecurity-frontier-ai-era]].
