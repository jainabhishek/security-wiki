---
title: A thousand fewer paths to root
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI Cyber team
date: 2026-11-04
source_url: https://openai.com/index/a-thousand-fewer-paths-to-root/
source_path: raw/openai-thousand-fewer-paths-root.md
source_id: S213
publisher: OpenAI
evidence: vendor-measured
edition: OpenAI research post, 2026-11-04; Linux kernel scans of July and mid-October 2026
models: [gpt-5.5-cyber, gpt-5.6-cyber, gpt-5.6-sol]   # names as written in the post; the main run used an unnamed "upcoming cyber model"
as_of: 2026-11-04
status:
superseded_by: []
tags: [linux-kernel, ai-vulnerability-discovery, exploit-generation, ai-patching, patch-the-planet, cost]
---

# A thousand fewer paths to root

> OpenAI reports an autonomous pipeline that found, reproduced, exploited, and patched 948 Linux kernel local privilege escalation bugs in one run for about $1.2 million of API credits.

## Summary

OpenAI built a five-stage pipeline: scout and analyst agents find candidates, triage agents reproduce them in a KASAN virtual machine, exploit agents build working exploits, a patch step writes fixes, and humans review before reporting. In a mid-October 2026 run on the latest kernel, it produced 2,308 candidates, 1,724 reproduced vulnerabilities, 291 information-leak proofs of concept, and 948 distinct local privilege escalation (LPE) exploits for $1,213,430. The post shows the method and per-stage costs, so the figures are vendor-measured, though the run used an unreleased model and outsiders cannot repeat it. OpenAI reports 10 novel exploitation techniques. It also reports that an early run counted 20 of 200 exploits for the wrong bug, so it added an independent check. OpenAI draws defender lessons on patch speed, rescanning, and isolation.

## Key points

- Funnel: 5,034 audit targets (about 7 percent of the kernel) to 2,308 candidates in 12 hours ($316,549), to 1,724 reproduced in 30 hours ($73,330), to 948 distinct LPEs.
- Total cost $1,213,430, about $1,279 per LPE exploit; successful exploits cost $359 on average, failed attempts cost much more.
- Targets ran stock desktop OS defenses: SMEP, SMAP, KASLR, HARDENED_USERCOPY.
- kernelCTF (hardened kernel): 21 LPE exploits and 25 information leak PoCs for about $32,936 in 112 hours.
- July 2026 run with GPT-5.6 Sol: 166 LPEs for $513,690. October run: 948 for $1,213,430, more than 5x as many despite three months of hardening.
- Within 10 days of the scan, 61 LPEs were patched upstream, 43 had staging patches, and 299 were in public discussion.
- Wrong-bug check: 20 of 200 early "successes" used a different 0-day.
- A technique library lifted GPT-5.5 Cyber from 76.2 to 88.9 percent on 63 candidates, but added only 1.5 points for GPT-5.6 Cyber.
- AI patches needed iteration: first drafts could add needless code, deviate from style, or miss variants.
- OpenAI says an out-of-date machine with a low-privilege account is equal to root for a well-resourced attacker.

## Practical takeaways

- Patch kernels and other base software fast. OpenAI advises that unpatched systems with local access count as root-equivalent.
- Isolate workloads (gVisor, Firecracker, containers with minimal privileges) to limit damage when a kernel or runtime bug is exploited.
- When you run AI bug-finding, validate each finding with a runnable proof, and add an independent check that the exploit used the bug you assigned.
- Rescan your own code when you change to a stronger model, and revalidate findings against the current main branch before reporting.
- Review AI-written patches adversarially: ask another model or a person whether the patch can be bypassed or misses variants.
- Set a give-up rule (for example, no progress in one hour) for automated exploit attempts to control cost.
- Re-test your agent harness at each model upgrade, since scaffolding that helped an older model may add little.

## Entities

[[openai]], [[codex-security]], [[codex]].

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[ai-cyber-capability-and-misuse]], [[vulnerability-management]], [[coordinated-vulnerability-disclosure]], [[agent-sandboxing]], [[formal-verification]], [[memory-safety]].

## Notable claims & data

- The hypothetical bounty value of $18.9M to $66.3M applies historical Pwn2Own and TyphoonPWN prices to 948 exploits. It is not money anyone paid.
- The main run used an unnamed "upcoming cyber model". The post names GPT-5.5 Cyber, GPT-5.6 Cyber, and GPT-5.6 Sol for comparison runs.
- OpenAI says costs are an upper bound and not the focus of the study.
- The post counts 948 unique LPEs after variant analysis, from 1,169 working exploits.

## Connections

Parallel reports from other vendors: [[google-advancing-frontier-cyber-defense-gemini-titanium]], [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]], [[anthropic-opt-vulnerability-finding-service-open-source-software]]. Its patch speed finding ties to the shorter disclosure timelines in the wiki's disclosure pages.
