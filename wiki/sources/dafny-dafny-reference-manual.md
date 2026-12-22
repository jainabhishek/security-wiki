---
title: Dafny (site) and Dafny Reference Manual
type: source
created: 2026-12-16
updated: 2026-12-16
author: Dafny project (dafny-lang community)
date: unknown
source_url: https://dafny.org/
source_path: raw/dafny-dafny-reference-manual.md
source_id: S339
publisher: Dafny project
evidence: docs
edition: Dafny 4.0 (February 2023) is named as the latest major version in the manual; the site serves "latest"
tags: [dafny, verification-language, smt, z3, boogie, assume, axiom, trust]
---

# Dafny (site) and Dafny Reference Manual

> Documentation for Dafny, a language that checks code against its written specification. The manual states clearly which constructs make the verifier take a claim on trust.

## Summary

Dafny is a programming language with built-in specifications (pre- and post-conditions, loop invariants, termination measures). Its verifier runs on Boogie and the Z3 solver. A Dafny program compiles to C#, Java, JavaScript, Go, or Python. The reference manual explains `assert`, `assume`, `expect`, `{:axiom}`, `{:extern}`, and `{:verify false}`. These are the places where a "verified" Dafny program may rest on an unchecked claim. The manual also says that `dafny build` and `dafny run` verify first unless `--no-verify` is set.

## Key points

- Verifier stack: Boogie and Z3 (manual, Introduction). Compile targets: C#, Java, JavaScript, Go, Python (home page).
- `assume P;` is accepted without proof, and Dafny warns on each `assume`. `{:axiom}` on the `assume` silences the warning.
- `{:axiom}` on a function or method assumes the post-condition without proof (manual, section 11.2.4). `{:verify false}` also skips the specification checks and "is not recommended".
- A lemma with no body is an unproven axiom. The verifier accepts it; the compiler complains unless `{:axiom}` or `{:extern}` is given.
- A ghost witness from a body-less function can make a possibly empty subset type look non-empty. The manual calls a wrong witness an unsoundness.
- `expect` is a run-time check. Placing `expect` before the matching `assert` makes the verifier treat it like `assume`, which can hide an unsound proof.
- `--no-verify` turns off all verification. `dafny verify` checks each declaration. `dafny build` and `dafny run` verify first unless told not to.

## Practical takeaways

- In CI, run `dafny verify` (not only `dafny build`) and fail the build on any warning. Warnings include the one for each `assume`.
- Search the code base for `assume`, `{:axiom}`, `{:verify false}`, `{:extern}`, and `--no-verify`. Each hit is an unchecked claim. Review each one like a security exception.
- Keep a list of all `{:axiom}` lemmas and of all `{:extern}` functions, because the proof depends on their specifications being true of the real code.
- Read specifications first, not only the green check. Dafny proves the stated contract and nothing else.

## Entities

[[dafny]]

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- The manual states Dafny 4.0 came out in February 2023 and is "the most recent major version". The page was captured in December 2026, so this may be the manual's own snapshot, not the newest release. Check the release page before you cite a version.
- The manual does not give soundness proofs for Boogie or Z3. The verifier's trust base includes them.

## Connections

- Related to [[lean-verifying-imperative-programs-mvcgen]], another route to proving imperative programs.
- Related to [[verus-tutorial-reference]] and [[kani-rust-verifier]], tools that also use SMT-based checking of code against specifications.
