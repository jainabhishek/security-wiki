---
title: DARPA
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-22
tags: [government, aixcc, formal-methods, provers]
---

# DARPA

> The US Defense Advanced Research Projects Agency. It ran the AI Cyber Challenge (AIxCC) and funds the PROVERS program for proofs of code.

## Overview

DARPA ran AIxCC, a contest for AI systems that find and patch bugs in open-source code ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]). It also runs PROVERS, a program that aims to make formal methods usable by ordinary developers ([[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]]). DARPA's own results page is government guidance. Independent analysis comes from a peer-reviewed survey of the contest ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).

## Key facts

- AIxCC final prizes: Team Atlanta $4 million, Trail of Bits $3 million, Theori $1.5 million ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).
- Final round: teams found 54 of 63 synthetic vulnerabilities (86%) and patched 43. DARPA gives a patch rate of 68% of the bugs found, but 43 of 54 is about 80%, and 43 of all 63 is 68%. DARPA corrected the count from 70 to 63 ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).
- The 2024 semifinal rates were 37% found and 25% patched ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).
- Teams also found 18 real vulnerabilities and wrote 11 patches for real bugs. DARPA reports an average cost of about $152 per task ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).
- Anthropic, Google, and OpenAI each gave $350,000 in LLM credits ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]).
- A plain parallel-fuzzing baseline solves 54% of the 63 vulnerabilities (75% in C, 17% in Java) ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
- 38 to 46% of patches from two baseline agents pass automatic checks but are semantically wrong ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
- One tool from the contest runs outside it: OSS-CRS ported one system to OSS-Fuzz projects and reported 10 findings, 3 fixed upstream ([[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]).
- PROVERS: a 42-month program in three phases. It covers proof engineering, platform development, a red team, and an FFRDC for evaluation ([[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]]).
- The predecessor program PEARLS showed that AI can help generate and maintain proofs, per DARPA, with no numbers given ([[darpa-show-us-proof-formal-methods-can-be]]).

## Relationships

- Concepts: [[ai-vulnerability-discovery]], [[fuzzing]], [[ai-assisted-formal-verification]], [[formal-verification]], [[ai-security-benchmarks]].
- Partners and sponsors: [[anthropic]], [[google]], [[openai]], [[microsoft]], [[openssf]].
- Verified-code context: [[sel4]], [[openssf]].

## Appears in

- [[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]
- [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]]
- [[darpa-show-us-proof-formal-methods-can-be]]
- [[sel4-microkernel-whitepaper]]

## Contradictions / open questions

- Contest size: DARPA lists $4M, $3M, and $1.5M for the top three prizes ([[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]], 2025-08-08). Microsoft calls the contest a "$29.5 million challenge" ([[microsoft-defense-ai-speed-microsoft-s-new-multi]], 2026-05-12). The pages do not explain the gap. A capture report also noted a "$6 million" figure for Team Atlanta in [[microsoft-3-lessons-frontier-ai-vulnerability-research]]. The raw file has no such figure.
- Patch quality: DARPA reports a patch rate of 68%, which matches 43 of all 63 bugs. The survey reports that many patches that pass checks are wrong ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], 2026-02-07).
