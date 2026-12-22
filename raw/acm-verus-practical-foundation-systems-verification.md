# Verus: A Practical Foundation for Systems Verification — Lattuada et al., SOSP 2024 (raw capture)

> Source: https://dl.acm.org/doi/10.1145/3694715.3695952 (ACM DOI; ACM returned 403 to the fetch tool)
> Text read from the author-hosted copy: https://www.andrew.cmu.edu/user/bparno/papers/verus-sys.pdf (Bryan Parno, Carnegie Mellon University; the paper is CC BY 4.0). Artifact: https://verus-lang.github.io/paper-sosp24-artifact/
> Publisher: ACM SOSP 2024 (30th Symposium on Operating Systems Principles, Austin TX, 4-6 Nov 2024), 17 pages · Date: 2024-11-15 (publication)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the author-hosted PDF, pages 1-17 of 17. Read: abstract, introduction, overview, section 3.1 start, section 4 evaluation (parts), conclusion. Sections 3.2-3.4 and 5 skimmed. (condensed).

Authors: Andrea Lattuada (MPI-SWS), Travis Hance (CMU), Jay Bosamiya (Microsoft Research), Matthias Brun (ETH Zurich), Chanhee Cho (CMU), Hayley LeBlanc (UT Austin), Pranav Srinivasan (U Michigan), Reto Achermann (UBC), Tej Chajed (U Wisconsin-Madison), Chris Hawblitzel (Microsoft Research), Jon Howell (VMware Research), Jacob R. Lorch (Microsoft Research), Oded Padon (Weizmann), Bryan Parno (CMU).

## Abstract (paraphrase)

Past verified systems needed heroic effort, bespoke logics, or reduced expressiveness for proof automation. Verus aims for faster, cheaper verification of rich properties for realistic systems. It integrates and tunes the best choices from earlier systems and adds new techniques. Case studies: distributed systems, an OS page table, a NUMA-aware concurrent data structure library, a crash-safe storage system, and a concurrent memory allocator. Together they have 6.1K lines of implementation and 31K lines of proof. The authors report Verus verifies code 3-61 times faster, and with less effort, than the state of the art.

## 1-2 Introduction and overview

- Verus verifies Rust. Earlier work [10] covered safe and unsafe Rust query generation; this paper adds systems features and evaluation.
- Two reasoning modes: aggressively optimized semi-automated proof (SMT, Z3), and fully automated proof for parts that fit EPR (a restricted logic). Extra support for bit manipulation and nonlinear arithmetic. VerusSync is a language for concurrency: the developer states a sharding plan for state across threads, shows that threads follow it, and derives global invariants.
- Memory reasoning: Rust's ownership type checker replaces expensive memory encodings. Verus supports a subset of `unsafe` Rust (raw pointers were extended for the case studies) and rejects features outside it.
- Other groups already used Verus for cluster-management controllers, a verified microkernel, a security module for confidential VMs, and to verify LLM-produced code.
- Trusted base (stated): "Any verification result is limited by its TCB": the top-level specifications, the Verus verifier, the solvers it relies on, and the Rust compiler.

## 3 Design (selected)

- Spec functions are pure, total mathematical functions with no heap access, so they encode directly as SMT functions. Verus isolates memory, bit-vector, and nonlinear-arithmetic reasoning from the main SMT queries, prunes the context sent to the solver, and treats quantifiers cautiously (it selects as few triggers as possible, and asks users to review them).
- Example: the `pop` function of a linked list with `requires` (non-empty) and `ensures` (returns first element and removes it).

## 4 Evaluation (selected)

- Millibenchmarks compare Verus with Dafny, F*, Prusti, Creusot, and others on a singly linked list, a doubly linked list, and an EPR-fit benchmark. Medians of 20 runs, tools use 8 threads. For the doubly linked list, other tools take 24-61 times longer (a cause: Verus's concise SMT queries).
- Case studies, each ported or built new:
  - IronKV (port of an IronFleet component): 95% smaller SMT query sizes and 10 times faster verification; throughput checked with the IronFleet test harness.
  - Node replication (NR, NUMA-aware concurrent data structure replication; ported from IronSync): far fewer proof lines because of VerusSync; verification time improved by two orders of magnitude.
  - Page table (new): 400 lines of executable code and 5,329 lines of proof, a 13.3 : 1 proof-to-code ratio. The authors say the ratio may reflect it being their first large Verus development.
  - Memory allocator (new, "Verus-mimalloc"): about 3.1K lines of executable code versus about 10K for the original mimalloc. It completes 8 of 19 mimalloc benchmarks and does not reach performance parity. No `realloc`, aligned allocation, or allocations over 128 KiB.
  - Persistent-memory log (new, for Azure Storage): verified in 12 seconds, proof-to-code ratio 3.9. It gives correctness, crash safety, and metadata-corruption detection. Performance compared with `libpmemlog` on a 128 GiB Optane device.

## 6 Conclusion

- Verus consolidates gains of the systems-verification community in one tool and makes them available to Rust developers. The authors hope researchers will use it to find the next challenges at larger scale.
