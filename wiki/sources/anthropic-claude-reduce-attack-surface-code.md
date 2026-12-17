---
title: Using Claude to reduce the attack surface of code
type: source
created: 2026-12-16
updated: 2026-12-16
author: Chris Rohlf (Anthropic Frontier Red Team)
date: 2026-10-20
source_url: https://www.anthropic.com/research/attack-surface-reduction
source_path: raw/anthropic-claude-reduce-attack-surface-code.md
source_id: S016
publisher: Anthropic
evidence: vendor-measured
edition: OpenSSH 10.4 to 10.6 case study
tags: [attack-surface, configuration, openssh, ai-defense, pre-authentication]
---

# Using Claude to reduce the attack surface of code

> Anthropic reports that Claude found 493 attack-surface issues in 25 open source projects, plus a long OpenSSH case study, and releases a three-pass method.

## Summary

Anthropic's Frontier Red Team argues that cutting reachable code protects against unknown bugs, which finding and fixing single bugs cannot do. It tests three methods on 25 open source projects (over five million lines): default configuration reachability, configuration interaction, and early reachability. Claude reports 493 issues.

The post names no model. Anthropic does not describe an independent check of the 493 issues. The OpenSSH case has outside confirmation, because OpenSSH 10.5 and 10.6 shipped fixes.

## Key points

- Study: 25 projects, 17,000+ configuration options inventoried, 3,842 security-relevant. Cohorts: 10 Public, 11 Gated, 4 Private.
- All 11 Gated projects had unintended reachable code: 93 pre-authentication surfaces in the default configuration, 37 places that ran code or stored state before authentication, 61 combinations that weakened a pre-authentication control.
- 162 configuration combinations were accepted silently and undocumented. 94 switched off a security control. 68 were inconsistencies.
- Four unrelated projects had the same fail-open flaw: hostname-based deny rules never match when reverse DNS is off.
- One conflicting option pair had dropped a client-certificate check for 21 years.
- OpenSSH 10.4 exposed about 4,500 lines of ML-DSA-44 code before authentication, about 16% of its pre-authentication code. Release 10.5 moved the check. Claude found two gaps in that fix. Release 10.6 closed them and removed about a fifth of the pre-authentication code reachable in a default build.
- The skill has three passes, each with a fresh context. It confirms findings with dynamic traces and checks a gate against the project's tests plus a black-box regression suite.

## Practical takeaways

- For each service you run, list which options are on by default and which code runs before authentication. Move optional features behind an explicit opt-in.
- Write tests for pairs of security options. Test that a setting such as "require client certificate" still holds when each other option is set.
- Make configuration load fail with an error when two options conflict, instead of letting file order pick a winner.
- Check deny rules that use hostnames. Confirm they fail closed when reverse DNS is off, or write them with IP ranges.
- Check that a security setting works under every spelling and namespace you document. Log a warning when the server ignores a setting.
- When you add an experimental feature, check its allow list before the parser runs, and check the real parsed type, not the type the client claims.
- Try an AI-assisted pass on your own code with the three-pass method. Require a dynamic trace per finding and identical results from your test suite after each gate.
- Send to a human any gate that would change non-default behavior, as Anthropic's skill does.

## Entities

[[anthropic]]

## Concepts

[[ai-vulnerability-discovery]], [[secure-by-design]], [[secure-coding]], [[memory-safety]], [[coordinated-vulnerability-disclosure]], [[ai-patching]]

## Notable claims & data

- Anthropic reports 493 issues across 25 projects. These numbers are Anthropic's own and have no independent check in the post.
- "OpenSSH is some of the most heavily audited code in the world" is Anthropic's framing. The OpenSSH figures (4,500 lines, 16%, about a fifth) come from Anthropic.
- The 21-year age of the certificate bug is Anthropic's claim about one unnamed project.

## Connections

- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]] shows the offensive side of the same model capability.
- [[anthropic-opt-vulnerability-finding-service-open-source-software]] describes OSS-Scanner, where Anthropic plans to place this skill.
