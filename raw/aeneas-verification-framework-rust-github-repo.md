# Aeneas, a Verification Framework for Rust — project site and GitHub README (raw capture)

> Source: https://aeneasverif.github.io/ (and the README at https://github.com/AeneasVerif/aeneas)
> Publisher: AeneasVerif organization · Date: undated (live pages, read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` on both pages (condensed). Site page is 3 lines; the README was read in full.

## Site (aeneasverif.github.io)

- Title "Scaling Rust Verification". The AeneasVerif GitHub organization is an umbrella for Rust verification projects.
- Its main project is Aeneas, a toolchain to verify Rust programs in several proof assistants, with Lean as the main backend. Links: GitHub organization and a Zulip chat.

## README (github.com/AeneasVerif/aeneas)

- Aeneas is a verification toolchain for Rust. It translates Rust's MIR into a pure lambda calculus. It works with Charon, which compiles Rust programs to an intermediate representation called LLBC.
- Backends: F*, Coq, HOL4, and Lean. The most mature backends are Lean and HOL4. They support partial functions with extrinsic termination proofs and tactics for monadic programs. An Isabelle backend is wanted.
- Build: OCaml 5 (example 5.3.0), OPAM, Dune. Aeneas needs a Charon clone at the commit named in `./charon-pin`; run `make setup-charon`, then `make`. `make test` and `make verify` run tests and check generated files.
- Usage: run `charon cargo --preset=aeneas` inside the crate to produce an `.llbc` file. Then run `./bin/aeneas -backend {fstar|coq|lean|hol4} [OPTIONS] LLBC_FILE`.
- Lean backend steps: create a Lean package with `lake new`, copy the `lean-toolchain` from `./backends/lean`, and require `aeneas` in `lakefile.lean` or `lakefile.toml`. The README advises pinning a commit hash (`rev`) so later updates do not break the project.
- External definitions (for example the Rust standard library): use `-split-files`. Aeneas writes `FunsExternal_Template.lean`; the user keeps hand-written models in `FunsExternal.lean`. Models can instead be added to the Aeneas library with attributes `rust_type`, `rust_const`, `rust_fun`, `rust_trait`, `rust_trait_impl`, then `make extract-lean-std`.

## Targeted subset and limitations (README)

- Aeneas translates a subset of safe Rust. Work is under way to add separation-logic reasoning for unsafe and concurrent code.
- Open limits on safe Rust: `return` inside nested loops and `break`/`continue` to outer loops; instantiating a generic type with a mutable reference (for example `id(&mut x)`).
- Not supported until the separation-logic work lands: unsafe code and concurrency.
