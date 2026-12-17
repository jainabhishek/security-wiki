# Lean 4.12.0 release post (introduces `bv_decide`) — Lean FRO (raw capture)

> Source: https://lean-lang.org/blog/2024-10-3-lean-4120
> Publisher: Lean FRO (author Kim Morrison) · Date: 2024-10-03
> Captured: 2026-12-16 via `tools/fetch_text.py`. The tool followed a Wayback Machine copy (`web.archive.org/web/20250518080043/...`) of the page, not the live lean-lang.org page. Full text read. Condensed paraphrase.

Announces Lean 4.12.0 (tactics, performance, Lake). Detailed notes live in the GitHub release `v4.12.0`.

## Bitvector tactic: `bv_decide`

- Automates proofs about `BitVec` and `Bool`. It reduces the goal to a SAT problem and refutes it with an external SAT solver.
- Cited use: AWS's LNSym project, which verifies cryptographic primitives in ARM assembly.
- Example: it proves that `(x &&& (x - 1)) ^^^ x` has a popcount of at most 1 for a 64-bit `x`.
- If the solver cannot refute the problem, `bv_decide` prints a counterexample assignment.
- Lean now ships the CaDiCaL SAT solver, so no outside tool is needed. The solver emits an LRAT proof that Lean checks with verified algorithms.
- Trust note: proofs from this tactic use the `Lean.ofReduceBool` axiom, so the tactic puts the Lean compiler in the trusted code base.

## Other changes

- Equational lemmas are unified for recursive and non-recursive definitions (`eq_unfold` helps rewriting under binders). Code that names `f.eq_2` may need changes.
- Performance: faster kernel expression equality tests and caching; new profiling tools; `instantiateLevelMVars` and `instantiateExprMVars` reimplemented with gains up to 30% in benchmarks.
- Standard library: more `List` and `Array` lemmas, `BitVec` bitblasting support, `Std.HashMap` and `Std.HashSet` replace older versions, `Std.Internal.Parsec` generalized beyond strings.
- Lake: package versioning (first release `1.0.0`; minor-version changes should come with deprecation notes; Reservoir reads Git tags matching `v` plus a digit by default via `versionTags`). Reservoir fills missing package info from GitHub.
- Breaking changes: Lean needs LibUV to build from source; `reduceCtorEq` simproc is now optional; `Membership.mem` parameters were swapped; `Parsec` moved to `Std.Internal.Parsec`.
