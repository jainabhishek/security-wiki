---
title: Rust verification
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [rust, formal-verification, verus, kani, aeneas]
---

# Rust verification

> Rust verification means proving properties of Rust code with a tool: that `unsafe` code has no undefined behavior, that code never panics, or that code matches a specification.

## Definition

Rust verification covers several tools. They prove different things, and none of them proves "the program is secure".

- **Kani** is a model checker. You write a proof harness that looks like a unit test. Kani runs it on symbolic inputs and returns "proved", "counterexample", or "out of resources" ([[kani-rust-verifier]]). It checks undefined behavior (UB), panics, overflow, and assertions by default, with no annotations ([[arxiv-kani-model-checker-rust]]). It compiles Rust MIR to the CBMC checker ([[arxiv-kani-model-checker-rust]]). Loops are unrolled to a bound, so a result without loop contracts is a bounded result ([[cbmc-bounded-model-checking-software]]).
- **Verus** is a static verifier. You write `requires` and `ensures` specifications in Rust syntax. Verus sends the conditions to the Z3 solver ([[verus-tutorial-reference]]). Its main aim is full functional correctness of low-level systems code ([[verus-tutorial-reference]]).
- **Aeneas with Charon** translates safe Rust into a pure functional model. Charon reads the compiler's MIR and writes an `.llbc` file ([[aeneas-charon]]). Aeneas turns that file into F*, Coq, HOL4, or Lean code, and Lean is the main backend ([[aeneas-verification-framework-rust-github-repo]]). You then prove lemmas about the model ([[arxiv-aeneas-rust-verification-functional-translation]]).
- **Anneal** (Google) checks Rust, including `unsafe` code, against Lean 4 specifications ([[google-anneal-formal-verifier-rust-built-lean-4]]). Its README calls it alpha software ([[google-anneal-formal-verifier-rust-built-lean-4]]).
- **Miri** is not a prover. It runs concrete inputs and finds UB such as aliasing violations and data races, which Kani does not check ([[arxiv-verifying-rust-standard-library]]).
- **Aristotle** (Harmonic) is a commercial prover. Harmonic says it now supports Rust ([[harmonic-aristotle-expands-rust]]).

The word "verified" needs a scope every time: the tool and version, the property, the code, and the assumptions ([[arxiv-verifying-rust-standard-library]]). See [[formal-verification]] and [[specification-gap]].

## Why it matters

Rust removes many memory errors, but the standard library still holds much `unsafe` code that testing (including Miri) checks and static proof does not ([[arxiv-verifying-rust-standard-library]]). AWS reports about 35K functions in the standard library, about 7.5K of them `unsafe` ([[aws-verify-safety-rust-standard-library]]). The same post reports 57 soundness issues and 20 CVEs in three years ([[aws-verify-safety-rust-standard-library]]). The later peer-reviewed paper reports over 74 soundness bugs and 18 CVEs, as of March 2026 ([[arxiv-verifying-rust-standard-library]]).

Google reports that memory safety bugs fell below 20% of Android vulnerabilities in 2025, and that about 4% of its Rust code sits in `unsafe` blocks ([[google-rust-android-move-fast-fix-things]]). That is a `vendor-measured` result. It shows that `unsafe` code is a small but real hot spot, and proof tools aim at that spot.

Tools find bugs that tests and fuzzers miss. In s2n-quic, a fuzzer ran 16,777,216 executions with no failure on `try_fit`. Kani found the failing assertion in 20 seconds ([[arxiv-kani-model-checker-rust]]). In Firecracker, Kani found a rate-limiter rounding error and a guest-triggered boot panic ([[arxiv-kani-model-checker-rust]]).

Proofs also fail quietly. A study of 2,005 bounded-model-checking artifacts found specification errors in 35 harnesses, and 34 of them still passed ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]). A green run covers only the properties, bounds, and models that the harness states.

## What to do

