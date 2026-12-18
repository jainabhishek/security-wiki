# Validating a Lean Proof — The Lean Language Reference (raw capture)

> Source: https://lean-lang.org/doc/reference/latest/ValidatingProofs/
> Publisher: Lean FRO (lean-lang.org, Lean Language Reference, "latest") · Date: undated; the page links to the 4.37.0 reference and mentions Lean 4.28.0, 4.29.0, and 4.35.0
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). The whole page was read.

## Purpose

- The section tells readers how to check that a Lean proof is valid. The right check depends on whether the proof attempt is "honest" (benign mistakes and bugs in proofs or meta-code are possible) or "malicious" (code that goes out of its way to mislead, exploit bugs, or compromise the system).
- The page counts un-reviewed AI-generated proofs and programs as malicious in this sense. It says the `unsafe` marker on API functions has nothing to do with whether an API can be misused dishonestly. Using `debug.skipKernelTC` counts as dishonest.
- Two questions stay separate: "does the theorem have a valid proof" and "what does the theorem statement mean". Lean can show that a statement is proved, not that it is the intended statement.
- If a proof may be malicious, the page recommends always using `comparator`.

## Escalating checks

1. Blue double check marks (editor gutter in VS Code; or `lake build Module` with no errors or warnings).
   - Means: the statement elaborated and the kernel accepted a proof from the definitions, theorems, and axioms in the file and its imports.
   - Trust needed: the formal statement matches its informal meaning; the authors of imported libraries are honest and declared no unsound axioms.
   - Guards against: incomplete proofs, explicit `sorry` in the current theorem, honest bugs in meta-programs and tactics, proofs still being checked.
2. Print axioms: add `#print axioms thmName` and check that only `propext`, `Classical.choice`, `Quot.sound` appear.
   - `sorryAx` means `sorry` or an incomplete proof somewhere in the dependencies. An axiom with `_native` in its name means native evaluation. Any other axiom means a custom axiom, so the theorem holds only relative to it.
   - The blue marks can appear even when dependencies use `sorry`; this check catches that.
3. Re-check with `lean4checker`: run `lake build`, then `lean4checker --fresh` on the module with the theorem.
   - It replays declarations stored in `.olean` files through the kernel. It trusts that the `.olean` files are structurally correct.
   - Guards against bugs in Lean's handling of kernel state (parallel proof processing, imports) and meta-programs that add unchecked theorems.
   - Limit: it reads `.olean` files without checking their format, so crafted invalid files can fool it. Meta-code can run arbitrary actions, so building a hostile library without protection can compromise the machine.
   - Advice: run it in CI. The `lean-action` GitHub Action does this with `lean4checker: true`. Without `--fresh`, it can check only some modules.
4. Gold standard: `comparator` plus external checkers, for high-risk cases (proof marketplaces, high-reward competitions, unaligned AI).
   - A trusted "challenge" Lean file holds the theorem statements; each proof and each needed definition is `sorry`. Everything it imports must be trusted or checked by hand.
   - The submitter supplies a solution file. `lake comparator` judges it. In a malicious setting always pass `--paranoid`, which checks with several independently written kernels.
   - A pass establishes: statements match exactly (notation tricks are caught); all configured kernels accept the proofs (injecting theorems around the kernel is caught); no axioms beyond the permitted ones.
   - The proof is built in a sandbox. The proof term is exported in a serialized form and validated outside the sandbox.
   - Protects also against: actively malicious proofs and an implementation bug in some but not all checkers.
   - Kernels listed: the official Lean kernel; the verified kernels `con-leche` (Lean) and `con-ron` (Rust); `lean4lean` (independent, partly verified, in Lean); `nanoda` (independent, Rust). The Lean Kernel Arena lists more checkers.

## Remaining issues after `comparator`

- Soundness of Lean's logic; correctness of the `comparator` plumbing; security of its sandbox; no bug that affects all used checkers at once; no human error or misleading statement in the trusted challenge file; all requirements for `comparator` met.
- If a statement may not mean what it seems, inspect it and all definitions, especially custom notation and type classes. Some external checkers print raw terms that notation changes cannot affect.

## Native evaluation: `Lean.trustCompiler` (up to Lean 4.28.0)

- `decide +native` and direct use of `Lean.ofReduceBool` run compiled code and let the kernel trust the result. They can make invalid proofs if native evaluation and kernel evaluation disagree. Every `implemented_by` or `extern` attribute in a library becomes part of the trusted base.
- All such uses showed as the axiom `Lean.trustCompiler` in `#print axioms`. `lean4checker` and `comparator` cannot check such proofs, because they lack the Lean compiler. For that level of checking, avoid native evaluation.
- Since Lean 4.29.0, `decide +native` and `bv_decide` add one dedicated axiom for each native computation. The `Lean.trustCompiler` machinery was removed in Lean 4.35.0. Tactics such as `bv_decide` are generally trustworthy, with a larger but fixed and vetted trusted base.
- The page also embeds the docstring of `decide` with options `+revert`, `+kernel`, `+native`. `+kernel` reduces with the kernel; `+native` uses `#eval` and admits the result by axiom.
