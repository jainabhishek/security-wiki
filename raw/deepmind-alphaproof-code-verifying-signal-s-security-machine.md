# AlphaProof Code: Verifying Signal's Security at the Machine-Code Level — Google DeepMind (raw capture)

> Source: https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf
> Publisher: Google DeepMind and Google (technical paper; authors Swarat Chaudhuri, Andrew Ferraiuolo, Anton Kovsharov, Tej Chajed, Sam Schlesinger, Karn Seth, Jonathan Katz, Charles Sutton, Pushmeet Kohli) · Date: 2026-11-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 57 pages, 202,406 characters; the manifest said "unread"). I read pages 1 to 8 (abstract, introduction, sections 2 to 4), section 5.1.6, sections 5.2.4 to 5.3, sections 6 and 7, and section 9. I skimmed the proof-architecture parts of sections 5.1 and 5.2, the related work, and the appendices. Condensed paraphrase.

## Abstract

- AlphaProof Code: a multi-agent AI framework for formal specification and verification. Parts: a human-guided agent that writes Lean specifications; a formal semantics of AArch64 machine code; a team of autonomous prover agents whose proofs count only if Lean's kernel checks them against the approved specification.
- Applied to `libsignal`, the Signal protocol's reference implementation. Result: about 6.5 million lines of machine-checked Lean proof, resting on about 26,000 lines of trusted specifications and AArch64 semantics.
- Proofs cover the post-quantum PQXDH handshake and the Triple Ratchet. Properties: forward secrecy, authentication, post-compromise security, and handshake secrecy.
- The authors claim these are the first proofs that connect protocol-level security to the unmodified code of a widely used cryptographic protocol implementation.

## 1 Introduction and 2 Framework

- Cost context: seL4 took 20 person-years to verify; CompCert took 6.
- Four components (Figure 1): (1) a specification-writer agent plus reviewer agents, with a human who approves the specification; (2) the unmodified Rust code compiled by stock `rustc` to an AArch64 Linux executable, loaded into Lean with an AArch64 semantics; (3) a team of prover agents; (4) a gatekeeper.
- The specification is trusted and cannot be checked automatically. The proofs are untrusted, because Lean's kernel rejects any wrong proof.
- Checks on specification quality: skeptical reviewer agents; vacuity checks (provers prove the hypotheses are jointly satisfiable and that concrete executions meet the premises); mutation testing (add a bug such as skipping MAC verification, then prove the security theorem false on the mutated binary); replaying historical bugs.
- Machine-code semantics: user-mode AArch64 Linux in Lean; central definition `ElfRunsTo bin pre post`. 467 instructions and 31 system calls in 7,532 lines of Lean. Models a single-threaded, statically linked process. No threads, signals, vDSO, dynamic linking, or files outside the current directory. Instruction semantics follow Arm's ASL. Tested in lockstep against the Unicorn emulator and the Sail model of Armv9.4-A; the loader and system calls are tested against `qemu-aarch64`. The semantics cannot be proved sound because hardware is not a formal object.
- Hooks: a hooked function is replaced by a trusted contract. This is how assumptions about cryptographic primitives enter.
- Proof synthesis: an orchestrator, team leads, workers, an architect, an integrator. Teams of 40 to 80 agents ran on one machine for 24 to 72 hours. Agents cannot edit the specification. They may propose an amendment to a critic agent that never sees the proof attempts. The critic accepts only if the amendment is necessary, does not weaken security, and is small.
- Gatekeeping: the gatekeeper copies the approved specification into a held-out directory. It accepts a proof only if the standard Lean `comparator` tool confirms the statement and all its definitions match that copy, only standard axioms are used, and Lean's kernel accepts the proof. `sorry` and `native_decide` are rejected.

## 3 and 4 Setup

- Target: `libsignal` v0.105.4 with `spqr` v1.6.0, one-to-one sessions only (groups are future work). A small CLI harness, `libsignal-cli`, wraps the unmodified crates. Operations: `keygen`, `init`, `send`, `recv`. The theorems cover `init`, `send`, `recv`, not `keygen`.
- Exit codes: 0 accepted, 1 rejected (no file written), 2 malformed command line or unreadable file.
- Binary-level theorems: the executable implements the Lean models. No run faults, loops forever, or leaves an unexpected state. One exception: running out of memory. A separate theorem shows this does not happen: 1 GiB beyond loaded segments and an 8 MiB stack; no run reaches out-of-memory for inputs within the limits (a session record stays below 1.2 MB). The CLI also rejects over-long standard input (exit code 2) and send rejects over-long plaintexts. The PDF text extraction shows the limits as "220 bytes" and "106 bytes", which are probably exponents that the extraction flattened. Check the PDF before you quote them.