1. **Count your `unsafe` code and require a `// SAFETY:` comment on each block.** Name a reviewer who knows `unsafe` Rust. The standard library campaign found wrong `SAFETY` comments, missing `unsafe` annotations, and wrong panic documentation ([[arxiv-verifying-rust-standard-library]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[google-rust-android-move-fast-fix-things]]).
2. **Run Miri in CI next to any proof tool.** Kani does not check aliasing rules or data races. Miri does, on concrete inputs ([[arxiv-verifying-rust-standard-library]]).
3. **Add Kani harnesses for functions that contain `unsafe` code or parse untrusted input.** Start with `cargo kani`. Use `kani::any()` for inputs and `kani::assume()` for preconditions ([[arxiv-kani-model-checker-rust]], [[kani-rust-verifier]]). Reported CI runtimes run from under 1 minute to about 69 minutes, most under 25 minutes ([[arxiv-kani-model-checker-rust]]).
4. **Pin the Kani version in CI.** Kani ships monthly and follows Rust nightlies ([[kani-rust-verifier]]). The CBMC engine under Kani also changes defaults between versions: CBMC 6 turned on UB checks by default ([[cbmc-bounded-model-checking-software]]). A team that stays on CBMC 5.95.1 misses the new defaults ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]).
5. **Record the scope of every Kani result.** Write down the unwinding bounds, input types, stubs, and properties checked ([[arxiv-lessons-learned-so-far-community-effort-verify]], [[cs-verifying-dynamic-trait-objects-rust]]). Treat "out of resources" as "not proved" ([[kani-rust-verifier]]).
6. **Test each harness for vacuity.** Check that the assertions can fail (mutation testing) and that the assumptions still allow some input ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]).
7. **Write safety conditions of `unsafe fn` as contracts, not only as comments.** Use Kani function contracts. Add `stub_verified` so callers do not re-check loops ([[arxiv-kani-model-checker-rust]], [[arxiv-verifying-rust-standard-library]]). State conditions that cause UB as checks inside the function, not as postconditions ([[arxiv-lessons-learned-so-far-community-effort-verify]]).
8. **Use Verus for a few small, critical modules that need functional proofs.** Examples are an authorization rule or an allocator. Plan for proof code that is 3.9 to 13.3 times the size of the code ([[acm-verus-practical-foundation-systems-verification]]). AWS reports an IAM proof that an explicit Deny beats any Allow ([[aws-formally-verifying-authorization-decisions-verus]]). Run Verus in CI ([[acm-verus-practical-foundation-systems-verification]]).
9. **Use Aeneas and Lean for safe-Rust code with a written standard**, such as a crypto algorithm. Pin the Charon version, the Aeneas `rev`, the Rust toolchain, and the Lean version together. Keep hand-written models of external functions under version control and review them as trusted assumptions ([[aeneas-verification-framework-rust-github-repo]], [[aeneas-charon]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]).
10. **Commit `Cargo.lock`.** Old code then still builds, and a later analysis can re-check it ([[arxiv-charon-analysis-framework-rust]]).
11. **Let an AI agent write proofs only behind mechanical gates.** Accept verifier output, an unchanged specification, an unchanged axiom list, and a whole-crate re-check. Reject new `admit` or `assume` ([[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-autoverus-automated-proof-generation-rust-code]]). Treat AI-written contracts as drafts that the checker can reject ([[arxiv-kani-model-checker-rust]]).
12. **Do not use Anneal output as a correctness claim yet.** Use it to find bugs, and read its receipt and trusted-base log ([[google-anneal-formal-verifier-rust-built-lean-4]]).
13. **Treat vendor "proved" claims as claims.** Ask for the specification, the assumptions, and the checker ([[harmonic-aristotle-expands-rust]], [[aws-formally-verifying-authorization-decisions-verus]]).

## Evidence

- `peer-reviewed`: Verus at SOSP 2024 ([[acm-verus-practical-foundation-systems-verification]]); the Aeneas translation ([[arxiv-aeneas-rust-verification-functional-translation]]); Kani at ASE 2026 ([[arxiv-kani-model-checker-rust]]); Kani and dynamic dispatch, ICSE-SEIP 2022 ([[cs-verifying-dynamic-trait-objects-rust]]); the standard library campaign at NFM 2026 ([[arxiv-verifying-rust-standard-library]]); AutoVerus at OOPSLA 2025 ([[arxiv-autoverus-automated-proof-generation-rust-code]]). In all of them the authors measure their own tools on their own case studies.
- `preprint`: the Kani coverage study ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]), the lessons paper ([[arxiv-lessons-learned-so-far-community-effort-verify]]), the Rust-to-Lean pipeline ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]), the SymCrypt report ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]), CryptoProver ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]), and Charon ([[arxiv-charon-analysis-framework-rust]]).
- `docs`: Kani, Verus, Aeneas, Charon, and Anneal documentation. These describe behavior of live pages with no version numbers ([[kani-rust-verifier]], [[verus-tutorial-reference]], [[aeneas-verification-framework-rust-github-repo]], [[aeneas-charon]], [[google-anneal-formal-verifier-rust-built-lean-4]]).
- `vendor-claim`: AWS on IAM ([[aws-formally-verifying-authorization-decisions-verus]]), Harmonic ([[harmonic-aristotle-expands-rust]]), and the AWS launch post ([[aws-verify-safety-rust-standard-library]]). Google's 1000x figure is `vendor-measured` from one near-miss bug ([[google-rust-android-move-fast-fix-things]]).
- No tool chain is itself formally verified. The Verus trusted base is the specifications, Verus, the solvers, and the Rust compiler ([[acm-verus-practical-foundation-systems-verification]]). The Kani trusted base is the MIR translation, CBMC, and the solver ([[cs-verifying-dynamic-trait-objects-rust]]). Rust has no ratified formal specification ([[arxiv-verifying-rust-standard-library]]).

## Tools and standards

