# Dafny (site) and Dafny Reference Manual — Dafny project (raw capture)

> Source: https://dafny.org/
> Publisher: Dafny project (dafny-lang community) · Date: undated (manual states Dafny 4.0, released February 2023, as "the most recent major version")
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://dafny.org/ · https://dafny.org/latest/DafnyRef/DafnyRef (long manual; read the introduction, the sections on `assume`, `{:axiom}`, `{:verify false}`, body-less lemmas and functions, subset-type witnesses, and the `dafny verify`, `dafny build`, `dafny run`, and `--no-verify` options; skimmed the rest)

## Home page

- Dafny is a verification-aware programming language with native support for specifications and a static program verifier.
- It compiles Dafny code to C#, Java, JavaScript, Go, and Python, "with more to come".
- The ecosystem: several compilers, IDE plugins, an LSP language server, a code formatter, a reference manual, tutorials, books, and industrial experience.
- Language features: mathematical and bounded integers and reals, bit-vectors, classes, iterators, arrays, tuples, generics, refinement, inheritance, inductive and lazily unbounded datatypes, subset types, lambdas, mutable and immutable structures.
- Proof features: bounded and unbounded quantifiers, calculational proofs, lemmas, pre- and post-conditions, termination conditions, loop invariants, and read/write (frame) specifications.

## Reference manual: what matters for trust

- Verification runs on Boogie and the Z3 solver (the manual's introduction).
- Releases: the manual names Dafny 4.0 (February 2023) as the latest major version and notes backward incompatibilities with Dafny 3.
- `assume P;` lets Dafny take `P` as true without proof. If `P` is false, conclusions can be wrong. Dafny emits a warning for every `assume`. Adding `{:axiom}` suppresses the warning and says the user takes responsibility.
- `{:axiom}` on a function or method: the post-condition is assumed without proof, and the body may be omitted. Dafny still checks well-formedness of the specification. `{:verify false}` turns off all those checks and "is not recommended".
- A body-less lemma is an unproven lemma, known as an axiom. The verifier accepts it silently; the compiler complains unless `{:axiom}` or `{:extern}` is present. Calls to a body-less function use only its specification.
- Common mistakes with `{:extern}` and `{:axiom}`: missing `modifies` or `reads` clauses, and forgetting that Dafny functions must be deterministic.
- A subset type needs a witness. A ghost witness through a body-less `{:axiom}` function can hide an empty type. The manual says a wrong witness "introduced an unsoundness".
- `assert P;` is checked by the verifier. `expect P;` is checked at run time by compiler-inserted code. An `expect` placed before the `assert` acts like an `assume` and can hide unsoundness.
- CLI: `dafny verify` runs resolution and verification of each declaration. `dafny build` translates, compiles, and runs verification first unless `--no-verify` is given. `dafny run` builds and runs. Option `--verification-time-limit` exists. `--no-verify` turns off all verification.
- Targets for `dafny build --target:`: `js`, `go`, `py`, and others. The manual notes the C++ and Go back ends have limits.
