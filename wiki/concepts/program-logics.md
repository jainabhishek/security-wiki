---
title: Program logics (Hoare logic and separation logic)
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [hoare-logic, separation-logic, weakest-precondition, formal-verification]
---

# Program logics (Hoare logic and separation logic)

> Rules for proving that a program meets a specification: Hoare logic reasons about what holds before and after code, and separation logic adds rules for memory that code owns.

## Definition

**Hoare logic.** A Hoare triple `⦃ P ⦄ prog ⦃ Q ⦄` says: if the precondition `P` holds before the program runs, the postcondition `Q` holds after. Triples compose. Given `⦃P⦄ stmt1 ⦃Q⦄` and `⦃P'⦄ stmt2 ⦃Q'⦄`, if `Q` implies `P'`, the sequence satisfies `⦃P⦄ ... ⦃Q'⦄` ([[lean-verifying-imperative-programs-mvcgen]]). The logic traces to Floyd, Hoare, and Dijkstra ([[andtruth-blog-ground-truth-what-program-verification]]).

**Weakest precondition.** The weakest precondition `wp⟦prog⟧(Q)` is the weakest `P` that guarantees `Q`. To prove that `Q` always holds, show that the weakest precondition is `true` ([[lean-verifying-imperative-programs-mvcgen]]).

**Verification condition (VC) generator.** A tool walks the code and turns each contract, assertion, and loop into a logical goal. A solver or tactic then closes the goals. Lean's `mvcgen` ([[lean-verifying-imperative-programs-mvcgen]]), Frama-C WP with ACSL contracts ([[frama-c-documentation]]), Dafny ([[dafny-dafny-reference-manual]]), and Verus ([[verus-tutorial-reference]]) all work this way.

**Loop invariant.** A statement that holds at the start of every loop iteration. The user supplies it in `mvcgen`, Frama-C WP, and Dafny ([[lean-verifying-imperative-programs-mvcgen]], [[frama-c-documentation]], [[dafny-dafny-reference-manual]]). Sergey's worked example uses Turing's 1949 factorial routine ([[andtruth-blog-ground-truth-what-program-verification]]).

**Separation logic.** A flat memory model needs a quadratic number of disjointness constraints. Separation logic removes them. Iris extends it, and concurrent separation logic covers locks and threads ([[andtruth-blog-ground-truth-what-program-verification]]). Its main tools in the sources are:

- **Verifiable C (VST).** A separation-logic program logic for C in Rocq. The project page says it is proved sound against CompCert C semantics ([[princeton-verified-software-toolchain]]).
- **MachCSL.** Concurrent separation logic (Iris) adapted to reason about RISC-V hardware at sub-instruction level ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- **Pulse (in F\*).** Concurrent separation logic that extracts to plain C. The F* page shows a loop invariant and fractional permissions ([[fstar-lang-f]]).
- **VeriFast.** A separation-logic tool used on the Rust standard library. It checks the absence of all undefined behavior (UB), including aliasing, for the functions it covers ([[arxiv-verifying-rust-standard-library]], [[arxiv-lessons-learned-so-far-community-effort-verify]]).

**Rust shortcuts.** Rust's ownership types remove most memory reasoning, so Verus and Aeneas skip separation logic for safe code ([[acm-verus-practical-foundation-systems-verification]], [[arxiv-aeneas-rust-verification-functional-translation]]). The Aeneas repository says separation-logic work will add `unsafe` code and concurrency ([[aeneas-verification-framework-rust-github-repo]]).

## Why it matters

Program logics are the reasoning rules under most proofs of code. Four reasons matter for security work:

