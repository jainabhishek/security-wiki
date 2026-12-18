---
title: Protocol verification
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [protocols, tamarin, proverif, tls, signal]
---

# Protocol verification

> Protocol verification proves that the design of a protocol resists a stated attacker, using a model of the protocol and a tool that checks the model.

## Definition

A protocol is a set of message rules between parties, such as the TLS handshake or the Signal key exchange. Protocol verification checks the design, not the code. There are two kinds of model.

- **Symbolic model (Dolev-Yao).** The attacker reads, blocks, and forges messages, but cannot break the cryptography ([[proverif]]). Cryptography is idealized, so a proof holds for the model and not for an implementation ([[tamarin-prover]]). Tamarin takes multiset-rewriting rules and properties in first-order logic, and it proves them for an unbounded number of sessions or returns an attack graph ([[tamarin-prover]]). ProVerif takes a process model and a query such as `attacker(s)`, and it checks reachability and equivalence properties ([[proverif]]).
- **Computational model.** The attacker is a bounded program, and the result is a bound on its advantage under stated assumptions. CryptoVerif does this ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]).

Tools differ in how they fail. Tamarin may not terminate, because the problem is undecidable, so it has an interactive mode ([[tamarin-prover]]).

A newer step ties a protocol proof to running code. Three methods appear in the sources.

- **Runtime monitoring.** SpecMon checks observed traffic from an app against a model that Tamarin can also verify ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]).
- **Proof about a compiled artifact.** DeepMind proves symbolic and computational theorems about an AArch64 build of libsignal ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Axiom proves a Wasm build of the OpenSSL TLS 1.3 client equals a Lean specification ([[axiom-formally-verifying-openssl-technical-report]]).
- **Proof about source code.** Math Inc and Galois aim to link a Tamarin model to the Linux WireGuard handshake code (about 1,200 lines of C) ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[math-inc-brings-ai-driven-formal-verification]]).

## Why it matters

Protocol design errors are not fixed by a correct implementation. Proofs of designs have found real flaws.

- **PQXDH.** A CryptoVerif proof of version 1 failed under standard assumptions. The failure pointed to two design attacks: public key confusion and KEM re-encapsulation. Both were found in minutes on a laptop with 32 GB of RAM. Signal was not exploitable, because key sizes differ and a one-byte algorithm prefix is used. The team and Signal produced version 2 ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], `peer-reviewed`, 2024-08).
- **TLS 1.3 draft 21.** A Tamarin model showed that post-handshake client authentication gives weaker guarantees than expected. A client may keep using a session before the server has the authentication message ([[cispa-comprehensive-symbolic-analysis-tls-1-3]], `peer-reviewed`, 2017).
- **Apple iMessage PQ3.** A 32-lemma Tamarin model proves forward secrecy, post-compromise security, and post-quantum security against a "harvest now, decrypt later" attacker. It also shows that compromise of the long-term identity key affects every guarantee ([[usenix-formal-analysis-apple-s-imessage-pq3-protocol]], `peer-reviewed`, 2025-08).
- **WhatsApp Web.** Monitoring found that WhatsApp Web sends read receipts outside the Double Ratchet, so it ratchets less often than Signal Desktop. The authors show no attack ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], `preprint`, 2026-09).

Proofs of a design can also be wrong about the literature. DeepMind reports 15 gaps or bugs in the published computational analysis of the Double Ratchet ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], `preprint`, 2026-11-10).

## What to do

1. **Prefer a standard protocol with a published proof over a custom one.** TLS 1.3, Noise, and Signal-family protocols have models. The Tamarin site lists TLS 1.3, 5G-AKA, Noise, EMV, and iMessage PQ3 as case studies ([[tamarin-prover]]).
2. **Model any protocol change before you ship it.** This includes a post-quantum upgrade to an existing handshake. Use Tamarin or ProVerif for attacks and CryptoVerif for computational proofs ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]).
3. **Follow the hybrid-upgrade lessons.** Authenticate the added KEM key and ciphertext. Separate DH keys and KEM keys by domain. Separate old and new protocol keys ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]).
4. **Model many compromise cases, and model confusion between key types.** ProVerif's built-in primitives already include domain separation, so it misses confusion attacks until you model them ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]).
5. **Record the scope of each proof.** Name the model type (Dolev-Yao or computational), the protocol version (draft 21 is not RFC 8446), and the properties: secrecy, authentication, forward secrecy, post-compromise security, key compromise impersonation ([[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
6. **Keep long-term identity keys in hardware**, such as a secure enclave. The PQ3 proof shows that their compromise affects every guarantee ([[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]).
7. **Check production behavior against the model.** Keep a detailed model for monitoring and an abstract model for proof, and document how they relate ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]).
8. **Add fault-injection tests for the monitor.** Reuse a key, skip a signature check, and leak a secret. SpecMon caught these, but it cannot see a secret hidden in message content ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]).
9. **Re-run proofs in CI after each protocol or code change.** Signal ships often, and the Beneficial AI Foundation says a continuous process is needed ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]).
10. **Budget machine time.** The TLS 1.3 model needs over 10 GB of RAM to load and up to 100 GB during proofs. A PQ3 lemma needs about 7 hours and 20 GB, and others up to 100 GB ([[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]).
11. **Ask for the list of what is not proved.** The Beneficial AI Foundation warns against "formal-washing", for example a headline that "Signal is proved secure" ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]).
12. **Treat a proof about a model as a proof about a model.** If you claim an implementation property, keep the code-level proof and the protocol-level proof apart ([[axiom-formally-verifying-openssl-technical-report]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).

## Evidence

- `peer-reviewed`: the TLS 1.3 draft 21 analysis ([[cispa-comprehensive-symbolic-analysis-tls-1-3]]), the PQXDH analysis ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]), and the PQ3 analysis ([[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]). Apple supported the PQ3 work, and the authors worked from documents Apple supplied ([[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]).
- `preprint`: SpecMon on Signal and WhatsApp, with Tamarin 1.11.0 ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]) and the AlphaProof Code paper ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- `docs`: the Tamarin and ProVerif sites. Neither states a tool version ([[tamarin-prover]], [[proverif]]). The ProVerif page says "proven sound", which covers the tool inside the symbolic model only ([[proverif]]).
- `vendor-claim`: Axiom's OpenSSL result ([[axiom-formally-verifying-openssl-technical-report]], [[axiom-openssl-formally-verified]]), DeepMind's blog ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]), the Galois and Math Inc WireGuard work ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[math-inc-abstraction-considered-helpful]], [[math-inc-brings-ai-driven-formal-verification]]), and the Lean FRO talks ([[lean-theorem-proving-industry-lean]], [[lean-scalable-software-verification-lean-4]]).
- Scope of the DeepMind result: one-to-one sessions of `libsignal` v0.105.4 with `spqr` v1.6.0, an AArch64 build, about 6.5 million lines of Lean proof on about 26,000 lines of trusted specification and semantics. The computational bound is vacuous at large scale. Quantum attackers (in the computational model), group messaging, multi-device state, and side channels are not covered ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Scope of the SpecMon result: Signal Desktop 8.4.0-alpha.1 and WhatsApp Web 2.3000.1029798056. It proves authentication and initial-root-key secrecy, not forward secrecy of Double Ratchet message keys or Sealed Sender privacy ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]).

