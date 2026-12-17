# Abstraction considered helpful — Math, Inc. (raw capture)

> Source: https://www.math.inc/position
> Publisher: Math, Inc. (blog "No. 7"; author Dhruv Makwana, member of technical staff) · Date: undated (page shows no date; cites 2026 work)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole essay and footnotes read.

Subtitle: "Scalable autoverification, going up against Big Token, and a bet on specification engineering with semantic models."

## 1 A temptation too alluring

- Opening: software is written, tested, shipped, and patched. AI speeds this up and makes exploits easier. Many voices, including the author's, promote AI-assisted formal verification (a machine-checked proof that code meets a precise spec) as the answer. The question is how.
- The temptation: machine code is a common target, so state broad properties (such as memory safety) over binaries and let AI find the proof steps. The author says this favors large model vendors ("Big Token") that sell many tokens, and that current models make "atrocious" abstractions when they try.
- Lamport's "Composition: A way to make proofs harder" (1997) is cited: skipping abstraction layers saves work in theory, but reading the proof still costs work.
- Example: Basis's "ship your interpreters" demo derives semantics for the WHILE language from a C interpreter compiled to RISC-V, using the RISC-V Sail specification. The author says trusting it still needs trust that the abstract syntax matches its memory form and a meta-assumption that the binary captures the intended semantics. The C source is visible to agents anyway.
- Four ways to validate a specification: read it; test it (including differential fuzzing); prove implementations satisfy it; prove useful properties from it. Sewell et al. list 16 criteria for specs (for example single source of truth, executable, compositional). Intent changes over time, so a "bug-free" semantics is unrealistic. Sail needed years to become the official RISC-V "golden model".

## 2 Advantages of abstractions

- Dropping source structure loses information, so agents spend tokens recovering it. Example: control flow. The Cerberus C semantics elaborates C into Core and uses a goto-like construct that loses loop nesting, which makes loop reasoning clumsy. Binary code has the same issue; Gillian-C keeps loop-nesting annotations.
- Working at source level lets agents help with specification engineering: inferring loop invariants, pre- and post-conditions, optimizing interpreters, and linking specs to tests and fuzzing.
- A quoted view (DeepMind code-verification page, 2026): a large share of proofs about registers, stack frames, and memory layout would be hidden by source-level abstractions.
- Math Inc's bet: specification engineering and shared semantic models give more predictable, maintainable autoverification with fewer tokens.

## 3 Math Inc aims to autoverify WireGuard's handshake

- Project: autoverify Linux's WireGuard handshake implementation, with Galois and Oath, supported by RAND. Math Inc's agent Gauss does autoformalisation.
- Milestone 1: an executable, mechanized model of the handshake derived from the C source, with kernel API boundaries (time, networking, concurrency, allocators) defined and mocked. Result: one instance of undefined behavior found (conversion of a `u8*` with alignment 1 to a `__be64*` with alignment 8, C11 6.3.2.3 p7), and trace agreement tested down to the API boundary. About 1.2K lines of C handshake code.
- The model uses the open-source Cerberus C semantics (Kayvan Memarian, Cambridge) through its Lean port, kept by Oath. Math Inc found almost 40 gaps or performance problems in Cerberus or its Lean port.
- Milestone 2: a substitution-based mechanized formalization of Core's operational semantics, with a proved refinement link to the Cerberus interpreter. It found a design bug in jumping to labels (label-map expressions are hoisted and may refer to out-of-scope variables).
- Position: semantic models should be agreed by stakeholders and not be ad hoc or proprietary (examples: RISC-V Sail, ISO TS 6001, Arm ASL, WebAssembly).
- Open questions: best representation of Core for tooling; reasoning about read-copy-update (RCU) under the Linux kernel memory model; extending C source proofs to binary models; helping programmers state intent.
- Footnote: language semantics are definitional; they can be validated but not "verified".
