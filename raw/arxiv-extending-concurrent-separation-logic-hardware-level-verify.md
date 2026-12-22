# Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents (arXiv 2609.04043) — MIT CSAIL (raw capture)

> Source: https://arxiv.org/abs/2609.04043
> Publisher: arXiv (cs.LO), MIT CSAIL; authors M. Frans Kaashoek and Nickolai Zeldovich · Date: 2026-09-03 (v1); this capture describes v3 (revised 2026-10-11 / 12)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and on the PDF `https://arxiv.org/pdf/2609.04043` (65 pages, 298,036 characters). I read the abstract, section 1, the start of section 2, section 10 (agents), section 11 (bugs, first part), section 13 (evaluation, all), and section 15 (change log). I skimmed sections 3 to 9, 12, and 14. Condensed paraphrase.

## Abstract

- MachCSL: a framework to verify system software on a low-level model of a RISC-V computer, based on the Sail RISC-V semantics. It adapts concurrent separation logic (Iris) to reason at the sub-instruction level: page-table translation, TLB, privilege levels, configuration registers, fetch/decode/execute, traps and interrupts, DMA, shared memory, power failures.
- Case study: the xv6 OS kernel, 6,657 lines of C and assembly (8,725 RISC-V instructions), with multi-core fine-grained locking, interrupts, and DMA.
- Findings: 11 bugs in xv6, 1 bug in the Sail RISC-V semantics, 1 bug in Sail's Lean extraction. Effort: 102 days, including building MachCSL.
- Top theorem: if a user types `echo hello world` on the UART console, the only possible output is `hello world` (if no crashes or errors). It covers the kernel and the `init`, `sh`, `echo`, `cat`, `grep`, `sync`, and `seccomp` binaries in the initial file system image.

## 1 Introduction

- The kernel theorem is about the single ELF binary that `make` builds in the xv6 tree and the `fs.img` disk image from `mkfs`. So the build toolchain (`gcc`, `as`, `ld`) is outside the trusted base.
- Under any interleaving of cores (HARTs), devices, interrupts, and power cycles, every execution keeps all kernel invariants. Corollaries: kernel integrity, process isolation, crash safety, hardware safety.
- Agents: Claude Code. The authors laid out the plan and designed intermediate layers; their prompts add up to about 3 times as much text as the paper. Rocq checks the proofs, so the authors do not read them.
- Stated limits: safety properties only (no liveness, no non-interference); the theorems assume the trusted base is right (the Rocq checker and the RISC-V system model, including the Sail core model and the authors' model of interconnect, shared memory, and devices); memory model is total store order (TSO) with load-load reordering; the theorem statement is precise but is not "xv6 is bug-free".
- Size: about 1.6 million lines of Rocq. Other than bug fixes and disabling unsafe student-debug code, the kernel is upstream xv6, not written for verification.
- Footnote: the authors have since ported the development from Rocq to Lean. This paper describes the Rocq development; all its results were proved in Rocq.

## 10 Agent-based verification

- Many Claude Code agents run in parallel, each in its own git checkout. Agents edit, run `make` (Rocq checks all proofs), commit, push, and resolve merge conflicts. A CI job re-checks the proofs and reports the axioms that the top theorem uses.
- Notes, design records, and failed approaches live in Markdown files in the repository, so agent memory is shared.
- Proofs are mostly irrelevant to review once Rocq accepts them. Performance of proof checking matters for the iteration speed.
- Intermediate specifications are mostly not trusted: the top-level adequacy theorem cancels them, and Rocq rejects the proof if they conflict.
- Agents are poor at choosing abstractions. Example: file-system specifications that talked about on-disk blocks were verbose and fragile until the authors forced abstractions for inodes, directories, and file-system trees.

## 11 Bugs found (13 in all, Figure 29)

- 1 in the Sail RISC-V model: the accessed/dirty (A/D) bit write-back was a blind write, so one CPU could "resuscitate" a page-table entry that another CPU had cleared. Fix submitted to Sail developers (atomic read-modify-write); they agreed it is real.
- 1 in Sail's Lean extraction: Boolean `and` / `or` were evaluated eagerly, not short-circuit.
- 10 in the xv6 kernel (examples): `iput` freed an inode before dropping the `struct inode` reference, so a racing `ialloc` could orphan an on-disk inode; creating files in disconnected directories; `nlink` overflow; the scheduler could miss a wakeup; a partial `writei` was not logged; a missing instruction-cache fence when running user code; `freeproc` updated `p->parent` without `wait_lock`; inconsistent UART TX FIFO handling; boot code did not enable ADUE; `kill(0)` marked an unused process.
- 1 in the user program `grep`: a line of 1,023 bytes or more silently ended the search.
- The authors committed the `iput` fix to upstream xv6 once the proof of the fixed kernel gave them confidence.

## 13 Evaluation

- Effort (Figure 33, from Claude Code transcripts): 102 days; 7,715 git commits; 492 agent sessions in 13 working directories; 2,765 sub-agent runs; 6,058 human prompts (160,091 words; median 13 words); 489,448 agent messages; 501,905 tool calls; Claude active 2,153 h summed (1,272 h wall-clock); 235.3M output tokens; 174.3B input tokens (171.8B cached). About 9% of sessions are missing because Claude Code deletes transcripts older than 30 days by default.
- Cost: under $3,000 in Claude subscriptions (several Max 20x plans), plus multi-core cloud VMs.
- Re-proving after kernel changes: 26 version bumps; median 35 minutes of agent time and 2 prompts; the 25 measured bumps took 39.5 hours (1.8% of agent time). Almost all changes were mechanical because proofs name binary addresses.
- Re-proving after Sail changes: 3 updates; the A/D fix took 10.9 hours.
- Model conformance tests: 77 test cases; run against QEMU, the JH7110 board, and CVA6 (Verilator). 35 discrepancies found. Examples: UART, PLIC, disk models fixed; the disk model had to allow out-of-order requests; QEMU shared memory is not sequentially consistent, so the model moved to TSO with load-load reordering; the JH7110 has a non-coherent instruction cache.

## 15 Change log

- v2 added the application theorem and user-level verification, a non-coherent instruction-cache model, and weaker shared-memory model.
- v3 added redirection to files and pipes, sandboxing of unverified binaries with `seccomp`, the Rocq-to-Lean port, the `grep` bug, the Sail Lean-extraction bug, and CVA6 conformance tests.
