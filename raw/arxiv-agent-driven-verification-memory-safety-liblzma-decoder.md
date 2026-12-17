# Agent-Driven Verification of Memory Safety for liblzma Decoder Components with VST — Shlyakhtun et al. (raw capture)

> Source: https://arxiv.org/abs/2608.29716 (full text read from https://arxiv.org/html/2608.29716v1)
> Publisher: arXiv (cs.SE), GenProof authors · Date: 2026-08-30
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the arXiv HTML full text; all 8 sections read (condensed paraphrase).

Authors: Prokhor Shlyakhtun, Alexander Gryzlov, Vladimir Kukharenko, Vasilii Nesterov, Nikolai Vasiliev, Kirill Ziborov, Eugene Zolotarev, Alex Pokras (GenProof; Gryzlov also IMDEA Software Institute).

## Abstract (paraphrased)

- Experience report on proving memory safety and partial functional correctness of liblzma decoder components (LZMA2 state machine, LZMA1 decoder, outer decoding path, sliding-window dictionary) with the Verified Software Toolchain (VST) in Rocq.
- 27 completed body proofs. Largest: `lzma_decode`, 338 source lines, 1,934 lines of C after preprocessing, 183,268 lines of proof script over 775,768 lines of extracted goal statements.
- The work exposed undefined behavior in raw LZMA1 zero-input handling: range-decoder macros add zero to a null pointer and subtract two null pointers.
- Unlike work that synthesizes verified code, this verifies existing production C. Agents complete proof goals and propose refinements. Humans write and review models and specs and approve semantic changes. The Rocq kernel checks proof terms.

## 1 Introduction

- liblzma underlies xz-utils. The 2024 xz backdoor (CVE-2024-3094) used release and build machinery, not a memory-safety defect. The paper targets the library's own code, citing memory-safety defects as about 70 percent of serious issues at organizations such as Microsoft.
- VST gives foundational separation-logic proofs over CompCert Clight semantics. Humans approve every model or function-spec change before agents propagate it.
- Scope: 22 body proofs closed through `Qed` with no `admit` or `Admitted` (decoder scope) plus 5 supporting common-layer bodies (27 total). Proof construction took 1,595 agent sessions over 70 days.
- Verifiable C does not support the original Duff's device control flow, so the verified `lzma_decode` uses an explicit state machine.

## 2 Background

- VST: funspec with `WITH`, `PRE`, `POST`; `semax_body` theorem; forward symbolic-execution tactics (`start_function`, `forward`, `forward_if`, `forward_call`, `entailer!`).
- A closed `semax_body` theorem says execution cannot get stuck in CompCert Clight semantics. This rules out memory faults and other run-time errors that the semantics treats as stuck. It does not establish termination, total correctness, trace refinement, or compatibility between separately maintained caller and callee contracts.
- Target selection: SQLite, Lua, Brotli and others were too big or used C features outside VST's subset.
- Verified scope: files `lzma2_decoder.c`, `lz_decoder.c`, `lzma_decoder.c`. Excluded: container/stream layer (.xz parsing, integrity checks), filter framework, index/metadata, all encoders.

## 3 Pipeline

- Stages: functional Model (executable Rocq definitions), Spec (VST predicates plus funspec), Proof (agents). Humans review models and funspecs. A proof failure may yield a proposed refinement that goes back through human review; the proving agent never applies it.
- Heavy proofs: one file can take hours and up to 20 GB of RAM to elaborate.
- Tooling: Claude Code 2.1.218 over MCP driving `rocq-lsp` through a fork of LLM4Rocq's `rocq-mcp` (commit f9219c8). Tools used most: `rocq_get_state`, `rocq_query`, `rocq_step`, `rocq_compile_lsp`. `.vof` snapshots reload a warm cache in seconds. Machine: Ubuntu, 128 CPU cores, 1 TB RAM, Coq 8.20.1, project fork of VST with bundled CompCert front end.
- Table 1 compares the forks: GenProof's server uses rocq-lsp, checks up to a point, saves `.vo`/`.vof`, trims cache on high memory, keeps sessions warm on timeout, profiles per sentence.
- Goal extraction: standalone goal files let several agents work on parts of one proof. Hooks and guardrails keep agents from editing frozen specs ("frozen-specification rule").
- Proof-time optimization: an agent swarm profiles and refactors finished proofs.