## Tools and standards

- [[tamarin-prover]], [[proverif]], [[lean]], [[alphaproof-code]], [[lean-openssl]], [[code-proof]], [[fstar-and-hacl-star]]
- [[galois]], [[math-inc]], [[axiom-math]], [[google-deepmind]], [[lean-fro]]
- Protocol documents named: TLS 1.3 (draft 21 and RFC 8446), RFC 9846, PQXDH, and the Signal Triple Ratchet ([[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[axiom-formally-verifying-openssl-technical-report]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- Project Everest produced a verified Signal protocol core and a TLS record layer. Its miTLS handshake proof stayed incomplete ([[project-everest]]).

## Related concepts

- [[verified-cryptography]]: proofs about the code that runs the primitives.
- [[formal-verification]], [[specification-gap]], [[proof-trust-base]].
- [[ai-assisted-formal-verification]]: agents wrote the Signal and WireGuard proofs.
- [[rust-verification]]: the libsignal and SymCrypt code is Rust.
- [[program-logics]]: the reasoning rules behind code-level proofs.

## Contradictions / open questions

- **Who proved what for Signal.** The Beneficial AI Foundation says it verified the Dalek library and PQXDH work with Galois, and Google DeepMind covered other protocols. It lists open items: ML-KEM Braid, SPQR, SCKA Messaging, and anonymous credentials ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], 2026-11-10). The Lean FRO history says the Signal program is at 80% (November 2026) ([[lean-fro]]). The DeepMind paper reports PQXDH and the Triple Ratchet as proved in two models ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). The sources do not reconcile "80%" with the open list.
- **Size of the trusted code.** The DeepMind paper says about 26,000 lines of trusted specification and semantics. The Beneficial AI Foundation says about 26 kLOC of Lean for AArch64 semantics ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]). The paper's semantics file is 7,532 lines.
- **Blog and paper.** The DeepMind blog says "mathematically proving code runs correctly without flaws". The paper lists a trusted base and uncovered scenarios ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Use the paper. The paper also says its symbolic proof treats cryptography as perfect.
- **Where to prove: source or binary.** Math Inc argues against proving binaries first. Abstractions keep structure, and a binary proof still needs a trusted account of what the binary means ([[math-inc-abstraction-considered-helpful]], undated). DeepMind and Axiom prove binary or Wasm artifacts ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[axiom-formally-verifying-openssl-technical-report]]). Math Inc gives no proof of the handshake yet ([[math-inc-brings-ai-driven-formal-verification]]).
- **WireGuard timing claim.** Galois says the AI-driven work took three months against 1 to 3 years by manual methods, and gives no basis for the estimate. The article names no proof tool, checker, or code version ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], 2026-11-30).
- **Specification effort.** Galois wrote about 60% of the specifications by hand and does not know if 40%, 20%, or 5% would be enough. It says AI-driven specification seems to need at least one domain expert ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- **Signal's Kyber versions.** The DeepMind paper notes that `libsignal` uses Kyber1024 in PQXDH (a round-3 predecessor of ML-KEM-1024) and ML-KEM-768 in SPQR ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). The PQXDH paper analyzes version 1 and proves version 2 ([[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]). The sources do not say which version each libsignal release implements.
- **Missing versions.** No source gives a ProVerif version, and the PQXDH and PQ3 papers name no tool versions. Only the SpecMon paper names Tamarin 1.11.0 ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]). The Lean version is missing from the DeepMind, Axiom, and Math Inc sources, so the 2026 Lean kernel bug rule cannot be applied to them ([[oss-security-lean-4-kernel-soundness-bug]]).
- **Open:** no source shows that a symbolic proof of a design survives a change in the real implementation. Monitoring covers observed sessions only. Group messaging and linked devices are not modeled ([[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]).

## Appears in

[[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[axiom-openssl-formally-verified]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[lean-scalable-software-verification-lean-4]], [[lean-theorem-proving-industry-lean]], [[lean-fro]], [[math-inc-abstraction-considered-helpful]], [[math-inc-brings-ai-driven-formal-verification]], [[oss-security-lean-4-kernel-soundness-bug]], [[project-everest]], [[proverif]], [[tamarin-prover]], [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]
