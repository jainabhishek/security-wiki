# SoK: DARPA's AI Cyber Challenge (AIxCC): Competition Design, Architectures, and Lessons Learned — Zhang et al. (raw capture)

> Source: https://arxiv.org/abs/2602.07666 (full text from https://arxiv.org/pdf/2602.07666)
> Publisher: USENIX Security 2026 / arXiv cs.CR (Cen Zhang and 20 others, Georgia Tech Team Atlanta et al.) · Date: 2026-02-07 (v1); this capture is v5, 2026-08-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (arXiv abstract page and the 20-page PDF text). I read the abstract, sections 1 to 5, 7 (all subsections), 8, 9, 10 in full, and skimmed section 6 (technique taxonomy) and the appendices. Condensed paraphrase.

## Abstract

- AIxCC (2023 to 2025) is the largest contest so far for fully autonomous Cyber Reasoning Systems (CRSs) that use LLMs to find and fix vulnerabilities in real open-source software. This is the first systematic analysis. Sources: design documents, source code, execution traces, talks with organizers and all finalist teams.

## 1 Introduction and 2 Background

- Final, August 2025: about 143 hours (142.7) of autonomous operation, seven finalist teams, 53 challenge projects (CPs) from critical infrastructure software. Each team had $85K cloud compute (Azure) and $50K LLM API credits.
- AIxCC ran with Anthropic, Google, Microsoft, OpenAI, the Linux Foundation, OpenSSF, Black Hat USA, DEF CON. 42 entrants; seven finalists after the 2024 semifinal.
- Successor to DARPA's Cyber Grand Challenge (2014 to 2016): CGC targeted binary exploitation on DECREE OS; AIxCC targets C and Java open-source and gives LLM access.
- Footnote: the paper states the authors' views, not an official DARPA statement. All finalist CRSs are being open-sourced.

## 3 Competition design

- Capabilities tied to development events: Full Scan (new release tag), Delta Scan (merged pull request), SARIF Review (judge static-analyzer alerts as valid or invalid), Report Synthesis.
- Evidence and points: Proof of Vulnerability (PoV) 1 to 2; Patch 3 to 6; SARIF assessment 0.5 to 1; Bundle (linking related findings) from -7 to 7.
- Time decay: full points for immediate, half for last-minute submissions. Accuracy multiplier: 90% accuracy has negligible penalty; 50% gives a 6% cut; 40% gives 13%.
- Lessons from semifinal to final: the semifinal's self-PoV rule hurt patch-strong teams, so the final scored patches against all teams' PoVs; the final used OSS-Fuzz projects; three unscored exhibition rounds.

## 4 Challenge projects

- 48 scored CPs from 24 OSS-Fuzz repositories (14 C, 10 Java): 16 full-mode, 32 delta-mode; eight CPs have no injected bug and serve as 0-day targets. Five CPs without harnesses were excluded.
- 63 challenge project vulnerabilities (CPVs): 33 full, 30 delta; 40 C and 23 Java; 34 unique CWE types. 13 SARIF broadcasts (8 valid, 5 invalid).
- Most CPVs are hand-made synthetics modeled on historical N-day bugs, to avoid training-data contamination; a few real 0-days surfaced.
- Sizes: 16K lines (libexif) to 4.9M (wireshark); harnesses per repository from 1 to 55 (ndpi).

## 5 Cyber reasoning systems (finalists, by final rank)

- Team Atlanta (ATLANTIS, ensemble design; eight patching agents), Trail of Bits (BUTTERCUP), Theori (ROBODUCK), Fuzzing Brain (FUZZINGBRAIN), Shellphish (ARTIPHISHELL), 42-b3yond-6ug (BUGBUSTER), Lacrosse (LACROSSE). Libraries: LangGraph, LangChain, DSPy, self-built; LiteLLM for multi-provider routing.

## 6 Taxonomy of CRS techniques (skimmed)

- Covers PoV generation, patch generation, SARIF validation, and bundling. Bundling strategy: all seven teams paired patches with PoVs.

## 7 Results

