# The Lean Language Reference — front page and contents (raw capture)

> Source: https://lean-lang.org/doc/reference/latest/
> Publisher: Lean FRO (lean-lang.org) · Date: undated; the page states it covers Lean version 4.37.0
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Only the front page and its table of contents were captured (the manual itself is large and was not read).

## Introduction (front page)

- The manual is meant to be a comprehensive, precise reference for looking things up, not a tutorial. "This manual covers Lean version `4.37.0`."
- Lean is an interactive theorem prover based on dependent type theory, for cutting-edge mathematics and for software verification.
- The core type theory is expressive but simple enough to allow independent implementations, which reduces the risk of soundness bugs.
- The core is implemented in a minimal kernel that only checks proof terms. Each tactic produces a term that the kernel checks, so tactic bugs do not threaten soundness.
- The tactic language is extensible and written in Lean. New tactics work right away without rebuilding the prover.
- Lean is also a pure functional language: reference-counting run time, packed arrays, multi-threading, monadic `IO`. Lean is mostly implemented in itself (language server, build tool, elaborator, tactic system). The manual is written in Verso, a documentation tool written in Lean.

## Contents (chapters)

1 Introduction; 2 Elaboration and Compilation; 3 Interacting with Lean; 4 The Type System; 5 Source Files and Modules; 6 Namespaces and Sections; 7 Definitions; 8 Axioms; 9 Attributes; 10 Type Classes; 11 Coercions; 12 Run-Time Code; 13 Terms; 14 Tactic Proofs; 15 The Simplifier; 16 The `grind` tactic; 17 The `vcgen` tactic; 18 The `mvcgen` tactic; 19 Functors, Monads and `do`-Notation; 20 Basic Propositions; 21 Basic Types; 22 IO; 23 Iterators; 24 Lean as a Library; 25 Notations and Macros; 26 Build Tools and Distribution; 27 Linters and Code Quality; 28 External Kernels. Appendix-style sections: Validating a Lean Proof; Error Explanations; Release Notes; Supported Platforms; Index.
