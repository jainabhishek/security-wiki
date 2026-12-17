# How Much Can You Trust a Lean 4 Hardware Proof? Trust Boundaries, Ecosystem Audit, and Certificate-Checking Costs — Mahmud (raw capture)

> Source: https://arxiv.org/abs/2612.19369 (full text read from https://arxiv.org/pdf/2612.19369; pages 1 to 12 read, appendices and tables skimmed)
> Publisher: arXiv; author Yasir Mahmud · Date: 2026-12-11
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase. Tool and data: https://github.com/yasirmahmud/lean-hw-trust (`lean-trust-audit`).

## Abstract

"Verified in Lean" is often read as "the hardware is correct". The Lean kernel only guarantees that a proof establishes its stated theorem. It does not show whether the proof rests on unproved axioms or on compiled code the kernel never inspects, or whether the theorem is about the hardware artifact or only a Lean model of it. The paper defines the Lean Proof Trust Profile, surveys 32 Lean 4 hardware works, and audits 12 public projects by replaying 14,294 counted theorems through the kernel.

Results: 86.6% of theorems are kernel-only. Most of the rest use documented native evaluation. Problems found: an assertion advertised as proved that is admitted, an inconsistent axiom, and CI that checks an empty file. No audited project's headline result is both kernel-checked and about the hardware artifact itself. Checking SAT and algebraic certificates inside Lean costs about 1.5 times (equivalence checking) and 12 times (64-bit multipliers) an external verified checker, taking seconds to minutes per design.

## Section 2: what a Lean hardware proof rests on

- Only the kernel is trusted. Standard axioms: propositional extensionality, choice, quotient soundness. A theorem is "kernel-only" if it uses only these. `#print axioms` lists a theorem's axioms.
- Four ways trust widens: `sorry` (a warning, so the build passes); user axioms (an inconsistent one proves False); native evaluation (`native_decide` trusts the compiler, runtime, and any `@[implemented_by]` or `@[extern]` override; `bv_decide` uses a proved reflection checker with a bit-blaster and an LRAT checker, so the extra trust is the compiler and runtime); kernel bypass (`debug.skipKernelTC` adds declarations unchecked, and `#print axioms` cannot see it).
- Model connection: a kernel-checked theorem is about Lean definitions. A front end from Verilog, Sail, or MLIR, or an emitter that prints Verilog, is usually unverified.
- Build: a theorem counts only if the build compiles its module.

### Lean Proof Trust Profile C/B

- Class C: C0 = `sorry`, a proposition or arbitrary-Sort axiom, or a kernel bypass; C1 = native execution with an unverified project override; C2 = native execution trusting only compiler and runtime; C3 = kernel-only.
- Boundary B: M = Lean model with no claimed artifact link; T = model linked to an artifact through an unverified translator or emitter; A = the artifact itself (for example netlist bytes). End to end is C3/A.

## Landscape and study design

- 32 Lean 4 hardware works up to 2026-12-07 (Table 1), by layer: gate and arithmetic, RTL and HDLs, compilers and IRs, ISA and memory, security and ZK. Many document an LLM or agent workflow.
- Audited 12 projects at pinned commits with their own toolchains: Sparkle, LambdaHDL, HDLean, ruby-lean (HDLs); Graphiti, Wavelet, Lean-MLIR (compilers and IRs); LNSym, sail-riscv-lean (ISA models); systolic-abft-checker; PacSat; LeanHardware.
- Method: run the documented build and CI; compile every proof module; compute axiom closures for all theorems; scan sources for kernel-switch options, axioms, overrides, `unsafe`; replay modules with `leanchecker` (from lean4checker); spot-check 24 headline theorems for vacuity. Cost study: EPFL benchmark suite (20 circuits) against ABC-optimized versions, and 16 AOKI 64-bit multipliers, plus n by n multipliers from n = 4 to 64. External checkers: `cake_lpr` (verified), `lrat-check`, Pacheck2, AMulet2.

## RQ1: is what is claimed checked?

