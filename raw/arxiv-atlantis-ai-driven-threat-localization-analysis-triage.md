# ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System — Team Atlanta (raw capture)

> Source: https://arxiv.org/abs/2509.14589 (text read from https://arxiv.org/pdf/2509.14589, 151 pages, v1)
> Publisher: arXiv (cs.CR); Team Atlanta: Georgia Institute of Technology, Samsung Research, KAIST, POSTECH (first authors Taesoo Kim, HyungSeok Han, Soyeon Park, Dae R. Jeong, and more than 40 others) · Date: 2025-09-18 (report version 1.0 dated 2025-09-17)
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Pages read in full: 1 to 14 (introduction, competition rules, budgets, scores, architecture), the patching agent pages (about 100 to 105), the case studies and conclusion (about 139 to 146). Module chapters 4 to 9 (C, Java, Multilang, Patch, SARIF), the benchmark chapter 10, and the references were skimmed from the table of contents. Condensed paraphrase.

## 1. Introduction

- DARPA AIxCC (with ARPA-H) ran 2023 to 2025 with $29.5 million in prizes. Anthropic, Google, and OpenAI were partners. The goal: autonomous cyber reasoning systems (CRSs) that find and patch vulnerabilities.
- Team Atlanta won the final at DEF CON 33 (August 2025). It began as one of 42 entrants and one of seven finalist teams.
- ATLANTIS combines symbolic execution, directed fuzzing, static analysis, and deep use of LLMs. The code is open source.

## 2. Competition overview

- Targets come from OSS-Fuzz: fuzzing harnesses, sanitizer builds (ASan, MSan, UBSan; Jazzer for Java), and real packages. Each challenge project (CP) has injected vulnerabilities (CPVs), in C/C++ and Java.
- Modes: full (find bugs anywhere reachable from the harness; unintended 0-days score too) and delta (find bugs introduced by a diff). Some challenges have no harness.
- Tasks: find a proof of vulnerability (PoV, a crashing input); write a patch as a unified diff that keeps function (no edits to harnesses or tests); assess SARIF static-analysis reports as correct or incorrect; bundle PoV, patch, and SARIF assessment.
- Score: `ChallengeScore = AM x (VDS + PRS + SAS + BDL)`. AM is an accuracy multiplier, so false submissions cut the score. Penalties apply for wrong patches and for several patches for one root cause.
- Budgets: $100,000 Azure for development; $50,000 LLM credits each from Anthropic, Google, and OpenAI. Final round per team: $50,000 LLM and $85,000 Azure.
- Team Atlanta LLM budget split (final round, Table 2): Multilang $18,563 (37.1%), ATLANTIS-C $9,281, Java $9,281, Patch $12,375 (24.8%), SARIF $500. By provider: OpenAI $20,052, Anthropic $21,933, Gemini $7,940, Grok $75.

### Final results (Table 4)

| Rank | Team | Score | Accuracy | Vulnerabilities found |
|---|---|---|---|---|
| 1 | Team Atlanta | 392.76 | 91.27% | 43 of 70 |
| 2 | Trail of Bits | 219.35 | 89.33% | 28 of 70 |
| 3 | Theori | 210.68 | 44.44% | 34 of 70 |
| 4 | All You Need IS A Fuzzing Brain | 153.7 | 53.77% | 28 of 70 |
| 5 | Shellphish | 135.89 | 94.83% | 28 of 70 |
| 6 | 42-b3yond-6ug | 105.03 | 89.23% | 41 of 70 |
| 7 | Lacrosse | 9.59 | 42.86% | 1 of 70 |

- 55 challenge projects from 28 repositories. Resource use (Table 5): Team Atlanta spent $103.3K (Azure $73.9K, LLM $29.4K), 696.5K queries, 4.09B input tokens, 641.6M output tokens. Trail of Bits used 12.83B input tokens with cheaper models (Claude Sonnet 4, GPT-4.1 mini, GPT-4.1). Team Atlanta used stronger models (o4-mini, GPT-4o, o3) and thinks verbose outputs helped.

## 3. System design

- ATLANTIS runs on Azure Kubernetes (Terraform). Two node tiers: CRS-level (web server, log collector, LiteLLM proxy) and CP-level (one CP-MANAGER per challenge).
- CP-MANAGER builds the CP, splits LLM and Azure budget (25% to Patch, 37.5% each to Multilang and C or Java; $500 fixed for SARIF), checks each PoV in an organizer-identical environment, de-duplicates PoVs by stack trace (not text similarity), limits patch requests to 10 per fuzzer-sanitizer pair, and bundles PoV, patch, and SARIF assessment.
- Per-module LiteLLM API keys enforce budgets. Only ATLANTIS-Patch used a custom fine-tuned LLM.
- PoV checker return codes: sanitizer crash 1 or 77, timeout 70, out of memory 71. In delta mode the PoV must not crash the base version.

### Results by module (Table 6, from partial organizer logs)

- 1,003 PoVs generated, 118 passed verification. 47 patches, 41 passed (87.2%). 8 of 10 valid SARIF reports assessed right. 42 of 47 bundles succeeded (89.4%). PoVs across 62 harnesses, 54 with unique results.
- Share of unique verified results: ATLANTIS-Multilang 64.4% (C) plus 6.8% (Java), ATLANTIS-C 15.3%, ATLANTIS-Java 12.7%. Log truncation means these differ from official scores.

## Modules (skimmed)

- ATLANTIS-C: multi-fuzzer ensemble (LibAFL, AFL++, libFuzzer), DEEPGENERATOR (LLM seed agents), LLM-augmented mutator, BULLSEYE directed fuzzer.
- ATLANTIS-Java: sinkpoint-aware fuzzing with a LibAFL-based Jazzer, CodeQL sink detection, ExpKit, concolic execution.
- ATLANTIS-Multilang: UniAFL, hybrid fuzzing, Testlang input generation, LLM agents (call graph, bug candidate detection, blob generation).
- ATLANTIS-Patch agents: MULTIRETRIEVAL (state machine: EVALUATE, ANALYZE_ISSUE, RETRIEVE; up to 10 evaluations; DockerEvaluator states PLAUSIBLE, UNCOMPILABLE, VULNERABLE; AST, regex, and file retrieval) and PRISM (a multi-agent team design with analysis, patch, and evaluation teams, built because MULTIRETRIEVAL sometimes ran out of context).

## Case studies (section 11, unintended 0-days found in competition)

- SQLite3 FTS5 trigram tokenizer: an option with no value reads past the argument array and dereferences NULL. The patch adds a check on `i+1 < nArg`. Patch took about 15 minutes.
- SQLite3 LSM1: use-after-free from a stale `pCur->zData` cache when `bUnique` is set. The fix moves the reset outside the conditional.
- Apache Commons Compress `LZWInputStream`: crafted ZIP creates a 2-cycle in the prefix table, loops until a negative index write.
- SQLite3 LSM1 SIGBUS from the same file opened through two path spellings.
- Authors say their team was the only one to find the first SQLite3 bug.

## 12. Conclusion

- Team Atlanta began as "AI skeptics" and says it now advocates LLMs for hard traditional security tasks. It reports that most tasks once thought impossible are now feasible, and OpenAI has started working with the team.
- Code and benchmarks are published at github.com/Team-Atlanta and team-atlanta.github.io.
