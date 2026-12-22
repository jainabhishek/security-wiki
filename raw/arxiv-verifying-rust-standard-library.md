# Verifying the Rust Standard Library — Cook et al. (raw capture)

> Source: https://arxiv.org/abs/2606.17374 (PDF read: https://arxiv.org/pdf/2606.17374)
> Publisher: arXiv (cs.LO), published at NASA Formal Methods Symposium (NFM 2026), LNCS vol 16622, pp. 415-435 · Date: 2026-06-16
> Captured: 2026-12-16 via `tools/fetch_text.py` on the arXiv PDF, pages 1-22 of 22 (condensed). Whole paper read.

Authors: Byron Cook, Remi Delmas, Zyad Hassan, Bart Jacobs, Ranjit Jhala, Rahul Kumar, Felipe R. Monteiro, Thanh Nguyen, Rebecca Rumbul, Michael Tautschnig, Celina Val, Carolyn Zech. Affiliations: Amazon Web Services, Rust Foundation, UCL, KU Leuven, UC San Diego, Queen Mary University of London, MIT.

## Abstract (paraphrase)

Rust's type system prevents many memory errors, but the standard library uses much `unsafe` code that is checked by testing (including Miri) and not by static proof. The paper describes what the authors believe is the largest verification campaign reported for a software library. It is an open, crowdsourced effort. It puts several verification tools into the continuous integration (CI) of a repository forked from the Rust standard library. The paper analyzes the results and lists open challenges.

## 1 Introduction

- The standard library has about 7,500 `unsafe` functions and 3,000 safe functions that use unsafe code inside. Correctness relies on manual reasoning and tests.
- Developers reported over 74 soundness bugs in three years; 18 CVEs were filed in total (as of March 2026).
- A survey of 32 deployed verified systems finds that even the largest efforts verified at most hundreds of thousands of lines, needed dedicated expert teams, and took person-years.
- The library has about 34,000 functions in `core`, `alloc`, `std`. It ships a release every six weeks.
- Campaign launched November 2024. Four tools run in CI: Kani, ESBMC, VeriFast, Flux. Four more are under review: Verus, Creusot, KRust, RAPx.
- Four contributions: a crowdsourced challenge design; Autoharness (16,748 harnesses, 4,645 for unsafe functions, 1,126 for safe abstractions over unsafe code, 11,970 verified); four tools in CI; an analysis of open obstacles. In total 989 functions are verified against formal function contracts.

## 2 How is Rust unsafe?

- `unsafe` unlocks five operations: dereference raw pointers, call unsafe functions, access mutable statics, implement unsafe traits, access union fields. Borrow checking still applies inside `unsafe`.
- "Absence of undefined behavior (UB)" is sufficient for memory safety but not for full correctness (functional correctness, liveness, security).
- Kani does not detect aliasing violations (Stacked Borrows, Tree Borrows), data races, invalid inline assembly, or all provenance-related UB.

## 3 Scaling the verification effort

- The Rust Foundation runs the program as a contest. Each challenge has a concrete target, assumptions, success criteria, and a financial reward. Contributors fork the repo and open a pull request. A technical review committee reviews it.
- Over 450 pull requests from at least 21 external contributors at four institutions. 29 challenges published as of March 2026.
- Tool rules: any tool is eligible if it works on the standard library, runs in CI, and has clear soundness guarantees (typically peer-reviewed).
- Kani and ESBMC: bounded model checking (out-of-bounds, null and dangling pointers, uninitialized memory, overflow). Unbounded with loop and function contracts. Flux: refinement types. VeriFast: separation logic; checks absence of all UB, including aliasing, for the functions it covers.
- Every pull request runs all tools on all active proofs. The repository is a fork of `rust-lang/rust`, synced periodically.

## 4 Verification progress

