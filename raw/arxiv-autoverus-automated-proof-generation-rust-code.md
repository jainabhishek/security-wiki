# AutoVerus: Automated Proof Generation for Rust Code — Yang et al. (raw capture)

> Source: https://arxiv.org/abs/2409.13082 (full text read from https://arxiv.org/html/2409.13082v3)
> Publisher: ACM OOPSLA 2025 / arXiv (Microsoft Research and universities) · Date: 2024-09-19 (arXiv v1); v3 2025-08-22
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and arXiv HTML v3. Read: abstract, sections 1, 6, 7.1, 7.2, 7.4.3, 8, 10; skimmed 2-5 and 9 (condensed paraphrase).

## What it is

- AutoVerus uses a network of LLM agents to write Verus proof annotations (loop invariants, asserts, lemma functions) for Rust code that already has a Verus spec. Unit of work: one Rust function.
- Design rules: no training data (it uses existing LLMs, default GPT-4o 2024-05-13); put human-expert proof strategies into agent instructions; use high temperature (1.0) and multiple outputs per call; filter, rank, and merge candidates with Verus and Lynette (an AST-level tool the authors built on the Verus parser).
- Filters block "cheating": editing the spec, editing the Rust code under proof, or adding `assume(...)`.

## Three phases

1. Preliminary generation: one agent writes loop invariants (5 outputs per call).
2. Refinement: agents each fix one common omission or mistake in invariants.
3. Debugging: guided by Verus errors, about 10 repair agents, one per error type (post-condition not satisfied, loop invariant not satisfied before the loop, arithmetic overflow, assertion failure, and others). They also add asserts and lemma functions.

## Benchmark: Verus-Bench

- 150 proof tasks: CloverBench 11, Diffy 38, MBPP 78, Misc 23. 2,849 executable lines, 1,252 spec lines.
- Tasks translated from Dafny and C benchmarks. Trivial tasks (Verus proves with no annotation) were removed: 88 rejected. The team that built MBPP and CloverBench tasks did not design AutoVerus.

## Results

- AutoVerus proves 137 of 150 tasks (91.3 percent) with at most 3 tries. Per-source: CloverBench 11/11, Diffy 38/38, MBPP 68/78, Misc 20/23. By phase: phase 1 78, phase 2 22, phase 3 37 tasks. 122 tasks pass on the first attempt.
- Baseline (GPT-4o called repeatedly, 10 minutes per task, same temperature, a summary prompt, and four answer proofs as examples) proves 67 of 150 (44.7 percent).
- Efficiency: 22 seconds or 2 LLM calls per task proves 67 tasks; the baseline needs 458 seconds or 59 calls. With 30 seconds, AutoVerus proves 81 tasks; the baseline fewer than 40.
- Cost: average 8.8 LLM calls per proved task; 3M input and 1.5M output tokens; about $37 for the whole suite at $5 and $15 per million tokens.
- Other models on a 30-task sample (baseline GPT-4o: 14): GPT-4o 26, GPT-4-turbo 26 (but 229.8 s per task against 70.0 s), GPT-3.5-turbo 18, DeepSeek-R1-32B 23. Temperature 0.1 / 0.4 / 0.7 / 1.0 proves 21 / 24 / 25 / 26.

## Limits the authors name

- 150 small tasks; they do not represent large systems. Newer Verus features such as iterators are not covered.
- Data leakage: three Misc tasks come from the public Verus tutorial. The baseline could not solve them; AutoVerus's proofs differ from the tutorial's.
- Scaling problems: code dependencies across functions, the spec itself (AutoVerus assumes it is given), and the variety of proof skills in real verified systems.
