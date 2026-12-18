# Postmortem for Kernel Soundness Bug #14576 — Leonardo de Moura (raw capture)

> Source: https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/
> Publisher: Leonardo de Moura (Lean FRO Chief Architect; Distinguished Scientist at AWS), personal blog · Date: 2026-08-01
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole post read). Condensed paraphrase.

## What happened

- The bug (`leanprover/lean4` issue 14576) was reported and fixed in the week of 2026-07-27.
- 2026-07-25: Ramana Kumar published a `sorry`-free "disproof" of the Collatz conjecture, made with AI help. It is not a valid proof: it exploits a bug in the kernel's handling of nested inductive types.
- 2026-07-28: Kiran Gopinathan reduced it to a small proof of `False` and opened issue 14576. The Lean team pushed a fix one hour after the report (PR 14577). Joachim Breitner reviewed it and suggested improvements; it was merged. The post says new patch releases are out.
- Cause: when the kernel eliminates a nested occurrence under an inductive type `T` with parameters `Ds`, and those parameters are phantom (not in constructor fields), they vanish from the generated auxiliary type and so escape type checking. An ill-typed argument in that position can make the kernel accept a proof of `False`.
- Reach: only through metaprogramming that sends the inductive declaration straight to the kernel. The frontend checks the arguments and catches the bad term. De Moura calls this an implementation bug, not a hole in Lean's meta-theory.

## Why nanoda did not catch it

- The Collatz repository also passed a week-old version of nanoda, the main external checker (an independent kernel written in Rust by Chris Bailey).
- Two unrelated bugs were involved. The official kernel missed a check in nested inductive support. Nanoda checked that spot but did not verify the type name in a projection node. That nanoda bug was reported by Jeremy Chen and fixed a week before the Lean bug was reported. The proof was built so the expression the Lean kernel never inspects was one the old nanoda accepted.
- Ramana Kumar believes the timing was a coincidence but cannot rule out that the model saw the nanoda report. Breitner suggests the coincidence comes from strong models being able to find such bugs.
- Consequence: checking with an independent kernel still works, because it took two distinct bugs in two implementations, but users need current versions of both. `lean4lean` is affected by the kernel bug because its handling of inductives is a port of the reference implementation.

## Verification

- Mario Carneiro's `lean4lean` is a Lean formalization of Lean's type theory with a proof that the kernel implements it. The work is ongoing, the consistency proof does not yet cover inductive types, and the implementation under verification had the same bug. The bug would have surfaced when verification of that part was finished.

## On removing metaprogramming

- De Moura rejects the suggestion to remove or restrict metaprogramming. The elaborator is untrusted by design. An attacker can also write `.olean` files directly or change memory. The kernel must reject ill-typed declarations on its own, in its own process.

## What the FRO is doing

- Regression tests for the exploit and a related non-uniform-parameter case (from Arthur Adjedj) are in the Kernel Arena (arena.lean-lang.org).
- Follow-up PR 14582 makes the kernel check that parameters of a nested occurrence behave as parameters, instead of only re-type-checking them.
- Daniel Selsam at OpenAI helped with a cybersecurity-specialized AI and found other kernel programming mistakes. All are fixed, and nanoda caught all of them. They are also reachable only through metaprogramming. PRs 14607, 14608, 14609, 14613, 14615, 14616.
- Hardened kernel invariants: PRs 14621, 14631, 14632.
- `comparator.live` now runs nanoda by default; nanoda is tracked daily so `lean-eval` and Comparator stay current.
- The FRO is supporting experts who can find more bugs, build new kernels, and work on verified kernels.