- Snapshot: toolchain `nightly-2025-10-08`; `core`, `alloc`, `std` together hold 33,955 functions. Counts are as of March 2026.
- Manual work over the first 16 months: 725 Kani proof harnesses (694 with function contracts) and more than 50 VeriFast proofs. The rate of new contracts plateaued around October 2025, which led to Autoharness.
- Result of the manual work: the Rust language team accepted contracts as an experimental language feature, and the Rust Project adopted a goal to add safety contracts to the standard library.
- Autoharness is a compiler pass in Kani. It builds a harness at MIR level for each eligible function. A function is eligible if it is monomorphic, its arguments implement or derive `kani::Arbitrary`, and it is not Kani-internal.
- Validity invariants versus safety invariants. The authors added an `Invariant` trait with an `is_safe()` predicate so that generated inputs meet safety invariants. Failures on types without it are classed "needs contract", not bugs.
- Without a contract, a proof holds for all bit-valid inputs. Without loop contracts, Kani unrolls loops to a bound and an unwinding assertion checks the bound; that gives a bounded proof. Loop contracts give an inductive proof. Kani has no `decreases` clauses, so termination is not verified.
- Table 1 (verified by Autoharness): unsafe functions 806 (184 with contracts, 622 without); safe abstractions 970 (44 / 926); safe functions 10,194 (67 / 10,127); total 11,970 (295 / 11,675). 4,778 harnesses failed (missing models, timeouts, unsupported features).
- 989 = 295 automatic + 694 manual contract-verified functions. The 622 unsafe functions that pass with no contract are "candidates surfaced by automated triage", not strong proofs.
- LLM contract synthesis (turn `SAFETY` comments into contracts) is preliminary. Output needs manual review; no precision or recall figures.
- Skipped functions: 17,207. Reasons: generics 9,635 (56%); missing `Arbitrary` 3,826 (22%); Kani-internal 3,246 (19%); other 500 (3%).
- Compilation speed-up of 3.97x from parallelization, caching, ordered code generation, and stubbing.
- Case study (VeriFast, pull request 238 of the verification repository): the `LinkedList` proof directly verifies 19 functions and implies soundness of 5 more. It uses a separation-logic predicate `Nodes` with `req`/`ens` contracts. It assumes the allocator lifetime is `'static`. VeriFast does not fully check aliasing rules for mutable references or boxes, so aliasing UB could be missed. A three-step CI pipeline runs VeriFast, then a refinement check against the original code, then a diff against upstream.
- Bugs: the campaign found no new memory-safety vulnerabilities. It found issues in specs and docs (Table 2): incorrect SIMD shift results in `stdarch` (Challenge 15), missing `unsafe` annotations in `core` (VeriFast), incorrect `SAFETY` comments (Flux), incorrect panic documentation (Kani). All fixed upstream.

## 5 Lessons learned

- Plan for consensus and community work: language-team agreement, contributor onboarding, and legal agreements with outside institutions took months.
- UB can occur when an invalid value is created, before any postcondition runs (example: `slice::from_raw_parts` with a misaligned reference). Specification languages need a way to state internal safety properties at program points, not only at function boundaries.
- No single tool is enough. Rust will need tool-specific annotation layers next to the shared contract syntax.

## 6 Open challenges

- Missing models: 71 unsupported intrinsics and 813 unmodeled library functions (721 are LLVM-internal SIMD intrinsics).
- History-dependent properties (initialization, provenance, `Rc::from_raw`) and generic functions (largest unverified category).
- Concurrency: Challenge 7 (atomics) and Challenge 27 (`Arc`) have no accepted solutions.

## 7 Limitations (summary)

- Bounded reasoning by default; `kani::assume` restricts input size and limits the proof.
- Partial UB coverage; Rust has no ratified formal specification, so a spec change could invalidate proofs.
- Challenge 15 used randomized testing of executable models for 565 SIMD intrinsics, not proof. It found two upstream bugs.
- None of the tool chains (Kani MIR-to-GOTO translation, CBMC, SAT/SMT solvers, VeriFast) is itself formally verified.
- Each Autoharness proof covers one function on nondeterministic inputs; composing caller and callee proofs is manual.

## 8-9 Related work and conclusion

- Miri complements static proof: it runs concrete inputs, covers generics and concurrency, and found dozens of standard-library bugs.
- Conclusion numbers: 16,748 harnesses, 11,970 verified, 989 contract-verified. Remaining hard problems: generics, intrinsics, relaxed-memory concurrency, and keeping proofs in sync with a six-week release cycle.
- The authors state that an AI assistant helped prepare the manuscript.