## 4 Reviewed coupling invariant

- Example in the LZMA2 framing decoder: a proving agent hit a goal that needed `next_sequence <> Copy` when the child decoder was `Sized`. The invariant did not imply it.
- Per the frozen-spec rule the agent stopped and reported why the goal was not derivable, why the state was unreachable in the C code, and a candidate strengthening it did not apply.
- The spec owner approved the stronger clause. Agents then re-established it at nine producer sites and its consumers, and closed the framing body theorem.

## 5 Proof engineering

- 5.1: `immerse` command runs CMake with a compiler wrapper that forwards feature probes to `ccomp` and replaces each compile with `clightgen -normalize`, so macros and include paths come from the real build.
- 5.2: execution grounding with LLDB scripting breakpoints at entry and return of `lzma_decode`; JSONL traces become a Rocq module; `vm_compute` compares the model with recorded C outcomes. This caused six corrective Git commits (probability-table offsets, dictionary position for `pos_state`, literal/repetition tracking, range-coder state across resumes, stop behavior at end-of-payload marker).
- 5.3: xz deliberately uses index -1 in a probability-tree array (violates ISO C pointer rules). CompCert allows forming such pointers, so the source stayed unchanged and the proof used `offset_val`. Other fixes: explicit tags for anonymous structs, a translation-only harness for static inline functions, structure-copy and goto handling, Duff's device replaced by a state machine.

## 6 Evaluation

- 6.1 UB: after the 5-byte range-decoder prefix, raw LZMA1 permits a zero-input call (`lzma_code` accepts a null `next_in` when `avail_in` is zero). The `rc_to_local` macro adds zero to a null `in` pointer. `rc_from_local` subtracts two null pointers. Both are UB per the C standard text used (section 6.5.7 cited).
- 6.2: Table 2 lists 27 closed bodies with spec, proof, and C line counts. Examples: `lzma_decode` 76 spec / 183,268 proof / 338 C; `lzma2_decode` 144 / 5,643 / 98; `dict_write` 55 / 2,811 / 13; `lzma_decoder_reset` 37 / 3,516 / 56.
- Source totals: 1,187,329 Rocq lines (1,042,399 code) plus 164,102 generated Clight AST lines. Breakdown: 775,768 generated goal lines; 183,268 in `lzma_decode_body.v` plus 28 `ldb_*_proof.v` files; 39,760 shared helpers; 34,077 other body proofs; 5,314 funspecs; 3,684 models; 528 infrastructure.
- Why `lzma_decode` is huge: preprocessing yields 2,717 Clight statement nodes against 120 for `lzma2_decode`, both near 38 proof lines per node. The macro `GENPROOF_GOTO_OUT` expands 32 times (about 65 percent of the body). About 42 percent of proof lines repeat across proofs; an 18-conjunct well-formedness argument appears 63 times. Symbolic execution is about 2 percent of lines.
- Assumptions: `malloc` and `free` body lemmas are Rocq `Parameter`s and an axiom `mem_mgr_rep` gives the memory-manager predicate. These are the only project-local declarations of either kind. An audit file runs `Print Assumptions` on every reported body theorem. A placeholder funspec `lz_decoder_end_placeholder_spec` stays in the outer module.
- 6.3: 1,595 agent sessions over 70 days (Claude Code 2.1.218). No human-only baseline, no labor-saving claim, and cost accounting is not available.
- 6.4: for the transformed verified-xz snapshot, the closed bodies establish Clight no-stuck safety under funspec preconditions and imported contracts. The `lzma_decode` precondition excludes the zero-input call. Applying the result to upstream liblzma needs source equivalence.

## 7-8 Related work and conclusion

- Prior VST uses: OpenSSL HMAC, SHA-256. Other agentic Rocq reports cited: CertiCoq ANF proof with Claude Code (about 7,800 lines in 96 hours), CertiGC repair with Codex, a requirements-to-RV32I-interpreter workflow.
- Conclusion: 22 closed `semax_body` theorems for the listed decoder components; agents built proofs, humans kept authority over models and specs, Rocq checked the terms.
