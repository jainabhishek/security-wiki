# Lean Programming Language — lean-lang.org homepage (raw capture)

> Source: https://lean-lang.org/
> Publisher: Lean FRO · Date: undated (live page; its news list runs through December 2026)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). The whole page was read. Code samples are summarized, not copied.

## Pitch

- Lean is described as an open-source programming language and proof assistant for "correct, maintainable, and formally verified code". The page promotes the book "The Proof in the Code" by Kevin Hartnett (Quanta Books).
- Tabs: Powerful Automation, Mathematics, Program Verification.
- Tactics shown: `grind` (induction and SMT-like reasoning; algebra such as Euler's four-square identity) and `bv_decide` (decides bit-vector equations, example: a power-of-two bit test on `BitVec 64`). Other samples: a proof that there are infinitely many primes, and a binary search `bsearch` on `Array UInt64`. The page says index safety, termination, and correctness are all checked by Lean, so off-by-one bugs never compile. The `bsearch` theorem proves `none` means the value is absent from sorted input.
- Three claims: Trustworthy ("Lean's minimal trusted kernel guarantees absolute correctness" — a homepage claim, not scoped), Powerful, Extensible (metaprogramming).

## Use cases

- Mathlib: over a million lines of formalized mathematics (algebra, analysis, topology, probability, computer science).
- Aeneas: "Verified Rust"; uses Rust's type system to avoid direct memory reasoning.
- Tau Ceti: AI builds a library of formal math on Mathlib; humans set roadmaps, AI contributors write and review code, Lean's kernel checks the proofs. Results named: Burnside's theorem, Caratheodory's boundary extension theorem, Schur-Weyl duality.
- Fermat's Last Theorem formalization project.

## Community quotes (attributed; vendor-side claims)

- Terence Tao (UCLA): Lean lets mathematicians split proofs into verifiable parts; AI could speed formalization.
- Tudor Achim (CEO, Harmonic): Mathematical Superintelligence with Lean will matter where safety is paramount (aerospace, automotive, medical).
- Pushmeet Kohli (Google DeepMind): Lean was used to build AlphaProof.
- Byron Cook (AWS): Lean is a key enabler for scaling automated reasoning at Amazon.
- Emina Torlak (AWS): Lean is the core verification technology behind Cedar, which powers Amazon Verified Permissions and AWS Verified Access.

## For developers

- Lean is a functional language that compiles to native code. Dependent types let you write a specification and prove software meets it. "A single proof guarantees correctness for every possible input." Proofs live in the same language as the program.
- Example: a small HTTP service (`Std.Http`) with a `route` function and the theorem `route_closed`: any path with a non-`none` route is `"/"` or `"/health"`. Proved by `grind [route]`.

## Lean FRO

- Mission: Lean as durable public infrastructure for formal mathematics, software and hardware verification, and software development. Link to the roadmap. Sponsor named: Alex Gerko (XTX Markets), plus a partners list.

## News list (as reported on the page)

- December 2026: Nature publishes "What is Lean?"; Amazon AWS announces Project C2 and Greenlight, both built on Lean; HuggingFace supports Lean natively; the Wall Street Journal names "The Proof in the Code" a best book of 2026.
- November 2026: Levent Alpoge releases a Lean-verified proof of the Riemann Hypothesis (the page cites Nature, Science, The Economist, Forbes); Max Tegmark announces 80% completion of Signal Shot, the Beneficial AI Foundation program to fully verify the Signal platform, with related work by Google DeepMind; fall 2026 "Software Verification in Lean" meeting in Palo Alto.
- October 2026: OpenAI announces a Lean-verified refutation of the Exponential Time Hypothesis and results on the Kakeya and Stein restriction conjectures; Axiom releases the first complete Lean formalization of the Classification of Finite Simple Groups; &Truth launches with $70M seed funding for Lean-based software verification; Google DeepMind's Gemini 4 Argon and Anthropic's Claude design quantum circuits with key parts verified in Lean; Google DeepMind publishes a Gemini-based agent pipeline for the Busy Beaver problem using Lean.