- **They define what a theorem says.** A Hoare triple states a precondition and a postcondition. Everything the triple does not state is outside the proof ([[specification-gap]]).
- **Partial correctness is common.** Meta's `LHL` proves that no fault occurs and that every terminating run meets the postcondition. It does not require termination ([[meta-facebookresearch-leanified-hoare-logic]]). ProofCert proves partial correctness for C ([[meta-facebookresearch-proofcert]]). The liblzma proof means no stuck execution plus partial functional correctness, not termination or total correctness ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]). The MIT xv6 theorem covers safety only, not liveness ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- **They make "no undefined behavior" provable.** LHL makes faults outcomes: division by zero, out-of-bounds access, failed assertion, and use of a missing return value ([[meta-facebookresearch-leanified-hoare-logic]]). ProofCert proves "no undefined behaviour" against CompCert 3.17 `Csem` ([[meta-facebookresearch-proofcert]]). Kani checks UB, panics, and overflow with no annotations, then uses function and loop contracts for functional proofs ([[arxiv-kani-model-checker-rust]]).
- **The choice of logic changes AI cost.** Meta's paper runs one agent on the same programs with four methods. At full budget, `vcgen` closed the most of 83 textbook programs, and `opsem` (reasoning on the semantics) closed the fewest. On 106 tasks from real C libraries, `wp` and `vcgen` tied for the most, and `opsem` again closed the fewest. The order holds for one agent in Meta's harness, and the source page has the rates (`preprint`) ([[arxiv-leanified-hoare-logic]]). The authors note that LLMs re-proved Hoare rules as lemmas on their own ([[arxiv-leanified-hoare-logic]]). For concurrency, rely-guarantee reasoning needed 41 model steps on `gcCoarse`, against 229 for raw semantics ([[arxiv-leanified-hoare-logic]]). Meta's blog reports 1.38M tokens for a semantic quicksort proof against 1.08M for a VC-generator proof (`vendor-claim`) ([[meta-code-proof-everybody]]).

A logic is sound only against a semantics. The VST page chains Verifiable C to CompCert C, and CompCert to PowerPC, ARM, and x86 assembly, so the proof covers CompCert output, not gcc or clang output ([[princeton-verified-software-toolchain]]). MachCSL goes further: the theorem covers the exact ELF binary, so the compiler and linker leave the trusted base ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). See [[proof-trust-base]].

## What to do

For a company of 20 to 200 people, you rarely write a program logic. You choose a tool that has one, and you check what it proves.

1. **Match the tool to the language.** For Rust, start with Verus, Kani, or Aeneas ([[verus-tutorial-reference]], [[kani-rust-verifier]], [[aeneas-verification-framework-rust-github-repo]]). For C, use Frama-C WP with ACSL, CBMC, or VST ([[frama-c-documentation]], [[cbmc-bounded-model-checking-software]], [[princeton-verified-software-toolchain]]). For Lean code, use `mvcgen` ([[lean-verifying-imperative-programs-mvcgen]]).
2. **State each function's contract as a pre- and postcondition.** In Lean, write a Hoare triple and prove it with `mvcgen`. Keep specifications loose where details do not matter ([[lean-verifying-imperative-programs-mvcgen]]).
3. **State non-overflow requirements as explicit hypotheses.** The `mvcgen` tutorial says so ([[lean-verifying-imperative-programs-mvcgen]]). Sergey's example shows why: a theorem about exact integers needs more assumptions for a C `int` ([[andtruth-blog-ground-truth-what-program-verification]]).
4. **Review every loop invariant and every postcondition by hand.** A passing proof shows only that the code meets the stated triple ([[lean-verifying-imperative-programs-mvcgen]]).
5. **Ask which kind of correctness the tool proves.** Check for partial or total correctness, for safety or liveness, and for sequential or concurrent code. Cert does not cover termination, signed overflow, stack overflow, or unmodelled concurrency ([[meta-facebookresearch-code-proof]]).
6. **Give agents a VC generator or a Hoare-style logic for sequential code.** The LHL paper reports faster proofs at small budgets than raw semantics ([[arxiv-leanified-hoare-logic]]). Do not carry its success rates to your code. The programs are small and in a toy language ([[arxiv-leanified-hoare-logic]]).
7. **Check the translation from your code to the logic.** The kernel does not check the C-to-LHL translation, so a proof of the LHL program is not a proof of the C program ([[arxiv-leanified-hoare-logic]], [[meta-facebookresearch-leanified-hoare-logic]]).
8. **Run the VC step in CI.** AWS reports that Verus verification of the IAM context builder runs faster than compilation, so it runs in CI ([[aws-formally-verifying-authorization-decisions-verus]]). AWS also reports on CBMC proof harnesses in the developer workflow ([[aws-code-level-model-checking-software-development-workflow]]).
9. **Pin the toolchain.** `Std.Tactic.Do` (the `mvcgen` interface) is new and may change between releases ([[lean-verifying-imperative-programs-mvcgen]]).
10. **For heap-heavy or concurrent C, budget for expert help.** VST needs Rocq expertise and a CompCert build ([[princeton-verified-software-toolchain]]). The largest liblzma proof has 183,268 lines for a 338-line C function, mostly from C-to-Clight expansion ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).

## Evidence