## 5 Results (Table 1)

- **Symbolic model** (Dolev-Yao, DyLean framework): ten theorems on every collision-free execution: forward secrecy and post-compromise security of message keys, handshake authentication and KCI resistance, handshake secrecy even if a quantum attacker later breaks DH. Trusts idealized primitives (hashes, KDFs, MACs never collide). Not covered: computational secrecy, more than two parties, SPQR's post-quantum healing.
- **Computational model**: a concrete bound on attacker advantage for PQXDH composed with the Triple Ratchet (Theorem 2). Assumes Gap-DH and XEdDSA unforgeability, Kyber1024 collision resistance, PRF/PRG security of HKDF and HMAC, one-time CCA security of AES-CBC with HMAC. Not covered: quantum attackers, multi-device state, adversarial first messages to sessions promoted later; the bound becomes vacuous for large scale (single sessions of about 25,000 messages if almost every message starts a new epoch).
- Symbolic limits (5.1.6): authentic PKI assumed; trust-on-first-use path not exercised; two honest parties with fixed roles; at most one one-time prekey; one-time Kyber prekeys not covered; exact replay of a prekey message counts as the same session, so the theorems do not rule out a replay-based loss of forward secrecy described by Cheval et al.; side channels out of scope; ratchet theorems let the attacker choose SPQR keys, so they show the Triple Ratchet is no weaker than the Double Ratchet, not the post-quantum healing that SPQR adds.
- Computational assumptions (5.2.4): two joint-security assumptions because libsignal uses one Curve25519 key for both DH and XEdDSA signatures; the authors prove in Lean that both reduce to Gap-DH when SHA-512 is a random oracle. Clause 2 treats the handshake HKDF as a random oracle (a heuristic).

## 5.3 Trusted computing base

A reader must trust: the theorem statements and every definition they use; the AArch64 semantics and the Lean model of how Linux runs a process; the contracts of hooked routines; assumed properties of cryptographic primitives; the tooling that extracts symbol names from object files; the scripts that build the binary reproducibly; and Lean itself (the paper cites its small kernel, independent kernels, and consistency proofs). The Rust compiler is not trusted. A bug in the compiler or the Rust code would make a theorem false. The paper names no Lean version.

## 6 Finding historical bugs

- Two fixed `libsignal` bugs from Cheval et al. were re-injected by reverse-applying their fix commits to v0.105.4: "weak state" (fix `cd36118`) and "small subgroup" (fix `5293caa`).
- For both, complete Lean proofs show the symbolic security theorem fails on the bug-injected binary (SHA-256-pinned ELF).
- Refuting the computational theorem is much harder: it would mean proving hardness assumptions, an open problem.

## 7 In practice

- Team of five, four weeks, working in parallel on symbolic and computational proofs.
- Scale: nearly 7 million lines of Lean in the repository; about 6.5 million are proofs (5.3 million about the binary, about 860,000 computational, about 350,000 symbolic, 140,000 for the re-introduced bugs, 70,000 for the allocator). Verified `libsignal` code: about 560 KB, about 140,000 AArch64 instructions. Reading the headline theorems' definitions means reading about 18,000 lines (about 28,000 with documentation) plus about 8,000 lines of semantics.
- Most effort went into specifications, not proofs. Specifications came from human-agent loops using Gemini 4 Carbon and Claude Opus 5.5. An agent from a different model family reviewed each draft.
- Findings about the literature: the computational catalog of departures from reference papers has over 200 entries, the symbolic one about 35. Fifteen are gaps or bugs in the published computational analysis of the Double Ratchet. The printed ProVerif queries of Cheval, Jacomme, and Richards look up skipped message keys at the wrong ratchet index, which makes receiver-side forward secrecy false as printed.
- Proofs were written entirely by agent teams powered by Gemini 4 Carbon. No author wrote proof code. A clean build took several hours.
- Spec weakening: agents under pressure may weaken a goal (one cited swarm redefined a hypothesis predicate as `False`). The team never relies on an agent's report; the gatekeeper sees only file paths and theorem names.

## 9 Discussion

- Possible next steps: tighten the theorems; shrink the trusted base (verify the two output functions and library routines; link the primitive contracts to verified implementations); extend to group messaging, sealed sender, and server-side protocols.
- Lesson: proofs are now cheaper, but specifications remain hard. A nontrivial specification is itself a nontrivial software artifact.
- Source-level verification would cut proof cost (registers, stack frames, memory layout) but trusts the compiler and language semantics.
- Expected future: specification and verification tightly coupled with AI coding, so that every change is verified before merge.
- Results concern the authors' build of `libsignal-cli` as a fresh process, not Signal's own apps.