- [[verus]], [[kani]], [[cbmc]], [[aeneas]], [[lean]], [[fstar-and-hacl-star]], [[rocq]]
- [[cedar]] uses Lean models with differential testing ([[arxiv-built-cedar-verification-guided-approach]]).
- [[aws]], [[microsoft]], [[google]], [[harmonic]], [[aristotle]]
- The standard library fork is the shared benchmark ([[kani-verify-rust-std-lib-repo]]).

## Related concepts

- [[formal-verification]], the umbrella page.
- [[memory-safety]]: why Rust helps, and what `unsafe` leaves open.
- [[specification-gap]]: a proof covers only its specification.
- [[proof-trust-base]]: what you trust when a Rust proof passes.
- [[ai-assisted-formal-verification]]: agents that write Rust proofs.
- [[verified-cryptography]]: the main production use of Rust proofs.
- [[fuzzing]] and [[static-analysis]]: cheaper checks to run first.

## Contradictions / open questions

- **Standard library soundness counts.** AWS reports 57 soundness issues and 20 CVEs in three years ([[aws-verify-safety-rust-standard-library]], 2024-11-20). The NFM 2026 paper reports over 74 soundness bugs and 18 CVEs, as of March 2026 ([[arxiv-verifying-rust-standard-library]], 2026-06-16). The periods differ. The lessons paper says "over 20 CVEs" with no list ([[arxiv-lessons-learned-so-far-community-effort-verify]], 2025-10-01). Use the later scoped count.
- **Challenge counts and rewards.** The lessons paper counts 27 challenges and 9 solved, with rewards of 5,000 to 25,000 USD ([[arxiv-lessons-learned-so-far-community-effort-verify]], v3 of 2025-10-26). The NFM paper says 29 challenges as of March 2026 ([[arxiv-verifying-rust-standard-library]]). The repository README shows rewards of 10,000 and 20,000 USD in the 17 rows read ([[kani-verify-rust-std-lib-repo]], read 2026-12-16).
- **Approved tools.** The NFM paper runs four tools in CI: Kani, ESBMC, VeriFast, and Flux ([[arxiv-verifying-rust-standard-library]]). The README lists five, adding KMIR, and the book adds RAPx ([[kani-verify-rust-std-lib-repo]]). The 2024 AWS post named seven candidates, including Verus and Aeneas ([[aws-verify-safety-rust-standard-library]]).
- **Kani bug count.** The Kani paper says six new bugs in its abstract and eleven in its contributions and Table 2 ([[arxiv-kani-model-checker-rust]], 2026-07-01). Use Table 2.
- **Kani limits.** The docs page names no loop bounds and no CBMC back end ([[kani-rust-verifier]]). The paper and the CBMC page state that results are bounded without loop contracts ([[arxiv-kani-model-checker-rust]], [[cbmc-bounded-model-checking-software]]).
- **What Aeneas can take.** The README lists no `unsafe` code, no concurrency, and some loop forms as limits ([[aeneas-verification-framework-rust-github-repo]], read 2026-12-16). The pipeline paper adds that generic code with trait bounds and external-crate calls need a hand-made monomorphic model crate ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], 2026-05-28). Microsoft says it proves the SymCrypt Rust "as written" ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], 2026-07-13). The scope of "as written" is not stated.
- **Charon trust.** The Charon README claims its translation is "well-tested" and gives no numbers. Its manual lists a known unsoundness (issue 583) that this wiki has not read ([[aeneas-charon]]).
- **Memory-safety density.** Google estimates Rust at 0.2 vulnerabilities per million lines against about 1,000 for C and C++. The Rust figure rests on one bug ([[google-rust-android-move-fast-fix-things]], 2025-11-13). No source here tests this with a controlled experiment.
- **Open:** the sources give no measured rate of `unsafe` bugs that Kani or Verus catch in typical company code. Contract coverage is low: 3.98% of `core` and 1.4% of `std` functions in the lessons paper ([[arxiv-lessons-learned-so-far-community-effort-verify]]).

## Appears in

[[acm-verus-practical-foundation-systems-verification]], [[aeneas-charon]], [[aeneas-verification-framework-rust-github-repo]], [[arxiv-aeneas-rust-verification-functional-translation]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-charon-analysis-framework-rust]], [[arxiv-kani-model-checker-rust]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[arxiv-verifying-rust-standard-library]], [[aws-formally-verifying-authorization-decisions-verus]], [[aws-verify-safety-rust-standard-library]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[cbmc-bounded-model-checking-software]], [[cs-verifying-dynamic-trait-objects-rust]], [[google-anneal-formal-verifier-rust-built-lean-4]], [[google-rust-android-move-fast-fix-things]], [[harmonic-aristotle-expands-rust]], [[kani-rust-verifier]], [[kani-verify-rust-std-lib-repo]], [[lean-fro-year-4-part-1-roadmap]], [[lean-fro]], [[lean-scalable-software-verification-lean-4]], [[lean-theorem-proving-industry-lean]], [[lean-verifying-imperative-programs-mvcgen]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[verus-tutorial-reference]], [[arxiv-built-cedar-verification-guided-approach]]
