# lean4checker — Lean FRO, GitHub (raw capture)

> Source: https://github.com/leanprover/lean4checker
> Publisher: Lean FRO (GitHub repository `leanprover/lean4checker`, Apache-2.0; archived by the owner on 2026-03-25) · Date: undated (archived 2026-03-25)
> Captured: 2026-12-16 via `tools/fetch_text.py` (repository page with README; full README read). Condensed paraphrase.

## Status

- Deprecated. The tool is built into Lean and ships with every toolchain as `leanchecker`, starting from v4.28.0. No separate repository is needed.
- Commands in the new README: `lake env leanchecker` (check the project's `.olean` files), `lake env leanchecker Mathlib.Data.Nat.Basic` (one module), `lake env leanchecker --fresh Mathlib` (replay all constants into a fresh environment).

## Original README

- Rechecks a compiled Lean `.olean` file with the Lean kernel. `lake exe lean4checker <module>` replays the module's environment on top of its imports and ensures the kernel accepts every declaration.
- `lake exe lean4checker` with no argument runs in parallel on every `.olean` on the search path, including Lean 4 and all dependencies.
- `--fresh` replays all constants (imported and defined) into a fresh environment. It runs single-threaded and may be much slower.
- The README states it is not an external verifier, because it uses the Lean kernel itself. Its use is to detect "environment hacking": metaprogramming that builds an inconsistent Lean `Environment`.
