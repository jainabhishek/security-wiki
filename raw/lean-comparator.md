# Lean `comparator` (trusted judge for Lean proofs) — Lean FRO, GitHub (raw capture)

> Source: https://github.com/leanprover/comparator
> Publisher: Lean FRO (GitHub repository `leanprover/comparator`, Apache-2.0; archived by the owner on 2026-10-20) · Date: undated (archived 2026-10-20)
> Captured: 2026-12-16 via `tools/fetch_text.py` (repository page with the README; full README read). Condensed paraphrase.

## Status

- Deprecated. The project merged into Lean core in release v4.35.0 as `lake comparator` and `lake check`. The README tells users to migrate to those, because only they get further security and performance fixes.

## What it is

- A trustworthy judge for Lean proofs. A challenger writes `Challenge.lean` with a theorem (for example `todo1`) that has `sorry`. A solver supplies `Solution.lean` with the same statement and a real proof. Comparator checks that the solution proves the same statement.
- Config (JSON): `challenge_module`, `solution_module`, `theorem_names`, `permitted_axioms` (for example `propext`, `Quot.sound`, `Classical.choice`), optional `definition_names`, and optional `external_kernels`.
- Needs: a Lean install, `landrun` (a Linux sandbox, built from `main`), `lean4export` (version matching the project's Lean), and optionally `nanoda`. Paths can be set with `COMPARATOR_LANDRUN`, `COMPARATOR_LEAN4EXPORT`, `COMPARATOR_NANODA`.
- Command shape: run under `systemd-run --property=RestrictAddressFamilies=~AF_UNIX --user --pty ...` with `lake env path/to/comparator path/to/config.json`.

## Guarantee, and its stated assumptions

If the command succeeds, every listed theorem in `Solution`: proves the same statement as in `Challenge`; uses no axioms beyond `permitted_axioms`; and is accepted by the Lean kernel. Assumptions the README lists:
- The imports of `Challenge.lean` and the `lakefile` are controlled by you or trustworthy.
- You did not compile `Solution` or other adversarial files earlier in that environment (it could tamper with the challenge).
- `landrun` and `lean4export` are in `PATH`, and `landrun` works and the solution does not exploit a `landrun` sandbox escape.
- The Lean kernel is correct (with `external_kernels`, at least one of the Lean kernel or the external kernels is correct).
- You do not run it as a privileged user.
- The trusted base of `landrun` includes the OS and hardware. The `systemd-run` guard covers a `landrun` vulnerability the README says Linux 7.1 will fix.
- Downloading a Mathlib cache is acceptable only if you trust the cache. A fully pre-built `.lake` directory avoids rebuilding `Solution`.

## Extra kernels and definition holes

- `external_kernels` maps a name to a command; Comparator passes an export file (`export.ndjson`) to it. `enable_nanoda: true` is a legacy switch.
- Definition holes (a sorried `def` the solver fills in): Comparator checks name, type, universe levels, safety level, axioms, and type checking. It warns that such challenges can be gamed (for example defining a `Prop` as the conjecture itself), so a further verifier, possibly human, must check them.

## Internals

- Policy: do not load `.olean` files (they are memory-mapped and dereferenced, a possible attack path).
- Steps: build `Challenge` and run `lean4export` in `landrun` sandboxes (read access to the whole file system, write access to `/dev` and the `.lake` directory); repeat for `Solution`; verify that declarations used in the theorem statements match between the two environments (including `Init`); verify axioms; replay the `Solution` environment into the kernel.
- Origin: built by Lean FRO with feedback from the AIMO team, to support trustworthy evaluation of LLM Lean proofs on Kaggle.