- No `standard` covers program logics. NIST SSDF v1.2 draft mentions formal methods only as one example ([[nist-sp-800-218-rev-1-ssdf-version]]).
- `peer-reviewed`: the Aeneas paper, the Verus SOSP paper, the Rust standard-library paper, and the USENIX paper that joins VST with CompCert for HMAC ([[arxiv-aeneas-rust-verification-functional-translation]], [[acm-verus-practical-foundation-systems-verification]], [[arxiv-verifying-rust-standard-library]], [[usenix-verified-correctness-security-openssl-hmac]]).
- `preprint`: LHL, MachCSL, and the liblzma paper ([[arxiv-leanified-hoare-logic]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).
- `docs`: tutorials and project pages for Lean, Frama-C, Dafny, Verus, VST, and F* ([[lean-verifying-imperative-programs-mvcgen]], [[frama-c-documentation]], [[dafny-dafny-reference-manual]], [[verus-tutorial-reference]], [[princeton-verified-software-toolchain]], [[fstar-lang-f]]).
- `vendor-claim`: Frama-C says WP solvers prove "up to 98%" of VCs on real case studies ([[frama-c-documentation]]).
- The wiki holds no source with the formal soundness proofs of these logics. The soundness claims come from project pages. Also, this page rests on tutorials and papers that use the logics, not on a primary text for Hoare or separation logic.

## Tools and standards

[[lean]], [[rocq]], [[isabelle]], [[fstar-and-hacl-star]], [[dafny]], [[verus]], [[kani]], [[cbmc]], [[frama-c]], [[aeneas]], [[compcert]], [[code-proof]], [[sel4]]. The seL4 proofs use refinement in Isabelle/HOL, not a Hoare-style logic as described in the source pages read ([[sel4-formal-verification-os-kernel]]).

## Related concepts

- [[formal-verification]]: the umbrella page.
- [[proof-trust-base]]: a logic must be sound against its semantics.
- [[specification-gap]]: contracts and invariants are the specification.
- [[ai-assisted-formal-verification]]: agents write invariants and proofs.
- [[rust-verification]]: ownership types replace much separation logic.
- [[memory-safety]]: separation logic proves memory safety of C and `unsafe` Rust.

## Contradictions / open questions

- **Which method is best for agents?** The LHL paper (2026-12-12) finds `vcgen` best on small textbook programs and `wp` best or tied on the SV-COMP and real-library tasks. Meta's blog (2026-12-14) calls the VC-generator gain "modest" and says the technical report shows it holds across more programs ([[arxiv-leanified-hoare-logic]], [[meta-code-proof-everybody]]). The paper says pure semantic reasoning did better than expected. Results are one agent, one sample per task, and no confidence intervals in the text read.
- **Does Rust need separation logic?** Aeneas (paper 2022-06) argues that ownership removes memory reasoning for safe code that has no interior mutability and no `unsafe`. The repository (read 2026-12-16) says separation-logic work is under way for `unsafe` code and concurrency. These claims agree: they cover different Rust subsets ([[arxiv-aeneas-rust-verification-functional-translation]], [[aeneas-verification-framework-rust-github-repo]]).
- **Is the VST page current?** The page says "Last overhaul of this page: April 2013". The repository has 7,748 commits and ships Iris-based packages, so it is active ([[princeton-verified-software-toolchain]]).
- **Open:** the Lean `vcgen` and `mvcgen` chapters are listed in the Lean reference table of contents but were not read ([[lean-language-reference]]). Whether weakest-precondition tools scale to heap programs is not shown. The LHL paper says its results say nothing yet about heap programs ([[arxiv-leanified-hoare-logic]]).

## Appears in

[[lean-verifying-imperative-programs-mvcgen]], [[arxiv-leanified-hoare-logic]], [[meta-facebookresearch-leanified-hoare-logic]], [[meta-code-proof-everybody]], [[meta-facebookresearch-code-proof]], [[meta-facebookresearch-proofcert]], [[princeton-verified-software-toolchain]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[andtruth-blog-ground-truth-what-program-verification]], [[fstar-lang-f]], [[frama-c-documentation]], [[dafny-dafny-reference-manual]], [[verus-tutorial-reference]], [[acm-verus-practical-foundation-systems-verification]], [[aeneas-verification-framework-rust-github-repo]], [[arxiv-aeneas-rust-verification-functional-translation]], [[arxiv-verifying-rust-standard-library]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[arxiv-kani-model-checker-rust]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], [[genproof-proofs-cheap-now-specs-next]], [[usenix-verified-correctness-security-openssl-hmac]], [[lean-language-reference]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]].
