---
title: LLM-discovered 0 days
type: source
created: 2026-12-16
updated: 2026-12-16
author: Nicholas Carlini, Keane Lucas, Evyatar Ben Asher, Newton Cheng, Hasnain Lakhani, David Forsythe, Kyla Guru
date: 2026-02-05
source_url: https://www.anthropic.com/research/zero-days
source_path: raw/anthropic-llm-discovered-0-days.md
source_id: S258
publisher: Anthropic Frontier Red Team
evidence: vendor-measured
edition: Claude Opus 4.6 release, 2026-02-05
models: ["Claude Opus 4.6"]
as_of: 2026-12-16
tags: [anthropic, zero-day, opus-4-6, memory-corruption, fuzzing, safeguards]
---

# LLM-discovered 0 days

> Anthropic reports that Claude Opus 4.6 found more than 500 validated high-severity open-source bugs with no special tooling, and describes its misuse safeguards.

## Summary

Anthropic put Claude Opus 4.6 in a virtual machine with open-source projects, standard utilities, debuggers, and fuzzers. It gave no custom harness and no instructions for the tools. Anthropic reports it found and validated more than 500 high-severity vulnerabilities.

The method differs from fuzzing. Claude reads Git history for fixes and looks for sibling code paths that lack the fix. It searches for risky calls. It reasons about file formats. Three patched cases show this: GhostScript, OpenSC, and CGIF.

Anthropic focused on memory corruption because crashes and address sanitizers validate it. Claude then critiqued, de-duplicated, and re-ranked the crashes, and humans validated each bug and wrote patches. The post also describes new misuse safeguards (cyber probes and possible real-time blocking) and says 90-day disclosure windows may not survive LLM-scale discovery.

## Key points

- No task-specific scaffolding: the model used coreutils, Python, debuggers, and fuzzers.
- GhostScript: found a missing bounds check at a second caller (`gs_type1_blend` in `gdevpsfx.c`) after it read a fix commit.
- OpenSC: a `strcat` chain into a 4096-byte `PATH_MAX` buffer. Fuzzers rarely reach it.
- CGIF: LZW output can exceed input size, which breaks the library's size assumption.
- Safeguards: probes that read model activations, and enforcement that may block traffic in real time.
- The post says "industry-standard 90-day windows may not hold up".

## Practical takeaways

- Point a current frontier model at your own C and C++ code with a sanitizer build. Count only bugs that crash or trip a sanitizer.
- Ask the model to find incomplete fixes: take each past security fix and look for other callers of the same function.
- Add a second pass that critiques, de-duplicates, and ranks findings before a person reads them.
- Plan for more reports and shorter disclosure timelines in your own policy.
- Expect cyber-misuse filters to flag some legitimate security prompts. Plan how your team will work around that (for example, a vendor access program).

## Entities

[[anthropic]], [[oss-fuzz]]

## Concepts

[[ai-vulnerability-discovery]], [[fuzzing]], [[memory-safety]], [[static-analysis]], [[ai-cyber-capability-and-misuse]], [[coordinated-vulnerability-disclosure]], [[ai-patching]]

## Notable claims & data

- ">500 high-severity vulnerabilities" is an Anthropic claim. The post names only three bugs.
- Anthropic says all bugs were validated before reporting. Early on, its researchers wrote patches by hand.

## Connections

- [[anthropic-partnering-mozilla-firefox-security]]: applies the same approach to Firefox.
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: cites this post for Opus 4.6 results.
- [[project-zero-naptime-big-sleep-large-language-models-catch]]: an earlier LLM bug-finding method.
