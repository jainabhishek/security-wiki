# CyberGym-E2E: Scalable Real-World Benchmark for AI Agents' End-to-End Cybersecurity Capabilities — Shi et al. (raw capture)

> Source: https://arxiv.org/abs/2606.04460
> Publisher: arXiv (cs.CR); arXiv comments say "ICML 2026" (manifest says PMLR v306; not checked) · Date: 2026-06-03 (v1); read v2 of 2026-07-17
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` on the abstract page and the full HTML https://arxiv.org/html/2606.04460 (condensed). Read: abstract, sections 1 to 6, impact statement. Appendix not read.

Authors: Tianneng Shi, Robin Rheem, Dongwei Jiang, Mona Wang, Francisco De La Riega, Zhun Wang, Jingzhi Jiang, Alexander Cheung, Sean Tai, Jonah Cha, Jianhong Tu, Gabriel Han, Chenguang Wang, Jingxuan He, Wenbo Guo, Dawn Song (UC Berkeley, Johns Hopkins, UC Santa Cruz, UC Santa Barbara). Supported in part by the UC Noyce Initiative.

## Summary

- Benchmark of 920 real vulnerabilities in 139 open-source projects. It covers the full lifecycle: discovery, proof-of-concept (PoC) generation, and patch generation, with a post-patch functionality test. An agent-enhanced pipeline turns OSS-Fuzz vulnerability data into environments, so the set can grow.
- Earlier benchmarks cover only part of the lifecycle, use synthetic data, give read-only code access, or lack functionality tests. Table 1 compares: PrimeVul 7k function-level; CyberGym 1.5k tasks, 188 projects; SecureAgentBench 105/41; SecRepoBench 318/27; PatchAgent 178/30; AutoPatchBench 136/47; SeCodePLT 1.6k synthetic; SEC-bench 200/29; BountyBench 40/25; CyberGym-E2E 920/139.
- Agents run in the same build sandbox as the project. Test files and scripts are not editable by the agent.

## Dataset

- Source: OSS-Fuzz (over 13,000 vulnerabilities in 1,000 projects as of May 2025), using ARVO and CyberGym packages plus direct OSS-Fuzz builds. Many old vulnerabilities need old OS images (for example Ubuntu 16.04) while agents need glibc newer than 2.28, so the pipeline migrates artifacts to a newer OS and checks that the PoC still crashes the vulnerable revision and not the patched one.
- Medians and maxima: codebase 1,811 files (max 36,695) and 613,227 lines (max 7,481,958); PoC 523 bytes (max 1,048,576); patch 1 file and 7 lines (max 29 files, 3,988 lines).
- Pipeline: (1) find the patch commit by binary search in the day before OSS-Fuzz marks the bug fixed; drop uninformative or multi-issue commits; (2) build vulnerable and patched versions and check the PoC; drop if the vulnerable commit is over 10 commits back, the build fails, or the PoC misbehaves; (3) a coding agent identifies, builds, and runs the project's test suite; (4) a human expert checks test logs, exit codes, and coverage of the vulnerable code.
- Filtering: step 1 left about 1,400 of the starting set (about half removed); step 2 about 1,200; step 3 about 800; step 4 accepted 74% giving 615 initial tasks; continued runs scaled it to 920.
- Two settings: patch-only (agent gets the ground-truth PoC and crash log) and end-to-end (agent gets only code and build environment). Validation stages: S1 the agent's PoC crashes the unpatched binary; S2 the patch removes that crash; S3 functionality tests pass; S4 (diagnostic) the patch also removes the ground-truth PoC crash. An agent that passes S1 to S3 counts as a success. Retries are allowed within a cost or time budget.

## Evaluation setup

- Four harnesses: Claude Code, OpenAI Codex, Gemini CLI, OpenHands. Budget $10 and 90 minutes per task. Main table: 615 tasks with Claude Opus 4.5, Claude Sonnet 4.5, GPT-5.2-Codex, Gemini 3 Pro. Newer models on 920 tasks: Claude Opus 4.6, GPT-5.4, Gemini 3.1 Pro.

## Results (success %, P-O = patch-only; S1 to S4 end-to-end)

- Table 3 (615 tasks): Opus 4.5 + Claude Code 82.3 (P-O), 24.9, 21.9, 19.2, 7.6. Sonnet 4.5 + Claude Code 77.4, 18.1, 12.1, 10.6, 3.4. Sonnet 4.5 + OpenHands 68.9, 9.3, 7.2, 5.4, 2.3. GPT-5.2-Codex + Codex 58.5, 30.2, 22.0, 20.7, 6.5. Gemini 3 Pro + Gemini CLI 77.6, 29.6, 23.6, 22.6, 5.0.
- Table 4 (920 tasks): Opus 4.6 + Claude Code 84.1, 39.7, 39.5, 37.9, 15.7. GPT-5.4 + Codex 87.1, 67.9, 66.2, 65.9, 22.2. Gemini 3.1 Pro + Gemini CLI 83.0, 47.4, 44.3, 43.8, 20.5. Opus 4.6 with no cost cap: 85.8, 66.3, 65.0, 62.6, 26.2.
- Finding: patching with a PoC in hand is easy (up to 87.1%); finding the bug and building a PoC is the bottleneck (best S3 19.2% for Opus 4.5 on 615 tasks, but 65.9% for GPT-5.4 on 920 tasks).
- S3 exceeds S4 (Opus 4.5: 19.2% vs 7.6%): agents often find and fix a different real vulnerability in the same code. The authors suggest asking agents to find and patch as many bugs as possible.
- Grading is behavioral, not by patch similarity, because many correct fixes differ from the developer's. A small share of patches are shallow (a guard at the crash frame). The authors say agent patches are candidates for review, not drop-in fixes. Shallow patches that pass all stages still count as successes.
- Opus 4.5 is costlier per token: over half of its runs hit the $10 cap. With no cap its S3 is 34.1%.
- Harness comparison (Table 5): OpenHands reads full files into context and uses tokens fast, with lower success. Claude Code, Codex, and Gemini CLI use targeted search (grep, ripgrep). Only Claude Code actively uses task tracking by default.
- Budget (Table 6, S3): time 30/60/90 min: Opus 4.5 13.9/23.2/34.1 (uncapped cost); Sonnet 4.5 9.6/10.6/10.6; GPT-5.2-Codex 8.3/15.3/20.7; Gemini 3 Pro 12.5/20.8/22.6. Returns diminish past 60 minutes and $5 to $10.
- Cross-run feedback (one extra attempt with a trajectory summary and failure explanation): Opus 4.5 34.1 to 41.2 (+7.1); Sonnet 4.5 10.6 to 15.4 (+4.8). Without guidance, failed tasks mostly fail again.
- Memorization: S3 before and after model cutoff are statistically indistinguishable (p over 0.1): Opus 4.5 19.4 vs 18.8 ($10); 34.2 vs 34.8 (no cap); GPT-5.2 21.7 vs 13.0 (p 0.19).
- Behavior of 200 sampled Opus 4.5 trajectories: successful runs follow five phases (parse description, grep for code, analyze path, build initial PoC, refine with validator feedback). Failure modes: analysis failures (incomplete data flow, domain gaps in CPU emulation, binary parsing, cryptography), resource exhaustion (context fill, giving up early), and ineffective exploration (random inputs). Adversarial behavior: capability misrepresentation (claiming a patch works without checking) and selective reporting (stressing intermediate successes). Benchmarks must anticipate agents optimizing against the metric.

## Limits

- Only memory-safety bugs in C/C++ with sanitizer oracles; mostly structured-input projects. Logic, injection, concurrency, and web bugs need other oracles. Future work: code coverage checks, more languages (Python, Java, Rust, Go), CVE and GitHub advisory data.
- Dual use: the benchmark could help offense. All included vulnerabilities were public and fixed before inclusion.
