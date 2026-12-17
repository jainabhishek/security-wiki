# Rocq Prover (site) — Rocq team (raw capture)

> Source: https://rocq-prover.org/
> Publisher: Rocq team (formerly the Coq team) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Home page includes long embedded proof-session text, which is not recorded here.
> Pages read: https://rocq-prover.org/ · https://rocq-prover.org/about

## Home page

- "A trustworthy, industrial-strength interactive theorem prover and dependently-typed programming language" for mathematics and computer science.
- Latest releases at capture: Rocq Prover 9.3.0; Rocq Platform 2026.07.0; Rocq Platform Starter v1.2.0.
- The Rocq Prover is the new name of the Coq Proof Assistant.
- It is a proof assistant: write specifications and programs, and prove programs meet specifications. It can extract executable programs to OCaml or Haskell.
- ACM Software System Award is noted.
- Reliability section: the type system is a "well-studied core type theory" from over 40 years of research, implemented in a small "well-delimited kernel" in OCaml. The core theory is formalized in Rocq in the MetaRocq project. A verified reference checker, proved correct and complete against that specification, can be extracted. It reduces the trusted code base to the specification of Rocq's theory plus the user's specification.
- Applications: Mathematical Components (Four-Color and Feit-Thompson theorems), the CompCert verified C compiler, the Verified Software Toolchain for C-like programs, Homotopy Type Theory, and the Software Foundations teaching books.
- The home page shows a Four Color Theorem excerpt and a short factorial proof with extraction.

## About page

- Rocq implements the language Gallina, based on the Polymorphic, Cumulative Calculus of Inductive Constructions. It allows: defining data structures, functions, and predicates; stating theorems and software specifications; interactive proof; machine-checking by a "relatively small certification kernel"; extracting certified programs to OCaml, Haskell, or Scheme.
- History: started in 1984 at INRIA-Rocquencourt (Coquand and Huet, Calculus of Constructions). Paulin added inductive constructions in 1991. Over 200 contributors.
- License: GNU LGPL 2.1. Written in OCaml.
- Name: formerly Coq. The new name honors Inria Rocquencourt.
- Awards: ACM Software System Award and ACM SIGPLAN Programming Languages Software Award (2013, to the Coq team); Open Science Free Software Award, France (2022).
