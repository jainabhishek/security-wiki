# seL4: Formal Verification of an OS Kernel — Klein et al., SOSP 2009 (raw capture)

> Source: https://sel4.systems/Research/pdfs/sel4-formal-verification-os-kernel.pdf
> Publisher: NICTA, UNSW, Open Kernel Labs, ANU (Gerwin Klein, Kevin Elphinstone, Gernot Heiser, June Andronick, David Cock, and others); SOSP 2009 · Date: 2009-10 (SOSP held October 11-14, 2009)
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 14 pages). Read: abstract, introduction, section 2.3, section 4.5 start, section 5, conclusions. Skimmed: sections 3, 4.1 to 4.4, related work. Condensed paraphrase.

## Claim and scope

- First formal, machine-checked proof of functional correctness of a complete general-purpose OS kernel, per the authors. seL4 is a third-generation L4 microkernel with 8,700 lines of C and 600 lines of assembler.
- Functional correctness means: the C implementation always follows the high-level abstract spec. This covers "never crashes" and "never performs an unsafe operation".
- The prover is Isabelle/HOL. Method: refinement. A refinement proof means all Hoare logic properties of the abstract model also hold for the code. Not all security properties are of that kind.
- Assumed correct: the compiler (GCC), assembly code, boot code, cache management, and the hardware. The proof covers the C code for ARMv6. The x86 port had no proof. The authors proved seL4's access control security on a high level elsewhere and say they had not yet connected it to this proof.
- Layers: abstract spec -> executable spec (generated from a Haskell prototype) -> high-performance C implementation, with an automatic translation of Haskell to Isabelle and of C to a formal semantics.
- Design process: a Haskell prototype is the executable spec, and OS designers and verifiers iterate together. The authors say the Haskell detour saved cost.

## Numbers (section 5)

- Proof size: 200,000 lines of Isabelle script, including framework and libraries. Table 1 (layout garbled in the PDF text; read as): abstract spec 4,900 Isabelle lines and about 75 invariants; executable spec 5,700 Haskell lines, 13,000 Isabelle lines, about 80 invariants; C implementation 8,700 lines, 15,000 Isabelle lines, no invariants. Proof sizes: about 110,000 lines for the first refinement and 55,000 for the second.
- Effort: about 20 person-years (py) for the proof, including 9 py on tools, automation, and libraries. The seL4-specific proof took 11 py. A repeat would take about 6 py. The seL4 kernel development (including Haskell) was 2.2 py. SLOCCount estimated 4 py for a traditional kernel.
- Comparison: Common Criteria EAL6 rule of thumb of $10k per line would be $87M for seL4.
- First refinement step: 8 py. Second: under 3 py. About 80% of the first step's effort went into invariants.
- Defects: 16 found before verification started in earnest. Verification found another 144 defects and 54 further changes to aid the proof. About 300 spec changes in the first refinement, about half related to real bugs in algorithms or design.
- Bug types: missing checks on user input, side effects that break global invariants, over-strong assumptions, typos, misreading specs. Example: the ARM interrupt controller returns 0xFF for no interrupt, and one place checked against NULL.
- Performance: one-way IPC 224 cycles for seL4 (optimized C path, not yet in the verified code) versus 206 for OKL4 2.1 hand-written assembly and 756 for non-optimized C, on a 532 MHz ARM1136.
- Cost of change: low for local optimizations; a small independent system call took less than 1 person-week of proof; a large cross-cutting change (interrupts, ARM page tables, address spaces) took 1.5 to 2 py to re-verify (32% of earlier verification time); adding reply capabilities (under 5% of the code) took about 1 py (17% of the original proof effort).
- After verification, implementation bug fixes no longer occur as a class of change, per the authors.

## Future work (conclusion)

- Verify the assembly parts, a multi-core version, and applications that rely on the abstract spec.
