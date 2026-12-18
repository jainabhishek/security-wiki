# Isabelle (site) — TU Munich and Cambridge (raw capture)

> Source: https://isabelle.in.tum.de/
> Publisher: Isabelle (TU Munich, Cambridge) · Date: undated; home page "Last updated: 2026-10-05", overview page "Last updated: 2024-02-29"
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://isabelle.in.tum.de/ · https://isabelle.in.tum.de/overview.html

## Home page

- Isabelle is a generic proof assistant. You write formulas in a formal language and prove them in a logical calculus. It began at the University of Cambridge and Technische Universität München, with contributions worldwide.
- Current release: Isabelle2026 (October 2026). Downloads: Linux, Linux (ARM), Windows, macOS (ARM), macOS (Intel).
- Hardware guidance: small experiments 4 GB and 2 cores; medium applications 8 GB and 4 cores; large projects 16 to 32 GB and 8 cores.
- Notable changes in Isabelle2026: inlined theory options and conditional developments; better Apple Silicon support; better control of prover output in batch builds; Isabelle/jEdit accessibility work (NVDA); Isabelle/VSCode HTML GUI via Scala.js; HOL code generation, library, and Sledgehammer improvements; better SMT support with cvc5 proof reconstruction; ML 64_32 mode with a 32 GiB heap (was 16 GiB); string-literal sanity checks; "minor improvements of kernel integrity"; better logging.
- Distribution: free under a mix of open-source licenses; the main code base has BSD-style terms. The Archive of Formal Proofs (isa-afp.org) holds many applications.
- Support: isabelle-users and isabelle-dev mailing lists, Zulip chat, Stack Overflow and Stack Exchange.
- Mirrors: Cambridge, Munich, Sydney, Potsdam NY.

## Overview page

- Main use: formalizing mathematical proofs and formal verification of hardware, software, languages, and protocols.
- Isabelle/HOL (higher-order logic) is the most used instance. It has specification tools for (co)datatypes, (co)inductive definitions, and recursive functions.
- Proofs use the structured language Isar. Automation: classical reasoner, simplifier, linear arithmetic, algebraic decision procedures, and Sledgehammer (calls external first-order provers).
- Abstract specifications use locales (type classes are a special case).
- Code generation from executable specifications: SML, OCaml, Haskell, Scala.
- User interface: Isabelle/jEdit, with continuous proof checking.
- Soundness design: Isabelle follows the LCF approach. Users can write arbitrary proof procedures in ML "without breaking system soundness".
