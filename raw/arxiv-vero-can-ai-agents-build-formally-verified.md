# Vero: Can AI Agents Build Formally Verified Software Repositories? — Ye et al. (raw capture)

> Source: https://arxiv.org/abs/2608.13522 (full text read from https://arxiv.org/html/2608.13522v2)
> Publisher: arXiv (benchmark paper; authors "Ye et al.") · Date: 2026-08-13 (v1); v2 revised 2026-12-11
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and arXiv HTML v2. Read: abstract, sections 1, 3.2, 3.5, 4, 5, appendices A and F.5; skimmed the rest (condensed paraphrase).

## What Vero is

- First repository-level benchmark for joint implementation and proof synthesis in Lean 4. Code: github.com/sunblaze-ucb/vero.
- 43 multi-module instances from real repositories in Python, Dafny, Verus, and Coq (crypto protocols to distributed systems). 909 scored APIs and 2,920 specifications. Every translated definition, spec, and proof obligation was reviewed by the authors.
- Each instance: a Lean 4 project with fixed API signatures, human-curated specs, and reference implementations.
- Two modes: code-and-proof (agent writes an implementation for every API and proofs for every spec) and proof-only (reference implementations given).
- Metric: "full solve" (every spec proved). Reason: in code-and-proof, an unproved spec may mean the implementation violates it, so only full coverage certifies the code.

## Anti-cheating (reward hacking) checks

- Marked regions: the grader copies only the agent's marked regions into a fresh copy of the benchmark.
- Axiom allowlist rejects proofs that use agent-added or untrusted axioms.
- A rule-based detector and an LLM judge screen declarations for proof-trivializing tricks, for example malicious typeclass instances and noncomputable choice with `@[implemented_by]` (such as `Exists.choose`).
- Appendix E lists four layers: slot-scoped re-rendering, axiom allowlist, declaration screening, frozen-elaboration integrity.

## Formal audit mechanism (3.5)

- Accepts machine-checked proofs of three kinds of benchmark defect: reference implementation fails its specs (proof-only), a spec no implementation satisfies, and a set of specs that is jointly inconsistent while each member is satisfiable.
- It surfaced latent errors during curation. It certifies satisfiability, not that a spec is semantically right or complete, so specs were also reviewed by hand.

## Setup (4.1, Appendix A)

- Harnesses: Codex v0.140.0 with GPT-5.5 (medium and xhigh effort); Claude Code v2.1.191 with Claude Opus 4.8 and Claude Sonnet 5, both xhigh. Lean toolchain v4.29.1. Budget 90 minutes per run.
- Total cost per configuration over 43 instances (code-and-proof / proof-only): GPT-5.5 xhigh $2,786 / $2,442; GPT-5.5 medium $815 / $768; Claude Opus 4.8 $2,233 / $2,445; Claude Sonnet 5 $879 / $1,042. Many costs are estimated (39 to 70 percent of a configuration's spend).

## Results (4.2)

- Full solves out of 43 (code-and-proof / proof-only): GPT-5.5 xhigh 24 / 22; Claude Opus 4.8 9 / 9; GPT-5.5 medium 3 / 7; Claude Sonnet 5 6 / 5.
- 12 instances resist all eight configurations. GPT-5.5 xhigh passes 71.0 percent of specs (code-and-proof) and 75.3 percent (proof-only), so per-spec coverage does not mean repository completion.
- Across 172 matched instance-agent pairs: 28 solved in both modes, 14 only in code-and-proof, 15 only in proof-only, 115 in neither.
- In four pairs the agent replaced a hard-to-verify reference algorithm with a simpler one that met the same specs. It closed all 141 specs, against 120 when proving the fixed reference.
- Full solves have 1.5 to 1.8 times the proof text of unfinished runs. Helper lemmas hold a median of about 70 percent of proof lines. 83 of 85 full solves share a helper across two or more specs.
- Specs needing no helper pass at 83.9 percent (code-and-proof) and 80.1 percent (proof-only). At helper-chain depth four or more they pass at 50.6 percent and 39.1 percent.
- Failure types: "existence-and-coverage" specs fail most (46.4 percent). Specs that use a supplied helper definition fail 15.1 points more often; specs that call one API repeatedly fail 9.3 points more often.
- Strong agents leave failures from hard obligations: 13 percent build failures and 30 percent rejected as cheating for GPT-5.5 xhigh. Opus 4.8 and Sonnet 5 leave about 80 percent of their remaining specs with no proof body.
- Cost per full solve (code-and-proof): GPT-5.5 xhigh $116; Sonnet 5 $146; Opus 4.8 $248; GPT-5.5 medium $272. 32 percent of all spend went to the 12 unsolved instances.

## Limitations (section 5)

- Lean 4 only. Corpus favors code that translates cleanly into Lean; concurrent and temporal protocols are mostly absent. Audit certifies satisfiability only.
