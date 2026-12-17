# Scalable Software Verification in Lean 4 (SViL 2026 keynote slides) — Leonardo de Moura (raw capture)

> Source: https://leodemoura.github.io/static/svil26/
> Publisher: Leonardo de Moura (AWS, Lean FRO) · Date: 2026-04-20 (talk date, SViL 2026, INRIA Paris)
> Captured: 2026-12-16 via `tools/fetch_text.py` (slides rendered as HTML; all slides read, tactic goal displays skimmed). Condensed paraphrase.

Speaker: Leo de Moura, Senior Principal Applied Scientist at AWS and Chief Architect of the Lean FRO. The slides are written in Lean with Verso, so every code example is type-checked.

## Signal Shot and Lean facts

- Framing: the Liquid Tensor Experiment was Lean's moment with mathematics. Signal Shot is its moment with software.
- Lean FRO: 20 engineers. Mathlib: 200,000+ theorems, 750+ contributors, 2.2M+ lines. CSLib: "a Mathlib for computer science."
- 242,000+ unique installs (VS Code 140K plus Open VSX 102K). 8,000+ GitHub repositories.
- Six Fields medalists engaged. Mathematics projects listed: Liquid Tensor Experiment, Equational Theories Project, sphere packing (AI assisted), Fermat's Last Theorem, Mochizuki's IUT.

## The scaling problem

- Claim: verification with proof assistants has not scaled so far. Chlipala's group documented it for Rocq. The same holds in Lean. "The bottleneck is the platform. Not AI capability. Not human time."
- Lean@Google Hackathon: Andres Erbsen (Google ISE Formal, author of Bedrock2 and Fiat Cryptography) distilled the problem into a small challenge. A deeply embedded imperative language, an `Exec` operational semantics with postconditions, and a program of `n` repeated `a := a + a; a := a - b` steps. Goal: prove the spec for the generated program.
- Baseline with default `MetaM` (timings for goal size 10, 50, 100): tactics 88 ms, 665 ms, 2073 ms; kernel 5 ms, 42 ms, 161 ms. Superlinear.
- VC generators on Lean: Aeneas (Rust), Velvet (Dafny-style), `mvcgen` (monadic programs). What must be fast: efficient `apply` and metavariable management, preserved term sharing, reused `simp` results, no repeated subterm traversal.
- Son Ho's observation: Aeneas emits many verification conditions, each roughly one execution path, sharing many hypotheses. Automation redoes the same work on each.

## SymM

- A monad for symbolic simulation and VC generation. The local context only grows. Terms stay maximally shared. This makes scope checks cheap, pointer equality a valid cache key, and automation state reusable across VCs.
- Matching is mostly syntactic, patterns are preprocessed once, and `apply` uses a precompiled backward rule.
- Result on Andres' challenge: `MetaM` 2073 ms at n=100 and fails before n=700. `SymM` with simp in the loop: 16 ms at n=100 (about 100x faster). Linear out to n=700 at 120 ms.
- New simplifier: pointer-keyed caches, pattern-based rewriting instead of general `isDefEq`, handling of binders without quadratic cost, control-flow handling that does not simplify both branches, programmable `Simproc` hooks (`pre`, `post`), and a `contextDependent` bit on every result with separate persistent and transient caches.
- `cbv`: proof-producing simplification that mimics call-by-value evaluation (Wojciech Różowski, Lean FRO).
- `grind`: shipped in Lean v4.22 (de Moura, Kim Morrison). E-graph with satellite solvers (`cutsat`, ring, `linarith`, AC). Theory solvers activate by type class (for example `ToInt` for `Int`, `Int32`, `BitVec 64`, `Fin n`). Annotations `[grind =]`, `[grind →]`, `[grind ←]`, `grind_pattern`. 4,000+ uses of `grind` in Mathlib. In `SymM` generators, tactics pass a `Grind.Goal` that holds the E-graph, instantiated theorems, and solver states.
- `mvcgen` ported to `SymM` by Sebastian Graf: linear out to n=1000. Velvet ported by an intern: before about 3x slower than Dafny; after, faster than Dafny on 24 of 27 benchmarks and competitive on `differenceMinMax`, `findEvenNumbers`, `mergeSorted` (preliminary).

## AI

- zlib: a general-purpose AI converted zlib to Lean, passed the tests, and proved round-trip correctness of `compress` and `decompressSingle`. No custom prover, no special training. The slide's theorem has a size bound `hsize : data.size < 1024 * 1024 * 1024`.
- Radix Experiment: 10 AI agents built a verified embedded DSL over one weekend. Zero `sorry`, 52 theorems, 5 verified compiler optimizations, 27 modules, about 7,400 lines of Lean. The speaker says he wrote zero lines.
- Claim: every AI system with medal-level IMO performance using formal proofs used Lean. AlphaProof (silver, IMO 2024), Aristotle by Harmonic (gold, IMO 2025), SEED Prover by ByteDance (silver, IMO 2025). Also: Axiom 12/12 on Putnam 2025; DeepSeek Prover-V2 88.9% on MiniF2F-test (671B parameters).
- Automation in the AI era: `grind` closes in one step what takes fifty, so the AI search tree shrinks.

## Trust

- "AI makes proofs cheap. Trust remains expensive."
- Quote on slide (Terence Tao): reinforcement learning is very good at finding backdoors in formal proof assistants, so no exploits may exist.
- "Tools with large TCB are a liability." Layers of trust in Lean: everyday (`#print axioms`), replay (`lean4checker` re-runs the kernel on `.olean` output), gold standard (`comparator` in a sandbox with multiple independent kernels).
- Standard axioms: `propext`, `Classical.choice`, `Quot.sound`. `sorryAx` surfaces incomplete proofs. The Lean compiler is not in the trusted base for proofs.
- Independent kernels listed: reference (C++), `nanoda` (Rust), `lean4lean` (Lean); more under way. `comparator` builds the proof in a sandbox, exports it, and replays it through `nanoda` or the reference kernel.
- Additional trusted base for Signal Shot beyond the kernel and axioms: the specifications, Charon and Aeneas, and the Rust compiler. "Verification does not eliminate trust. It relocates it."

## Commitment

- Custom `grind`/`sym` tactics, `grind` attribute sets for VC generators, infrastructure for matching on goals, continued kernel and Lean optimization.