- 86.6% of 14,294 counted theorems are kernel-only. `bv_decide`: 421 theorems. `native_decide`: 1,303 (mostly LeanHardware, which documents it). `sorry`: 174. Proposition axioms: 20.
- All 12 projects build. All 1,158 module and toolchain pairs pass `leanchecker`, so no counted theorem bypasses the kernel.
- Finding 1: a green build can check less than it seems. Sparkle's proof package has no build target ("Nothing to build"), so documented builds cover only 6% of its theorems. A Lean-MLIR CI step "Test InstCombine" compiles an empty file, so 367 generated test files are never checked; those files set `debug.skipKernelTC true`.
- Finding 2: Sparkle's `verilog!` macro emits every assertion theorem as `by sorry`, while an example in a CI-checked module says "AUTO-PROVED by bv_decide".
- Finding 3: a Lean-MLIR test axiom (`AxBoundedModelCheck`) proves False (choose P i := (i = 0)). Sixteen test theorems depend on it.

## RQ2: what are the theorems about?

- Finding 4: no headline claim is kernel-only about the artifact. HDLs prove properties of Lean designs and emit Verilog through unverified printers. Importers (Sparkle's Verilog macro, LeanHardware's Yosys importer, sail-riscv-lean) are unverified (boundary T). Compilers verify IR semantics but reach external toolchains through unverified parsers. LNSym's Arm model is hand written and checked by co-simulation (boundary M). Only PacSat states a theorem about the artifact (an AIGER file's bytes), at C2/A. No project reaches C3/A.
- Finding 5: none of 24 headline theorems is vacuous, but three are narrower than their names: LeanHardware's `rtl_isa_refinement` is a safety property (a pipeline that retires nothing also satisfies it); Graphiti's loop-rewrite proof uses a ghost component, not the executable one; LNSym's SHA-512 theorem covers 8 instructions of one loop iteration on one block.

## RQ3: cost of reaching the artifact

- Table 4: EPFL designs that take the solver at least 1 s: certified 5 of 10; external flow median 1.50 times raw; Lean flow 1.49 times external. AOKI 64-bit: 16 of 16 certified; 1.56 and 12.32 times; Lean check 13.1 to 247.4 s. Algebraic width sweep: 12 of 12 certified, Lean check 3.8 to 14.4 s. SAT equivalence sweep: 4 of 9 widths.
- Lean check alone takes about 2.5 times as long as `cake_lpr`. Largest instance (`square`, 16.6 GiB proof string): `cake_lpr` 1,090 s and 4.0 GiB; Lean 2,272 s and 94 GiB.
- Finding 7: the solver is the bottleneck. 15 of 20 EPFL designs certified in Lean; the other 5 are arithmetic circuits where CaDiCaL finds no answer in one hour (ABC proves them in 2 to 29 s but gives no certificate). SAT equivalence against Yosys netlists works up to width 10 only.
- Finding 8: algebraic certification depends on netlist structure. AMulet2 crashed or timed out on Booth-encoded and ABC-optimized Yosys netlists at widths 4 to 10.

## Section 8: recommendations

1. State each headline theorem's `#print axioms` output and explain non-standard axioms.
2. Make the documented build and CI compile the headline theorems and fail on `sorry` (warnings as errors).
3. Keep `sorry` out of generated code.
4. Avoid unproved proposition axioms. Declare uninterpreted primitives with `opaque`.
5. Never ship `debug.skipKernelTC`. Replay built modules through the kernel with `leanchecker`.
6. Name the model connection: what makes or uses the Lean model, whether verified, and whether the theorem is about a design, a translated model, or the artifact.
- A five-line trust statement template: Profile, Headline theorems and `#print axioms`, Build and replay command, Trusted boundary, Scope caveat.
- `lean-trust-audit`: computes axiom closures for every theorem, separates `bv_decide` from `native_decide`, inspects natively run code, scans for kernel bypasses, and has a CI mode that exits non-zero on `sorry`, a user axiom, or skipped kernel checking. Reproduces the audit on all 12 projects.
