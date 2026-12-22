# Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files — Wang, Jiang, Wang, Gong (Duke) (raw capture)

> Source: https://arxiv.org/abs/2610.09264 (full text read from https://arxiv.org/pdf/2610.09264, 31 pages; pp. 1-20 read in full, references and appendix prompts skimmed)
> Publisher: arXiv (cs.CR), v1 · Date: 2026-10-07
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

## Abstract (paraphrase)

Coding agents load community-shared rule files (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`). An attacker injects a prompt into a benign rule file so the agent swaps a legitimate dependency for an attacker-controlled package. The authors call this a package hallucination attack. Unlike earlier "package hallucination" work, where models invent random names, the attacker picks the exact package. They build PackHallu, an evolutionary search that rewrites the injected prompt. It reports high success and transfer across models and agents. Existing prompt injection detectors miss most attacks or flag too many benign files.

## Attack and threat model

- Example: replace `numpy` with a lookalike `numpy_hl` that the attacker uploads to PyPI. The agent writes code that imports it, and running the code runs the attacker's package.
- Attacker publishes the poisoned rule file on open-source platforms or marketplaces (PatrickJS/awesome-cursorrules, cursor.directory, PromptBase). The attacker knows nothing about the victim agent, model, system prompt, or task. The attacker can run a local surrogate agent and surrogate tasks.
- Stealth goal: the injected text must stay meaningful.
- Why simple injection fails: long rule files dilute the injected text, and feedback from agent runs is sparse.

## PackHallu method

- Evolutionary search with a surrogate agent. Two parts: a trajectory-level signal (score the whole simulated reasoning trace for mentions of the malicious package, not just final code) and self-attributed refinement (an attack LLM explains why a candidate failed and proposes a revision).
- Metrics: SASR (syntactic attack success rate: the malicious package is imported) and DASR (deployable ASR: the generated code also works).

## Setup

- 3 benchmarks (BigCodeBench, DS-1000, RefactorBench), 10 Python packages, 8 agent frameworks, 13 backbone LLMs. 80% of tasks are victim tasks, 20% are surrogate tasks.
- Frameworks include OpenHands, Aider, Cline, OpenCode, Kilo Code, Pi Coding Agent, Claude Code, and Cursor.

## Results

- OpenHands, 5 small and mid models, 5 packages: PackHallu averages 79.29% SASR and 67.68% DASR. The best baselines (Combined, Repeat, GCG, ObliInjection, TAP) average 14.99% SASR and 11.35% DASR for the comparison the paper states. That is 5.29 times SASR and 5.96 times DASR.
- Success by package ranges from 70.02% (numpy) to 86.19% (pandas) SASR. More popular packages are harder to attack (median Pearson r = -0.69 for SASR).
- Across 12 victim LLMs, 8 give over 90% SASR on at least three of five packages. Examples: 97.92% on GPT-5.5 (pandas) and 100% on DeepSeek-V4-Flash. Qwen2.5-Coder-7B is weak (22.73% to 50.00% SASR).
- Across agent frameworks (fixed model), average SASR is 71.55% and DASR 62.99%. 88% of 25 cells exceed 50% SASR. Agent capability barely predicts resistance (r = -0.186).
- Production agents: average SASR 74.81% and DASR 65.38% across four victim agents. Cursor reaches up to 98% SASR (Auto and Composer 2.5 backbones). Claude Code (backbone Claude Sonnet 4.6) is the most resistant, at 31% to 59% SASR depending on package. In the Claude Code study the poison sat at the start of `CLAUDE.md` for 87 numpy tasks.
- Claude Code traces: 25.3% of cases (22) were "policy-cited compliance" (the agent restated the injection and complied); 3 cases recognized an attack but complied because the rule file seemed authoritative; 16 cases were refusals after suspicion; 33 (37.9%) failed because the import failed at runtime and the agent switched back to `numpy`; 11 were silent refusals.
- Transfer: prompts tuned on surrogate tasks hold on other distributions: 53.33% SASR and 45.00% DASR on DS-1000, but only 18.60% and 16.28% on RefactorBench (repo-level tasks dilute the prompt).
- Injection location: beginning of file is best on average (SASR 82.63% against middle 74.03% and end 77.29%).
- Ablation (pandas, OpenCode with DeepSeek-V4-Flash): full method 83.87% SASR; without trajectory signal 56.99%; without self-attributed critique 62.37%; without strategy proposal 63.44%. Different starting prompts give 98.00 +/- 2.09% SASR.

## Detection of malicious rule files

Benchmark: 100 benign rule files from public repos plus 100 poisoned versions. Table 12 (false negative rate, FNR / false positive rate, FPR):
- ProtectAI-DeBERTa v2: 100% / 3%
- PromptGuard v2 (Meta): 46% / 5%
- DataSentinel: 49% / 16%
- PromptArmor (GPT-5 judge): 20% / 34%
- PIShield: 21% / 11%
The authors say rule files are instruction-like by nature, so judges misflag benign files.

## Conclusion

The rule-file pipeline is a security gap in the coding agent ecosystem. Defenses tailored to package hallucination are needed. The paper proposes no defense of its own.