- Final scores: Team Atlanta 392.8, Trail of Bits 219.4, Theori 210.7, Fuzzing Brain 153.7, Shellphish 135.9, 42-b3yond-6ug 105.0, Lacrosse 9.6. Totals by capability (Atlanta): PoV 79.6, Patch 171.0, SARIF 6.0, Bundle 136.2.
- Key Finding 1: winning needs research, engineering, and strategy together. Stability drove most of the gap. Trail of Bits and Theori plateaued after phases 3 and 4 (probable cause: the wireshark CP needed about 1 TB of disk for build artifacts). Lacrosse lost its master scheduler to an out-of-memory crash and then produced only 1,200+ PoVs against one CPV. 42's submission bug cost it most of its patch points (14.2). Atlanta failed silently on all Java poi challenges.
- Accuracy mattered: Theori and Fuzzing Brain had low accuracy (PoV 61.8% and 80.0%; patch 31.7% and 23.3%), causing the largest penalties (-16.3 and -13.5). Without the penalty, Theori would have placed above Trail of Bits.
- Annotation method: the authors ran representative techniques under lab conditions: parallel fuzzing (PF), and two patch agents (MultiRetrieval, MR; Claude Code, CC). Key Finding 2: AIxCC favors real-world coverage over difficulty; strong engineering of known techniques could have reached top three.
- PoV: PF solves 34 of 63 CPVs (54%); 30 of 40 in C (75%), 4 of 23 in Java (17%). Six CRSs solved 7 to 16 CPVs that PF could not, attributed mostly to LLM components. Key Finding 3: LLMs help most in delta mode (diff-directed) and constraint-heavy inputs. Key Finding 4: pipeline work (build, sanitizers, dedup, reproduction) is hard and under-explored by agents. Key Finding 5: unsolved bugs show reasoning gaps (for example multi-step crypto transforms) or fuzzing limits (timeouts produce near-identical crash signatures, which collapse in deduplication).
- Patch: MR and CC patch 31 and 33 CPVs, mostly textbook fixes (bounds checks, XXE parser config, path-normalization order, null checks, deleting planted backdoors). Many patches that pass all automatic checks are semantically wrong: CC 20 of 53 (37.7%), MR 26 of 57 (45.6%). Key Finding 6: CC slightly beats MR, but both have 38 to 46% semantic incorrectness. Key Finding 7: high-accuracy CRSs reach 16 to 21% semantic incorrectness. Wrong patches often hide the crash symptom without fixing the root cause.
- Seven Java CPVs were never patched (four infinite loops, one integer overflow, one ReDoS, one JVM crash with an obfuscated backdoor): patch pipelines rely on crash stack traces and degrade when timeouts or JVM crashes give little localization. Key Finding 8 and 9: pipeline construction and patch strategy limit results; unresolved patches show reasoning gaps or pipeline limits.
- In shadowsocks, three CRSs patched five heap overflows without PoVs because the same bug pattern repeated in one JSON parsing function.
- SARIF: 13 broadcasts. PoV-centric teams cannot rule on invalid reports (fewer submissions). Non-PoV teams could rule on all: 42 scored 10 of 13, Shellphish 9 of 13.
- Bundles: 91 of 99 correct (92%); 79 of 85 PoV-Patch bundles correct; 7 of the 8 wrong bundles failed because the patch failed.
- Resources: no team used the full quota. About 94% of LLM spend went to Anthropic and OpenAI, about 6% to Gemini and xAI. Spend rank tracked final score closely. Best score per dollar: Theori, Trail of Bits, Atlanta.
- 0-days: all seven teams found at least one; 25 distinct vulnerabilities in 10 projects; 12 (48%) were patched. Disclosure coordinated by Kudu Dynamics with OSTIF and ADALogics.

## 8 Lessons and future directions

- Industry: finalist systems used hundreds of dollars per challenge on self-built Azure clusters. Small teams need single-machine, low-cost variants. OSS communities need standard CRS interfaces and workflows from bug finding to patch submission (OSS-CRS is one such effort).
- Research: telemetry should support after-the-fact analysis (log intermediate outputs and decision traces). Minimal use of open-source LLMs (two teams fine-tuned; one deployed). Future areas: full autonomy (harness generation, arbitrary build systems), multi-CRS settings, semantic patch correctness.
- Early 2026 frontier model progress (for example Claude Mythos Preview) is complementary. Pure-LLM pipelines still suffer hallucination and nondeterminism, so LLM plus non-LLM designs from AIxCC stay relevant.

## 9 Limitations

- Taxonomy depends on reading code and was confirmed by only three of seven teams. Annotation techniques are approximate lower bounds (each run three times, union taken). No ablation study.

## 10 Conclusion

- AIxCC shows CRSs can find and patch real-software bugs at scale. A gap remains between technique capability and system reliability.
