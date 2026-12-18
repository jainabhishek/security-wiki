---
title: Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents
type: source
created: 2026-12-16
updated: 2026-12-16
author: M. Frans Kaashoek and Nickolai Zeldovich (MIT CSAIL)
date: 2026-09-03
source_url: https://arxiv.org/abs/2609.04043
source_path: raw/arxiv-extending-concurrent-separation-logic-hardware-level-verify.md
source_id: S368
publisher: arXiv / MIT CSAIL
evidence: preprint
edition: arXiv v3 (2026-10-11); proofs in Rocq, since ported to Lean; xv6-riscv on the `verified` branch
status:
superseded_by: []
tags: [xv6, machcsl, iris, risc-v, sail, rocq, claude-code, os-kernel]
---

# Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents

> MIT researchers use Claude Code agents to prove the xv6 kernel and a console theorem against a RISC-V hardware model, in 102 days, and find 13 bugs.

## Summary

MachCSL adapts concurrent separation logic (Iris) so that proofs reason about the RISC-V hardware at sub-instruction level. The case study is the xv6 kernel: 6,657 lines of C and assembly, 8,725 RISC-V instructions, with multi-core locking, interrupts, and DMA. The kernel theorem is about the exact ELF binary and disk image that `make` produces, so the compiler and linker are outside the trusted base. The top theorem says that when a user types `echo hello world` on the UART console, the only output is `hello world` (absent errors). About 1.6 million lines of Rocq checked the proof. The authors report 13 bugs: 10 in the xv6 kernel, 1 in `grep`, 1 in the Sail RISC-V model, and 1 in Sail's Lean extraction. They used Claude Code agents for the proofs and kept the design work for themselves.

## Key points

- **Theorem scope.** Safety only. No liveness and no non-interference. Memory model: total store order with load-load reordering. The trusted base: the Rocq checker and the RISC-V system model (Sail core, interconnect, memory, devices).
- **Corollaries.** Kernel integrity, process isolation, crash safety, hardware safety.
- **Agents.** Many Claude Code agents in parallel, each in its own git checkout. `make` runs Rocq; CI re-checks proofs and reports the axioms in use.
- **Specs.** Most intermediate specifications are untrusted: the top-level adequacy theorem cancels them.
- **Agent weakness.** Agents are poor at choosing abstractions. The authors forced abstract inode, directory, and file-system state; before that, the specifications and proofs about on-disk blocks did not scale.
- **Bugs.** Sail model: A/D write-back as a blind write. Sail Lean extraction: eager Boolean operators. xv6: for example, `iput` freed an inode before dropping the cache reference (the authors committed the fix upstream); a missed wakeup in the scheduler; an unlogged partial `writei`; `freeproc` without `wait_lock`. `grep`: lines of 1,023 bytes or more ended the search.
- **Effort.** 102 days; 7,715 commits; 492 sessions; 6,058 human prompts; 235.3M output tokens; under $3,000 in subscriptions.
- **Maintenance cost.** 26 xv6 version bumps: median 35 minutes of agent time. The Sail A/D fix needed 10.9 hours.
- **Model checking.** 77 conformance tests against QEMU, JH7110, and CVA6 found 35 discrepancies; the model changed to allow out-of-order disk requests, TSO shared memory, and a non-coherent instruction cache.

## Practical takeaways

- Keep agent memory in the repository: Markdown design notes, failed approaches, and ongoing work, shared by every agent checkout.
- Run a CI job that rebuilds all proofs and prints the axioms that the top theorem uses. Fail the build on any new axiom.
- Hold the abstractions yourself. Tell the agent which abstract state to introduce when specifications get long.
- Verify the built artifact (the ELF binary), not the source, if you want to leave the compiler out of the trusted base. Expect proofs to name symbol addresses, so each rebuild forces mechanical proof updates (median 35 minutes of agent time here).
- Test your hardware model against real implementations. The authors' 77 tests found 35 model errors.
- Do not read "verified kernel" as "no bugs". The paper's limits list shows what the theorem leaves out.

## Entities

[[claude-code]], [[anthropic]], [[lean]], [[rocq]], [[sel4]].

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]].

## Notable claims & data

- Effort figures come from Claude Code transcripts (Max 20x plans). The paper names no model version, so this page carries no `models:` scope. Treat the token and time figures as true of the 2026 Claude Code agents that the authors used.
- The number of xv6 bugs is "11" in the abstract (10 kernel plus 1 `grep`) and 13 in section 11 (adds the 2 Sail bugs). Both agree.
- About 9% of agent sessions are missing from the effort data because Claude Code deletes transcripts older than 30 days by default.
- The development has been ported from Rocq to Lean. This paper's results were proved in Rocq.

## Connections

- Cited by [[meta-code-proof-everybody]] as one of the 2026 advances.
- Same pattern in [[anthropic-llms-making-formal-software-verification-feasible-much]] (RISC-V, Rocq) and [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] (AArch64, Lean).
- Earlier OS-kernel proof for comparison: [[sel4-proofs]], [[sel4-formal-verification-os-kernel]].
- Sail and Lean tooling: [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]].
