# Tamarin prover (site) — Tamarin team (raw capture)

> Source: https://tamarin-prover.com/
> Publisher: Tamarin team (ETH Zurich, CISPA, Oxford) · Date: 2026 (site shows a 2026 date; manual copyright 2016-2024)
> Pages read: https://tamarin-prover.com/ · https://tamarin-prover.com/about.html · https://tamarin-prover.com/manual/master/book/001_introduction.html
> Captured: 2026-12-16 via `tools/fetch_text.py` (3 pages, full text). Condensed paraphrase.

## Home page

- Tagline: symbolic verification (proving) and falsification (attack finding) for security protocols.
- Says Tamarin has been used to analyze modern protocols, including TLS 1.3, 5G-AKA, Noise, EMV (chip-and-pin), and Apple iMessage (the PQ3 paper at USENIX Security 2025).
- Features listed: a graphical interface that finds attacks or proofs automatically and shows attack graphs; interactive proof construction (inspect partial proofs, write auxiliary lemmas); a command-line batch mode.
- Modeling: multiset rewrite rules are the core mechanism. A process calculus is an alternative and is translated into rewrite rules.
- Properties: first-order logic with quantification over timepoints.

## About page

- Open-source tool for falsification and unbounded verification in the symbolic model. Under active development since 2012.
- Core team: David Basin, Cas Cremers, Jannik Dreier, Ralf Sasse. Maintainers: Cas Cremers, Jannik Dreier, Robert Künnemann, Ralf Sasse, Kevin Milner.

## Manual, Introduction

- Input: a protocol model (roles, actions), an adversary specification, and the desired properties. Output: a proof that holds even when arbitrarily many role instances interleave with the adversary, or a counterexample (an attack).
- Protocols and adversaries are multiset rewriting rules that define a labeled transition system. State holds the adversary's knowledge, network messages, fresh values, and protocol state. Equational theories cover operators such as Diffie-Hellman and bilinear pairings.
- Properties are trace properties, or observational equivalence of two transition systems.
- Two modes: fully automated proof search with heuristics, and interactive mode. Protocol correctness is undecidable, so automatic search may not terminate. When it terminates, it returns a proof (for an unbounded number of role instances and fresh values) or an attack.
- Method: constraint solving, an exhaustive symbolic search for satisfying traces. It uses the finite variant property to reason modulo equational theories.
- Highlights listed: trace and observational-equivalence properties, built-in Diffie-Hellman theory, limited induction, parallel proof search. Applied to Naxos (eCK model), ARPKI, TLS (Cremers et al. 2016), and others.
- Manual license: CC BY-NC-SA 4.0, copyright 2016-2024, The Tamarin Team.
