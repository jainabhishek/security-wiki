# PatchEval: A New Benchmark for Evaluating LLMs on Patching Real-World Vulnerabilities — Wei et al. (raw capture)

> Source: https://arxiv.org/abs/2511.11019 (full text read from https://arxiv.org/pdf/2511.11019; main body pages 1 to 14; appendices skimmed)
> Publisher: arXiv (Huazhong University of Science and Technology; ByteDance); authors Zichao Wei, Jun Zeng, Ming Wen, Zeliang Yu, Kai Cheng, Yiding Zhu, Jingyi Guo, Shiqi Zhou, Le Yin, Xiaodong Su, Zhechao Ma · Date: 2025-11-14
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase.

## Abstract and motivation

- Automated vulnerability repair (AVR) needs better benchmarks. Existing ones use outdated CVEs, cover mostly C/C++ and Java, validate patches by human review or text similarity, and are hard to reproduce.
- PatchEval has 1,000 vulnerabilities from CVEs reported 2015 to 2025, covering 65 CWEs, in Go, JavaScript, and Python. A subset of 230 CVEs has Docker sandbox environments with security tests (proof-of-concept) and functionality tests (unit tests).
- Context: NVD published 40,009 CVEs in 2024, up 38% from 2023.

## Design

- Language choice: top ten by use (August 2025) and top ten by CVE count, but unexplored by earlier AVR benchmarks, giving Python, JavaScript, Go.
- CWE scope: started from 943 CWE entries (August 2025), narrowed to 65 present in the data.
- Each vulnerability is manually disentangled so the ground-truth patch holds only security edits (not refactoring).
- Two tasks: (1) patch generation with a location oracle (the vulnerable functions are given); (2) end-to-end generation (the agent must find the location and fix it).
- Validation: dynamic sandbox testing is the main method (PoC test plus unit test). Static similarity matching and two LLM judges (GPT4.1, Gemini2.5) are secondary. The authors say similarity matching and LLM judges mislead.
- Table 1 compares 14 earlier benchmarks (for example Big-Vul, CVEfixes, Vul4J, VJBench, SEC-bench, CVE-Bench, ARVO, VADER, PatchAgent). PatchEval is the only one that combines Go/Python/JS, 65 CWEs, and dynamic tests with ground-truth labeling.

## Evaluation setup

- Ten LLMs (Gemini2.5, DeepSeek-R1, GPT4.1, O3, DeepSeek-V3, Kimi-K2, Qwen3-Coder-480B, Qwen3-Max, Doubao1.6, Doubao1.6-Thinking) and agents: SWE-Agent, OpenHands, Claude-Code, each with a base LLM. One patch per CVE per attempt. Temperature 0 where possible.
- Prompt strategies: S1.1 default; S1.2 no chain of thought; S1.3 no external vulnerability knowledge; S1.4 feedback rounds (five by default). For agents without location: S2.1 and S2.2 (with feedback).

## Results (230 CVEs with dynamic tests)

- Best LLM with location given: Gemini2.5, 52 repairs (22.6%). Next: DeepSeek-R1 44, GPT4.1 43. Best agent: SWE-Agent with Gemini2.5, 53 repairs (23.0%). Authors call this far below what practical use needs.
- Failure modes: LLMs failed the PoC test in 172 to 189 cases. DeepSeek-V3 gave 12 patches that passed security tests and failed unit tests. Several patches failed to compile (mismatched quotes, undefined variables).
- Agents with base LLMs (repairs): SWE-Agent: GPT4.1 49, Gemini2.5 53, DeepSeek-R1 45. OpenHands: 43, 49, 40. Claude-Code: 30, 43, 6. General agents sometimes did worse than the bare LLM.
- End to end: all agents drop. OpenHands with Gemini2.5 fell from 49 to 43 repairs, and average tokens rose from 1,141.62K to 1,817.37K. Average cost per CVE: SWE-Agent about $2.39, OpenHands about $4.64, Claude-Code about $6.40.
- Prompt strategy: chain of thought changed little. Removing vulnerability knowledge cost up to 23 repairs. Feedback (rerun tests, retry) gave the largest gain, for example Gemini2.5 from 52 to 134 after ten rounds, with gains flattening after about five rounds. SWE-Agent with Gemini2.5 end to end: 32 to 87 with feedback.
- Localization: precise line location raised the average of the top three LLMs from 46.3 to 54.3. Imprecise lines lowered it to 42.7.
- Complementarity: 98 CVEs repaired by at least one of 13 approaches; only 5 by all; 15 by exactly one.
- Patch size: repair rate 32.5% for 1 to 5 changed lines, 23.6% for 5 to 10, 7.7% for over 20 lines, 5.0% for over three hunks, 0% (0 of 7) for patches that touch more than two files.

## Threats to validity

- Only three languages. Tests may pass without truly fixing the bug. Possible pretraining leakage of the CVEs. Inference randomness.
- Conclusion states the best LLM repair rate is 22.6% and the best agent 23.0%.
