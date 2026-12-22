# Charon (MIR extractor for Rust) — AeneasVerif (raw capture)

> Source: https://github.com/AeneasVerif/charon
> Publisher: AeneasVerif (GitHub) · Date: undated (repository page; no release date shown)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://github.com/AeneasVerif/charon · https://aeneasverif.github.io/charon/manual/what_charon_does_for_you.html · https://aeneasverif.github.io/charon/manual/limitations.html

## Repository page (GitHub README)

- Charon (pronounced "Ka-ron") extracts the MIR (the Rust compiler's mid-level intermediate representation) of a Rust crate. It fills in gaps that the compiler's own representations leave.
- One call to `charon cargo`, run inside the crate, works like `cargo build`. It writes a `crate_name.llbc` file.
- The file holds the complete MIR of the crate and its dependencies, plus type definitions, trait definitions, trait implementations, and other semantic information.
- The `charon-lib` Rust crate reads the file: `serde_json::from_reader::<charon_lib::export::CrateData>(file)`. OCaml bindings are in the `charon-ml` folder.
- Purpose: centralize the work of getting information out of `rustc` internals. Charon targets semantic analyses, not syntactic ones such as lints.
- Status: "beta software". It works for many crates and its translation is "well-tested". It has open bugs, thin documentation, and planned breaking API changes.
- Install: `nix run github:AeneasVerif/charon`, or install `rustup` and run `make build-charon-rust`; the binary lands in `bin/charon`. The OCaml library needs OCaml (4.14.0 used; OCaml 5 works) and `opam install . --deps-only --with-test`. `make` builds both; `make test` runs the tests.
- Repository facts shown: Apache-2.0 license, 5,812 commits, 553 stars, 91 forks, topics include `formal-verification` and `static-analysis`. The tree has an `AGENTS.md` and a `.claude/skills/bump-rustc` folder.
- Discussion happens on Zulip (aeneas-verif.zulipchat.com). Manual: aeneasverif.github.io/charon/manual/.

## Manual: what Charon does for you

Charon does these jobs once so each tool does not repeat them (the page marks each item "TODO: explain"):

- Trait resolution: it tracks how each trait bound was proved.
- It rebuilds expressions from the many constant representations.
- It hides the difference between early-bound and late-bound lifetime variables.
- Default methods that an impl block does not override appear as normal methods.
- Closures become normal structs that implement the `Fn*` traits.
- VTables become normal structs stored in statics.
- Drop glue is represented through the `Destruct` trait.
- It applies post-processing passes to make the output easier to use.

## Manual: limitations

- Beta software: poorly documented, does not support all Rust features, breaking changes planned.
- Planned breaking changes: issue 287, issues labelled `S-representation`, and the name matcher (issue 319).
- Known unsoundness: tracked in issue 583.
- Unsupported Rust features: tracked in issue 142.
- Missing in the output: lifetimes of captured closure variables (issue 1040), precise lifetimes for higher-ranked trait predicates (issue 1143), lifetimes inside function bodies (not planned).
- By design: the output keeps little syntax (scopes, and the difference between `loop`, `while`, and `for`, are lost). Trait solving cannot run on the output.
