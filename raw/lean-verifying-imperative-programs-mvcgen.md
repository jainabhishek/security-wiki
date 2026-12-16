# Verifying Imperative Programs Using `mvcgen` — Lean tutorials (raw capture)

> Source: https://lean-lang.org/doc/tutorials/latest/mvcgen/
> Publisher: Lean FRO (lean-lang.org tutorials, "latest") · Date: undated (the manifest note says the index also lists `vcgen` and `grind` tutorials)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Read: opening sections, loop and control-flow examples, Hoare-triple section, headings of the rest. The last two sections (custom monads, proof mode) were skimmed.

## Setup

- Examples need `import Std.Tactic.Do` and `open Std.Do`.

## Preconditions and postconditions

- A spec is a precondition `P` (the caller ensures it) and a postcondition `Q` (the program ensures it). The weakest precondition `wp⟦prog⟧(Q)` is the weakest `P` that guarantees `Q`. To prove `Q` always holds, show that the weakest precondition is `true`.

## Loops and invariants

- Example: `mySum` sums an array with a `for` loop and a mutable local in `Id.run do`. Goal: `mySum l = l.sum`.
- Proof steps: `generalize` the result; `apply Id.of_wp_run_eq` to move to weakest-precondition form; run `mvcgen` to turn the goal into verification conditions (VCs); give the loop invariant; `all_goals mleave; grind`.
- Loop invariant here: the accumulator `out` equals the sum of `xs.prefix`, where `xs` is a `List.Cursor` (a list split into prefix and suffix). The notation `⌜p⌝` embeds a proposition into the assertion language.
- VC names: `vc1.step` (inductive step), `vc2.*.pre` (hypotheses imply the spec's precondition), `vc3.*.post.success` (spec's postcondition implies the goal). Only the label prefix should be used.
- Shorthand: `mvcgen invariants · ⇓⟨xs, out⟩ => ⌜xs.prefix.sum = out⌝ with grind`.
- A traditional proof (`simp`, then `induction` and `grind`) also works here but depends on three facts: the loop has no `break` or early `return`, the body is small, and it carries no monad effects. `mvcgen` is meant for cases where those fail.

## Control flow

- Example `nodup` (decides whether a list has duplicates; uses a `HashSet`, a `for` loop, and early `return false`). Theorem: `nodup l ↔ l.Nodup`. The invariant uses `Invariant.withEarlyReturnNewDo` with an `onReturn` case (`ret = false` and the list is not `Nodup`) and an `onContinue` case (every seen value is in the prefix, and the prefix is `Nodup`).

## Hoare triples for effectful programs

- A Hoare triple `⦃ P ⦄ prog ⦃ Q ⦄` says: if `P` holds before, `Q` holds after. Triples compose: given `⦃P⦄ stmt1 ⦃Q⦄` and `⦃P'⦄ stmt2 ⦃Q'⦄`, if `Q` implies `P'`, the sequence satisfies `⦃P⦄ ... ⦃Q'⦄`.
- Example monad: `StateM Supply` with `mkFresh` (counter increment) and `mkFreshN`. Spec: `⦃⌜True⌝⦄ mkFreshN n ⦃⇓ r => ⌜r.Nodup⌝⦄`. Single step: if the counter is `c`, the result is `c` and the new counter is larger than `c`. The authors note this spec is lossy by design: `mkFresh` could add more than 1.
- Specification lemmas are Hoare triples. Register with `@[spec]` or pass to `mvcgen`. A step whose postcondition does not obviously imply the next precondition becomes a VC.
- Advanced note: write non-overflow requirements as ordinary hypotheses of the lemma (`add_spec_hyp`); the VC generator moves pure preconditions into the Lean context anyway ("framing").

## Remaining sections (headings only)

- Monad transformers and lifting (`let mut` as `StateT`, early `return` as `ExceptT`); exceptions (postconditions have separate cases for success and exception); extending `mvcgen` with custom monads through `WP` and `WPMonad` instances; the page uses Aeneas's `Result` monad (with `Error.integerOverflow`) as the example; a proof mode for stateful goals (`⊢ₛ`), adapted from Iris and `iris-lean`.
