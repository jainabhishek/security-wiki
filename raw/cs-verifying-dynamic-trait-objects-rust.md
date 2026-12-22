# Verifying Dynamic Trait Objects in Rust (ICSE-SEIP 2022) — preprint (raw capture)

> Source: https://cs.wellesley.edu/~avh/dyn-trait-icse-seip-2022-preprint.pdf (author preprint, 10 pages; DOI 10.1145/3510457.3513031)
> Publisher: Cornell University and Amazon (Alexa VanHattum, Daniel Schwartz-Narbonne, Nathan Chong, Adrian Sampson) · Date: 2022-05 (ICSE-SEIP '22, May 21-29, Pittsburgh)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase). Whole paper read except the related-work list.

## Abstract and introduction

- Rust's type system removes many memory bugs, but not panics, bugs in `unsafe` code, or logic errors. Teams may want more proof.
- Focus: dynamic trait objects (`dyn`), which give dynamic dispatch. The explicit `dyn` keyword appears in 37% of the 500 most downloaded crates; 70% link dynamic dispatch in implicitly.
- The authors say Kani is the first symbolic model-checking tool for Rust that supports the full range of dynamic trait objects, including dynamically dispatched closures.
- Using trait information from Rust's Mid-level IR (MIR) cuts verification time by 5% to 15x on examples from open-source virtualization software (Firecracker).
- They also release a test suite of dynamic-trait verification cases.

## 1 Introduction (design)

- Kani is an open-source, bit-precise symbolic model checker for Rust, started for AWS use cases. Key lessons from earlier C work: proof harnesses that look like unit tests, and fit with developer workflows.
- Kani is a rustc backend. It translates MIR to Goto-C and uses CBMC (the C Bounded Model Checker). Specs are Rust `assert!` plus extensions for assumptions and nondeterministic input.
- Kani checks for arithmetic overflow, out-of-bounds access, and invalid pointers, besides user assertions. It enables CBMC's unwinding assertions, so a "success" means loops were unrolled far enough.
- Other tools: Miri and MIRAI give no soundness over symbolic inputs; Prusti, CRUST, and Crux-MIR do not support all dynamic traits; SMACK, SeaHorn, RVT-KLEE work on LLVM IR and lose MIR type information.

## 2 Rust trait overview

- Default dispatch is monomorphization: one specialized function per concrete type. No runtime cost; more code size and compile time.
- `dyn` trait objects use fat pointers and vtables, which gives one function instance but needs function-pointer reasoning. Closures implement `Fn`, `FnMut`, or `FnOnce` and can be trait objects.

## 3 Method

- 3.1 Properties checked: memory safety, arithmetic overflow, runtime panics, user assertions. "Sound" means Kani never misses a violation of the checked properties. Kani chooses soundness over completeness: it fails early on unsupported Rust features. It handles sequential Rust only and fails on concurrency and some SIMD intrinsics.
- 3.2 Dynamic traits in Kani: modeling of vtables, virtual calls, and object casts.
- 3.3 Trait semantics restrict function-pointer targets. A call through a vtable can only reach methods of that trait type seen at code generation. Kani builds a map from (trait type, method index) to possible implementations and gives it to CBMC as function-pointer restrictions. If the real pointer matches none, Kani asserts false, so soundness holds even under unsafe transmutes of vtable memory.

## 4 Evaluation

- 4.1 Prevalence: 37% of the top 500 crates use `dyn` explicitly; 349 (70%) include at least one vtable when compiled.
- 4.2 Firecracker case study (the virtual machine monitor behind AWS Lambda and Fargate).
  - Serial device: 4 min 4 s with restrictions against 4 min 13 s without, about 5% faster.
  - Block device parser (virtio descriptors from a guest): without restrictions CBMC could not finish unwinding in a 4-hour timeout. With restrictions the proof harness finishes in 16 minutes, at least 15x better. Code size: 0.96 GB without, 1.02 GB with. For `drop` on `std::io::Error` Kani found 0 possible targets instead of 314.
  - Sanity check: making the function return an `io::Error` nondeterministically gave spurious failures that did not affect soundness.
- 4.3 Test suite: a table compares Kani with Crux-MIR and other tools on dynamic-trait cases.

## 5 Trusted compute base and limitations

- Kani is sound for the checked properties but not itself verified, because neither MIR nor Goto-C has formal semantics. The trusted base: the MIR-to-Goto-C translation, CBMC, and the SAT or SMT solver.
- Rust-syntax assertions limit what can be said. First-class loop invariants, existential quantifiers, and modular verification are future work.

## 6 to 8 Discussion, related work, conclusion

- Prior formal Rust semantics (RustBelt, Oxide) leave traits out. Tool builders need to model all language features that real code uses, especially when the standard library is not formally specified.
- Future: trait upcasting coercion needs nested vtables.
