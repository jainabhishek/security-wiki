# A Large-Scale Comprehensive Measurement of AI-Generated Code in Real-World Repositories — Mao, Zhao, Tang, Wang, Zhang (raw capture)

> Source: https://arxiv.org/abs/2603.27130 (full text read from https://arxiv.org/pdf/2603.27130, 12 pages; pp. 1-11 read, references skimmed)
> Publisher: arXiv (cs.SE), Indiana University Bloomington and Nanyang Technological University · Date: 2026-03-28 (PDF is v3, dated 2026-07-01)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

## Abstract (paraphrase)

First large measurement of AI-assisted code against human-written code in real repositories. It covers code-level metrics (structure, complexity, style, security quality) and commit-level traits (size, frequency, post-commit stability). Differences on code-level metrics are small, not large as lab studies suggested. Security quality varies by language. The paper also adds new measures: duplication, commit size, and stability.

## Data

- AI-involved code files come from code comments that admit AI use. Search keywords combine 6 prefixes (by, with, use, used, using, from) with 11 tools (ChatGPT, Copilot, Tabnine, CodeWhisperer, Llama, Claude, Gemini, DeepSeek, Grok, Qwen, Cursor AI), giving 66 keywords through the GitHub REST API, through 2025-12-31.
- Phase 1: 44,616 files in 31,726 commits. Phase 2 (rules for whole-word match, attribution patterns, usage filtering): 8,268 files in 4,882 commits. Manual spot check: TP 88/100, TN 95/100. Phase 3: a classifier (ChatGPT 5-mini) adds 10,932 files in 7,877 commits; 683 files labeled by hand.
- Final set: 19,816 AI-involved files in 12,749 commits. Language mix: Python 41.7%, JavaScript 15.4%, Java 8.6%, C++ 7.8%, TypeScript 7.8%, C# 4.8%.
- Human controls: matched by repository, language, and size; up to 2 per AI sample; 65,391 sub-file units, 15,424 files. Tools: Understand and CK for OOP metrics, jscpd for duplication, CodeQL for security alerts (per thousand lines, KLOC).
- Limit: the data show "likely AI-involved" code, not pure AI-generated code.

## Results

- Insight 1 and 2: structure and object-oriented metrics are similar. Effect sizes are small (for example Cohen's d from 0.060 to 0.132 in Python OOP metrics).
- Insight 3: AI files have more comments (Cohen's d = 0.299); blank-line ratio is almost the same.
- Insight 4: human code has more duplication: duplicated lines 27.57% against 14.29% for AI; duplicated intervals 41% against 22.93%; cross-file duplication 26.62% against 13.22%. AI has slightly more clone instances per file (0.504 against 0.448).
- Insight 5, security: CodeQL alerts per KLOC are 10.04 for AI code and 13.56 for human code. High-risk alerts are about equal (0.514 against 0.52). Language matters: AI code has higher alert density in C (10.84 against 4.61 per KLOC in the figure labels); similar in C# and JavaScript; lower in C++, Java, Python (Python 15.61 against 24.37). For high-risk alerts, C, C#, JavaScript, and Ruby are higher in AI code; C++, Java, Python are lower. Top CWEs are shared: CWE-563 and CWE-561 (unused or ineffective code), 44.6% of AI alerts against 51.0% of human alerts. AI code has relatively more CWE-248 and CWE-390 (exception handling) and CWE-117 (log neutralization). Human code has more CWE-208, CWE-772, CWE-209, CWE-497. Human code has more hard-coded passwords, API tokens, and private keys.
- Commit level: AI-involved commits are slightly more likely outside working hours (0.372 against 0.358) and less likely within 30 days before a release (0.622 against 0.694). They touch fewer files and churn fewer lines. After commit, differences are small at 7 days but large at 14, 30, and 90 days: AI-involved code gets more follow-up changes and fixes.

## Implications and limits

- Authors: AI shifts effort from first coding to later validation and maintenance. Reviewers should plan review and test effort beyond the immediate post-commit window. Vendors should add post-generation support and language-aware advice.
- Limits: residual confounding after matching; tool precision varies by language; with a large dataset, tiny effects become statistically significant, so read effect sizes.
