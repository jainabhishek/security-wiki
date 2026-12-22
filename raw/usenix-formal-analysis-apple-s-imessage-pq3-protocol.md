# A Formal Analysis of Apple's iMessage PQ3 Protocol — Linker, Sasse, Basin (raw capture)

> Source: https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-595-linker.pdf
> Publisher: USENIX Security 2025 (ETH Zurich: Felix Linker, Ralf Sasse, David Basin) · Date: 2025-08
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 20 pages). Read in full: abstract, introduction, threat model, protocol model, properties, proof methodology, discussion, conclusion. Skimmed: related work, appendices. Condensed paraphrase.

## Abstract and contributions

- The authors build a Tamarin model of PQ3, Apple's device-to-device messaging protocol, and prove its secrecy and authentication properties with machine-checked proofs. Work was supported by Apple Inc.
- PQ3 starts a session with a custom post-quantum secure initialization. It then runs a Signal-style double ratchet extended with post-quantum, post-compromise security. It is a hybrid: elliptic curve Diffie-Hellman plus ML-KEM.
- PQ3 is used across Apple devices and under iMessage, FaceTime, HomeKit, and HomePod hand-off.
- Result: PQ3 gives strong guarantees against an active network adversary that can compromise any secret key, unless a key is explicitly excluded. These include forward secrecy, post-compromise security, and post-quantum security against "harvest now, decrypt later."
- Difference from Signal as the paper states it: PQ3 integrates the KEM into the ratchet and gives post-compromise security against active classical and harvest-now-decrypt-later adversaries. Signal uses a PQ KEM only in setup.
- Second contribution: Tamarin can verify a real protocol with nested, unbounded loops. The paper contradicts a common belief that looping protocols are out of scope for symbolic provers.
- The analysis found no attacks that need responsible disclosure.

## Requirements and threat model (Section 3)

- Secrecy: message secrecy, forward secrecy, post-compromise security. Authentication and replay protection: injective agreement on sender, receiver, counter `i`, message, and associated data.
- Adversary: active network attacker who can read, reorder, intercept, replay, and send messages. Strong randomness is assumed. Before a quantum computer exists, EC Diffie-Hellman is secure.
- By default the adversary may access every key. Each lemma lists the keys the adversary must not hold. A "harvest now, decrypt later" quantum adversary breaks all non-PQ primitives once it has a quantum computer, and honest parties no longer run the protocol.
- Footnote: PQ3 protects past sessions against quantum attackers. Active sessions rely on an elliptic curve signature scheme that a quantum computer can break.
- Assumption: the Apple IDentity Services key directory distributes authentic public keys. Key authentication is separate (Apple's Contact Key Verification).

## Model and proofs (Section 5)

- Tamarin: symbolic model, labeled multiset rewriting rules, backward search for a trace that violates the negated property. Undecidable in general, so no termination guarantee. Supports restrictions, equational theories, and induction.
- Secrecy is one lemma: the adversary cannot know a sent message unless it compromises at least one of four kinds of key material (referenced by the `SessionSecrets` fact). Dropping any of the non-trivial cases gives an attack.
- Challenges: nested loops (need induction and auxiliary lemmas) and "ghost sessions" (the prover claims a key leaks from an unrelated session, because keys derived by a KDF are modeled as non-atomic).
- Method: three kinds of auxiliary lemma: loop-jump lemmas, variable-linking lemmas, and adversary-construction lemmas. Six further lemmas only limit the search space.
- Model size: 32 lemmas, including a sources lemma and two executability lemmas (sanity checks that the protocol can run without an adversary).
- Effort: proofs use custom Python proof heuristics. Checking the injective agreement lemma takes about 7 hours and 20 GB RAM. Other lemmas need up to 100 GB RAM. About 2.5 person-months of work.

## Scope and limits (Section 5.5)

- Covers the protocol design as in documents Apple supplied. The implementation is not analyzed.
- Not modeled: session handling, long-term identity or pre-key rollover. Group messaging is only implicit (pairwise sessions).
- Symbolic models abstract details such as message lengths.
- Open question: whether PQ3's guarantees carry over to iMessage as implemented. The paper notes that for Signal, session handling in the app may lose post-compromise security even though the protocol has it.
- Advice from the key-compromise analysis: a long-term identity key affects all guarantees, so store it with extra care, for example in a secure enclave.
- Models and proofs are on Zenodo.
