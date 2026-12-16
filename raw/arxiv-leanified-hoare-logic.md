# Leanified Hoare Logic (arXiv 2612.19763) — Meta (raw capture)

> Source: https://arxiv.org/abs/2612.19763
> Publisher: Meta Superintelligence Labs (arXiv, cs.PL) · Date: 2026-12-12 (v1; the paper's own date line says "Draft, December 12, 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and on the HTML full text `https://arxiv.org/html/2612.19763v1` (126,271 characters). I read the abstract, the introduction, section 4 (methods), section 5 (benchmarks), section 6 (evaluation), the results of section 7, and the conclusion. I skimmed sections 2, 3, and the concurrency definitions of section 7. Condensed paraphrase.

Authors: David Pichardie, Azalea Raad, Sacha-Élie Ayoun, Maya Bechler-Speicher, Akos Hajdu, Mark Harman, Pascal Kesseli, Yong Lin, Robert Rusch, Opale Sjöstedt, Martin Trojer, Zheng Zhao, Peter O'Hearn. The arXiv page says 32 pages. Code and scripts: `github.com/facebookresearch/leanified-hoare-logic`. Companion to the Meta blog "Code Proof For Everybody".

## Abstract

- AI agents can reason about code and find proofs. A proof can show a program meets its specification for every input.
- Leanified Hoare Logic (LHL) embeds Hoare logic in Lean. The Lean kernel checks every proof against the operational semantics of the language. The agent is an untrusted helper.
- Question: which deductive proof method makes the agent's job easiest? Experiments: four methods, three benchmark families.

## 1 Introduction

- Two traditions: deductive proof (Boogie, Why3) needs annotations and SMT solvers; static analysis (Infer, Astrée) is automatic but covers less rich properties.
- The authors revisit Appel's Foundational Proof-Carrying Code as one model of trust. The checker and the semantics are trusted; the agent, static analyses, and solvers are untrusted helpers.
- LHL language: assignment, arrays, loops; no heap, no data abstraction.
- Claim: symbolic proof methods give an efficiency gain over plain semantics in Lean, more so for concurrent programs. The authors call the results "preliminary".
- Model: Muse Wonder (Meta Superintelligence Labs). The experiments in sections 5 and 6 use a minimal harness (`lhl-harness`). The concurrency examples use the Muse Code harness, which compacts context.

## 4 Proof methods and tasks

- Task pattern: a Lean file holds a program, its spec, and two theorems (`prog_ok` and `prog_not_ok`). Exactly one is provable. The agent decides which is true, proves it, and deletes the other.
- The grader checks in Lean (not by reading text) that the file compiles without `sorry`, that the theorem uses only the three standard Lean axioms, and that its statement is definitionally equal to the one given.
- Four methods:
  - `opsem`: reason directly on the semantics (freestyle).
  - `hoare`: derive in a Hoare logic with procedure contracts.
  - `wp`: weakest preconditions (added after the authors saw agents run programs symbolically).
  - `vcgen`: verification-condition generation.
- The negative theorem is proved by running the program on a chosen input; an interpreter and its soundness theorem support that.

## 5 Benchmarks

- **Textbook-83.** 83 hand-written programs (60 positive, 23 negative), no calls; largest about 35 lines of C.
- **SVD-100.** 100 C programs from SV-COMP translated to LHL (80 positive, 20 negative); seven categories (Loops 21, Arrays 13, Recursive 17, ControlFlow 13, BitVectors 7, XCSP 1, ECA 1 among the 73 solved by all). The translation ignores casts and does not wrap arithmetic.
- **CLIB-106.** 106 tasks from five real C libraries (anonymized A to E) plus 6 drivers. Memory is one flat array with a bump allocator; `free` releases nothing.

## 6 Evaluation

- Protocol is "refine@k": one attempt iterates after each Lean check, up to k checks. One sample per task and method. A failed attempt counts as a failure.
- Limits (Table 5): Textbook-83 and SVD-100: 25 checks, 120 turns, 900 s. CLIB-106: 50 checks (run allowed 100; the authors analyze the first 50 because `vcgen` has timeouts beyond that), 400 turns, 5400 s.
- Tasks solved by all four methods, used for cost comparison: 72, 73, and 55.
- Success at full budget:
  - Textbook-83: `vcgen` 96.4% (80), `hoare` 95.2%, `wp` 94.0%, `opsem` 89.2% (74). All 23 negative programs were solved by every method. At 5 checks: `vcgen` 80.7%, `hoare` and `wp` 62.7%, `opsem` 57.8%. The 21 failures were all positive programs (17 failures, 4 submissions flagged as cheats). No method solved `mergeSortBU`.
  - SVD-100: `wp` 90.0%, `hoare` 89.0%, `vcgen` 85.0%, `opsem` 78.0%.
  - CLIB-106: `wp` and `vcgen` 65.1% (69), `hoare` 64.2% (68), `opsem` 58.5% (62).
- Cost on the largest Textbook programs, mean tokens: `opsem` 181k, `wp` 158k, `hoare` 109k, `vcgen` 101k. Median final-proof heartbeats: `vcgen` 34k against 12k to 13k for the others. On CLIB, token costs of the four methods are within 8% (`wp` and `opsem` about 365k and 355k, `vcgen` 351k, `hoare` 337k).
- Interpretation: the method changes speed more than final success. Reasoning directly on semantics costs tokens. `vcgen` moves work from the agent to Lean: it is cheapest for the agent but its final proofs are the heaviest for Lean (Lean time to model time ratio 0.41 on CLIB against 0.11 to 0.19).

## 7 Concurrency excursion

- LHL extended to shared-memory concurrency under sequential consistency. Two methods: `CONC-OPSEM` and `CONC-RG` (rely-guarantee). Harness: Muse Code, high reasoning effort, 4 hours per proof, no check budget. All six proofs accepted.
- Results (model steps / tokens, `CONC-OPSEM` vs `CONC-RG`): parallelQuickSort 273 / 2.91M vs 164 / 1.30M; gcCoarse 229 / 2.75M vs 41 / 0.10M; gcFine 269 / 1.99M vs 54 / 0.09M. The gcCoarse `CONC-RG` figure excludes an earlier attempt cut short by an infrastructure failure after 275 model responses (counting it would give 2.2M tokens).

## 8 Conclusion (limits stated)

- Success rates end within twelve points on each benchmark; `opsem` is last on all three.
- The `vcgen` results describe the authors' prototype generator, whose proofs are heavy for Lean; a better generator could change them.
- Results say nothing yet about programs with a heap. They do not cover temporal logic or separation logic.
- Results hold for programs after translation into LHL. The kernel does not check the fidelity of that translation.
- An LLM helped optimize the `vcgen` method. The authors saw LLMs re-prove Hoare logic rules as lemmas on their own.
