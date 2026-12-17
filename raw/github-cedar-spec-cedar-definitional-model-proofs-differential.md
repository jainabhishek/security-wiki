# cedar-spec: Cedar definitional model, proofs and differential-testing code — cedar-policy (raw capture)

> Source: https://github.com/cedar-policy/cedar-spec
> Publisher: Cedar policy (GitHub, AWS-originated; repository generated from an `amazon-archives` template) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://github.com/cedar-policy/cedar-spec · https://raw.githubusercontent.com/cedar-policy/cedar-spec/main/cedar-lean/README.md

## Repository README

- The repository holds a formalization of Cedar (the policy language) and infrastructure for differential randomized testing (DRT) between that formalization and the Rust production implementation in the `cedar` repository.
- Linked background posts: "How we built Cedar with automated reasoning and differential testing" (Amazon Science) and "Lean Into Verified Software Development" (AWS Open Source Blog).
- Structure:
  - `cedar-lean`: the Lean formalization of Cedar, and proofs about it.
  - `cedar-drt`: code for fuzzing, property-based testing, and differential testing.
  - `cedar-policy-generators`: generators for schemas, entities, policies, and requests, built on the Rust `arbitrary` crate.
  - Also present: `cedar-benchmarking`, `cedar-lean-cli`, `cedar-lean-ffi`, `lean-toolchain`, `Dockerfile`, `SECURITY.md`.
- Build the Lean part: install Lean, `cd cedar-lean`, `lake update`, `lake build Cedar`.
- Build DRT: simplest is `docker build . -t cedar_drt` (about 10 minutes). The README says the build "has only been tested on Amazon Linux 2".
- Run DRT: `cargo fuzz run -s none <target>`; list targets with `cargo fuzz list`.
- Apache-2.0 license; 820 commits, 246 stars, 59 forks at capture time.

## cedar-lean README

- Build: `lake update`, `lake build Cedar`. Unit tests: `lake exe CedarUnitTests`. A CLI lives in `cedar-lean-cli`.
- Changing the Lean version means editing three files: `lean-toolchain`, `lakefile.lean` (pin `batteries` and `doc-gen4` to commits that match), and `lake-manifest.json`.
- Key definitions:
  - Definitional engine (`Cedar/Spec/`): `evaluate`, `satisfied`, `isAuthorized`.
  - Definitional validator (`Cedar/Validation/`): `typeOf`, `checkLevel`.
  - Definitional symbolic compiler (`Cedar/SymCC/`): `SymCC.Compiler.compile` and `SymCC.Authorizer.isAuthorized` compile expressions and authorization to SMT terms.
- Verified properties, by file:
  - `Cedar/Thm/Authorization.lean`: a satisfied forbid policy means the request is denied; a request is allowed only if a permit policy is satisfied; no explicit permit means deny; the result does not depend on policy order or duplicates.
  - `Cedar/Thm/Slicing.lean`: with a sound policy slice, authorization gives the same result as with the full policy store.
  - `Cedar/Thm/Typechecking.lean`: a well-typed expression either evaluates to a value of that type or fails with `entityDoesNotExist`, `extensionError`, or `arithBoundsError`. No other error is possible.
  - `Cedar/Thm/Validation/Levels.lean`: for a well-typed expression within entity dereference level `n`, slicing entities at level `n` does not change the result.
  - `Cedar/Thm/SymbolicCompilation.lean`: the SMT term both over-approximates (sound) and under-approximates (complete) the expression; compilation always succeeds on a well-typed expression.
  - `Cedar/Thm/Verification.lean`: verification checks (equivalence, implication, and others) built on the compiler are sound and complete.
- The page does not state the Lean version. `lean-toolchain` at the repository root held only a path (`cedar-lean/lean-toolchain`).
