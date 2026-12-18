# facebookresearch/code-proof — Meta (raw capture)

> Source: https://github.com/facebookresearch/code-proof
> Publisher: Meta (GitHub) · Date: 2026-12 (repository; no exact date on page)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). README only; skill files and PINS.toml were not read.

## What it is

- An agent skill to "find bugs in real code with Lean 4, and prove their absence in C". It honors Tony Hoare (1934-2026).
- Rule from the README: every report states the lane used, the scope of the theorem, and what stayed unchecked. Never call code "verified" or "guaranteed" without those limits.

## Three lanes

| Lane | Goal | Method | Languages | Time | Interaction |
|---|---|---|---|---|---|
| breeze | find bugs | encode a few functions in a small imperative Lean model, log each simplification in `LEDGER.md`, prove or refute the spec, replay counterexamples on the real code | any | minutes | low, autonomous |
| flight | find bugs across many functions and protocols | translate code mechanically into a Lean semantics tested against the language's compiler or interpreter; prove functions equal to Lean models; prove or refute multi-function properties with Leanified Hoare Logic (LHL) | any (15 bootstrapped semantics) | days to weeks | pauses for property approval and semantics extensions |
| cert | prove absence of bugs | extract C into CompCert's formal C semantics (`Csem`); prove absence of undefined behavior, postconditions, or any-client library contracts in Lean | C only, Linux x86_64 | days to weeks | pauses for assumptions and proof gaps |

- What a theorem guarantees: breeze and flight mainly find bugs. A replayed counterexample proves a real bug. A proof holds only as far as the encoding (breeze) or tested semantics (flight) matches the real code.
- Cert proves absence of undefined behavior in `Csem`, plus the stated spec, for the extracted C file. Trusted base: the Lean port of `Csem`, libc specs, the C front end, the theorem statement, and any "SafeC" edits. Not covered: signed overflow (wraps in `Csem`), termination, stack overflow, unmodelled concurrency, compiler binaries.
- The 15 shipped flight languages: C, C++, C#, Erlang, Go, Hack, Java, JavaScript, Kotlin, OCaml, PTX, Python, Rust, Swift, TypeScript. They are "bootstrapped examples, not complete language specs"; the agent extends them on a `dev` branch and checks them against each language's pinned compiler or interpreter.
- Components: breeze's Lean package comes from leanified-hoare-logic; cert's verifier from proofcert; `skills/code-proof/PINS.toml` records each commit.

## Install

- Claude Code: `/plugin marketplace add facebookresearch/code-proof`, then `/plugin install code-proof@code-proof`.
- Other harnesses (Claude Code, Codex, pi, Cursor, Gemini CLI, GitHub Copilot, OpenCode): `npx skills add facebookresearch/code-proof` (`-g` for every project, `-a <agent>` for one). Also `gh skill install facebookresearch/code-proof code-proof`, or `bash install.sh`.
- Example prompts: "Use the code-proof skill in breeze lane to check parse_header in src/parser.c against its docstring"; the flight and cert lanes work the same way.
- Requirements: bash, python3 3.11+, git, jq, Lean via elan (toolchain in `skills/code-proof/semantics/lean-toolchain`). Flight needs network on first use (Lake fetches Mathlib and FloatLib), a pinned reference compiler such as clang, and Go for statement-pinning tools. Cert needs Linux x86_64, gcc, and rustc.

## Output

- Breeze writes `.code-proof/breeze/<name>/` with `REPORT.md`, `LEDGER.md`, `Verify.lean`, and native `difftest/` and `replay.*` scripts. Example report: `retry_count` returns `max_attempts + 1` when `failures >= max_attempts`; Lean theorem `retry_count_not_ok` passed `breeze_check.py` (no `sorry`, standard axioms only); 67 of 67 native inputs agreed with Python; not covered: termination.
- Flight writes `.code-proof/flight/` with translations, models, proofs, `STATUS.md`, and `TRUST.md`. Cert writes `.code-proof/cert/` with C extraction, specs, proofs, non-vacuity witnesses, `C_MODIFICATIONS.md`, and `./check.sh` (checks `lake build`, no `sorry`, axioms, kernel replay, re-extraction).

## Security and local execution

- Lean runs code at compile time (`#eval`, macros), and breeze and flight compile and run the checked code with small local drivers (`cc`, `rustc`, `python3`). The skill has no sandbox. The README says to rely on the harness's Bash permission prompts and to run untrusted code in a disposable worktree or container.
- `audit.sh` and `breeze_check.py` reject `sorry`, extra axioms, and shortcuts in accepted proofs after Lean compiles the file.
- Files go under `.code-proof/` in the target checkout, Lean caches inside the skill folder, and `~/.cache/`. The source is not modified. No telemetry; network only for Lake fetches.
- License: Apache-2.0, except `proofcert/` files derived from CompCert 3.17 (LGPL 2.1 or later). Related: leanified-hoare-logic, proofcert, lean-compcert (a full Lean 4 port of CompCert 3.17, x86-64).
