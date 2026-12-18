# facebookresearch/leanified-hoare-logic — Meta (raw capture)

> Source: https://github.com/facebookresearch/leanified-hoare-logic
> Publisher: Meta (GitHub) · Date: 2026-12 (repository; no exact date on page)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). README only.

- Leanified Hoare Logic (LHL) is a small imperative language with formal semantics in Lean 4. It has four proof methods: operational semantics, Hoare logic, weakest preconditions, and a verification-condition generator. It also includes an evaluation protocol for LLM provers, and benchmarks.
- Technical report: arXiv:2612.19763. Design notes: `docs/LANGUAGE.md`.
- Files and trust:
  - `LHL/Core.lean` (trusted): syntax, states, evaluation, big-step semantics with faults, `Spec`/`Holds`, `Contract`/`ProcHolds`; definitions only.
  - `LHL/Wf.lean`, `LHL/Notation.lean`, `LHL/WfCheck.lean` (not trusted): well-formedness (`WfProgram`), surface notation, and `checkProgram` with a proof that `checkProgram p = true ↔ WfProgram p`.
  - `LHL/Examples/` (not trusted): 12 example programs with specs, and 5 that the checker rejects.
- Semantics in brief: every value is an integer; locals, global scalars, and global arrays are distinct types; state is `⟨glob, loc⟩`. Bit-vector operations wrap and carry a width; division by zero faults. Faults (division by zero, out-of-bounds read or write, failed assertion, missing return value) are outcomes of the big-step relation. `assume false` has no outcome.
- `Holds spec prog` means `main` exists and, from every entry state the precondition admits, no run faults and every terminating run ends in an exit that the postcondition relates to the entry state. Globals and array contents are arbitrary at entry. `ProcHolds` is the same for one procedure.
- Build: `lake build` with Lean 4.35 and no dependencies.
- Concurrency: a separate library `LHLConc` (`lake build LHLConc`). It adds parallel composition, atomic blocks, `await`, and threads that call sequential procedures. It has an interleaving semantics and a rely-guarantee logic proved sound against it. Two programs are proved safe in it: a recursive parallel quicksort and Dijkstra et al.'s on-the-fly garbage collector (coarse and fine).
- License Apache-2.0; third-party benchmark attributions in `NOTICE` and `LICENSES/`.
