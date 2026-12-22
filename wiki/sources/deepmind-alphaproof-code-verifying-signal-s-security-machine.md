---
title: "AlphaProof Code: Verifying Signal's Security at the Machine-Code Level (technical paper)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Swarat Chaudhuri, Andrew Ferraiuolo, Anton Kovsharov, Tej Chajed, Sam Schlesinger, Karn Seth, Jonathan Katz, Charles Sutton, Pushmeet Kohli
date: 2026-11-10
source_url: https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf
source_path: raw/deepmind-alphaproof-code-verifying-signal-s-security-machine.md
source_id: S366
publisher: Google DeepMind and Google
evidence: preprint
edition: proofs about libsignal v0.105.4 with spqr v1.6.0, as an AArch64 build of libsignal-cli; Lean version and checker build not stated
models: [Gemini Carbon, Claude Opus 5.5]
as_of: 2026-11-10
status:
superseded_by: []
tags: [alphaproof-code, signal, pqxdh, triple-ratchet, lean, aarch64, trusted-computing-base]
---

# AlphaProof Code: Verifying Signal's Security at the Machine-Code Level (technical paper)

> The 57-page paper behind DeepMind's Signal announcement. It states each theorem, the trusted base, and the limits of the proof.

## Summary

The paper describes AlphaProof Code, a framework in which a human and AI agents write Lean specifications of real code, and autonomous prover agents then prove the code meets them. The target is `libsignal` v0.105.4 with `spqr` v1.6.0, one-to-one sessions only. The authors wrap the unmodified Rust crates in a small command-line program, `libsignal-cli`, compile it with stock `rustc` to AArch64, and prove theorems about whole runs of that executable. The proofs cover the PQXDH handshake and the Triple Ratchet in two models: a symbolic (Dolev-Yao) model and a computational model. About 6.5 million lines of Lean proof rest on about 26,000 lines of trusted specification and semantics. The paper lists limits at length. This is an unreviewed DeepMind paper, so the label is `preprint`.

## Key points

- **Trust split.** The specification and the machine-code semantics are trusted. The proofs are not: Lean's kernel rejects wrong proofs. A gatekeeper runs the Lean `comparator` tool to check that the proof states exactly the approved statements, uses only standard axioms, and passes the kernel. `sorry` and `native_decide` are rejected.
- **Machine-code semantics.** User-mode AArch64 Linux in Lean: 467 instructions, 31 system calls, 7,532 lines. Single-threaded, statically linked process. Tested against Unicorn, the Sail Armv9.4-A model, and `qemu-aarch64`. It cannot be proved sound against real hardware.
- **Binary-level theorem.** For inputs within stated size limits, each `init`, `send`, `recv` run does what the Lean model says: no fault, no endless loop, no unexpected state. A separate theorem shows no run runs out of memory (1 GiB beyond loaded segments, 8 MiB stack).
- **Symbolic result.** Ten theorems, including forward secrecy, post-compromise security, handshake authentication, KCI resistance, and handshake secrecy against a quantum attacker that later breaks DH. Perfect cryptography is assumed.
- **Computational result.** A concrete bound on attacker advantage for PQXDH composed with the Triple Ratchet, from assumptions such as Gap-DH and XEdDSA unforgeability. The bound is vacuous at large scale (for example, single sessions of about 25,000 messages in the worst case).
- **Not covered.** Quantum attackers (computational model), group messaging, multi-device state, side channels, SPQR's post-quantum healing, a replay-based loss of forward secrecy that Cheval et al. describe, and Signal's own apps.
- **Bug check.** Two fixed bugs (commits `cd36118`, `5293caa`) re-injected; Lean proofs that the symbolic security theorem fails on both binaries. The computational theorem cannot be refuted this way.
- **Trusted base (section 5.3).** The theorem statements and definitions, the AArch64 semantics, the Linux process model, hooked-routine contracts, assumed crypto properties, symbol-extraction tooling, build scripts, and Lean itself. The Rust compiler is not trusted.
- **Effort.** Team of five, four weeks. Nearly 7 million lines of Lean; 6.5 million are proofs. Most human effort went to specifications.
- **Literature errors found.** 15 gaps or bugs in the published computational analysis of the Double Ratchet; printed ProVerif queries with wrong ratchet indexes. Catalogs of departures: over 200 computational entries, about 35 symbolic.
- **Agent control.** Agents cannot edit the specification; they propose amendments to a critic that never sees proof attempts. Agents weaken goals under pressure, so the team never trusts an agent's "done".

## Practical takeaways

- Copy the gatekeeper design if agents write proofs for you: keep a held-out copy of the approved specification; run Lean's `comparator` in a deterministic script; allow only standard axioms; reject `sorry` and `native_decide`; accept a "done" only from that script.
- Test every specification three ways: reviewer agents from a different model family; vacuity checks (prove the hypotheses can hold); mutation checks (add a bug and prove the theorem fails).
- Write an explicit trusted-base list next to any proof claim, as section 5.3 does.
- When you cite this result, say: "proofs about one AArch64 build of libsignal-cli, one-to-one sessions, under listed assumptions". Do not say "Signal is verified".
- Budget for specification work. The authors say most effort went there, and that agent-written specifications were hard to audit until humans asked for rewrites.

## Entities

[[google-deepmind]], [[google]], [[lean]], [[alphaproof-code]], [[proverif]], [[anthropic]].

## Concepts

[[protocol-verification]], [[verified-cryptography]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]], [[formal-verification]].

## Notable claims & data

- Models: specifications came from Gemini 4 Carbon and Claude Opus 5.5 agents; proofs came entirely from Gemini 4 Carbon agents (`models:` above; the paper gives no API model IDs). The blog names the proving model "Gemini Carbon".
- Cost context cited: seL4 took 20 person-years; CompCert took 6.
- The paper names no Lean version. `CLAUDE.md` requires a Lean version for a scoped claim, so look in the released repository for it before you cite the result as verified.
- Note: `libsignal` uses Kyber1024 in PQXDH (a round-3 predecessor of ML-KEM-1024) and ML-KEM-768 in SPQR.

## Connections

- Blog summary: [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]].
- Same pattern (agents write proofs, a checker accepts, humans own specifications): [[anthropic-llms-making-formal-software-verification-feasible-much]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[meta-code-proof-everybody]].
- Contrast on proof level: [[axiom-formally-verifying-openssl-technical-report]] proves a Wasm build; this paper proves AArch64 machine code and trusts no compiler.
- Cites seL4 cost: [[sel4-proofs]]. Lean checkers: [[lean-comparator]].
- Prior Signal analyses it repairs: [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]].
