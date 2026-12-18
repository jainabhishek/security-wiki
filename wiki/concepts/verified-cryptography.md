---
title: Verified cryptography
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [cryptography, formal-verification, hacl, symcrypt, openssl]
---

# Verified cryptography

> Verified cryptography is crypto code that has a machine-checked proof tying it to a written specification, with a stated scope, a stated trusted base, and stated gaps.

## Definition

A proof about crypto code answers one narrow question: does this code do what the specification says? The specification is usually a standard such as FIPS 202 (SHA-3) or FIPS 203 (ML-KEM) written in a proof language ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]). The proof usually covers memory safety and functional correctness. Side channels (timing and cache leaks) are mostly outside the proof ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[axiom-formally-verifying-openssl-technical-report]]).

The sources show five approaches.

- **Write in a proof language, compile to C.** HACL* and EverCrypt are written in F* and compile to C and assembly ([[hacl-evercrypt-manual]]). Project Everest reports that HACL* proves memory safety, functional correctness, and secret independence ([[project-everest]]).
- **Prove existing C against a Cryptol spec.** SAW uses symbolic execution and SAT or SMT solvers to show that C, Java, or Rust code matches a Cryptol spec ([[galois-saw-software-analysis-workbench]], [[galois-cryptol]]). AWS-LC and s2n use this ([[aws-lc-verification-specs-proofs-aws-libcrypto]], [[link-continuous-formal-verification-amazon-s2n]]).
- **Prove C inside Coq with a program logic.** The Verified Software Toolchain and CompCert carry a proof from C to assembly ([[princeton-verified-software-toolchain]], [[usenix-verified-correctness-security-openssl-hmac]]).
- **Write Rust, translate to Lean, prove.** Microsoft does this for SymCrypt with Aeneas ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]). See [[rust-verification]].
- **Prove a compiled artifact.** Axiom proves a WebAssembly build of OpenSSL ([[axiom-formally-verifying-openssl-technical-report]]). DeepMind proves an AArch64 build of libsignal ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). See [[protocol-verification]].

Every claim needs its scope. See [[formal-verification]], [[specification-gap]], and [[proof-trust-base]].

## Why it matters

Crypto bugs are rare in volume but severe in effect, and tests do not find them well. The s2n handshake proof found a real bug ([[link-continuous-formal-verification-amazon-s2n]], `peer-reviewed`, 2018). The Axiom team says its OpenSSL proof found "several subtle logical issues" that fuzzing missed, with no bug named yet ([[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], `vendor-claim`, 2026-12-16).

People also write weak crypto with AI help. In a 2022 study, 3% of assistant users wrote a secure ECDSA signing solution against 21% of the control group ([[arxiv-do-users-write-more-insecure-code-ai]], `peer-reviewed`, ACM CCS 2023). The sample was small and the model was an early one, so it does not describe current assistants ([[arxiv-do-users-write-more-insecure-code-ai]]).

AI is also finding weaknesses in crypto designs. Anthropic reports an attack on HAWK-256, a candidate signature scheme, that cuts the expected cost from 2^64 to 2^38 ([[anthropic-discovering-cryptographic-weaknesses-claude]], `vendor-claim`, 2026-07-28). It reports a 200 to 800 times speedup on a 7-round version of AES-128, and says neither result affects production systems ([[anthropic-discovering-cryptographic-weaknesses-claude]]).

The move to post-quantum algorithms adds new code that needs proof. Harmonic names an NSA announcement and a June 2026 executive order as its motive ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]).

## What to do

1. **Use vetted, standard algorithms and libraries. Do not design or tweak crypto in your own code.** Do not adopt candidate algorithms such as HAWK in production ([[anthropic-discovering-cryptographic-weaknesses-claude]]). Wrap crypto in internal helpers so an assistant has little room to pick weak primitives ([[arxiv-do-users-write-more-insecure-code-ai]]).
2. **When you pick a library, ask for a scope table.** It lists algorithm, platform, compiler, and a named caveat for each assumption. AWS-LC publishes one ([[aws-lc-verification-specs-proofs-aws-libcrypto]]). In AWS-LC the verified subset is SHA-2 (384 and 512), HMAC with SHA-384, AES-KW(P) 256, and AES-GCM 256 ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
3. **Check that your build matches the verified build.** The AWS-LC proofs run on Clang 10 output for C and Clang 10 or 14 output for assembly, on named CPU platforms ([[aws-lc-verification-specs-proofs-aws-libcrypto]]). The OpenSSL proof covers a Wasm build and says native builds are not covered ([[axiom-openssl-formally-verified]]).
4. **Write the scope, not "X is verified".** For OpenSSL write: TLS 1.3 client only, one fixed configuration, Wasm build, no side-channel proof ([[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-formally-verifying-openssl-technical-report]]).
5. **Ask for the toolchain and the checker.** Ask for the Lean version, the `#print axioms` output of each headline theorem, and the replay command ([[arxiv-much-can-you-trust-lean-4-hardware]]). Lean's kernel had a soundness bug up to v4.31.0, so the version matters ([[oss-security-lean-4-kernel-soundness-bug]]).
6. **For a proof you run yourself, fail CI on `sorry`, user axioms, and `debug.skipKernelTC`.** Replay the built modules with `leanchecker`, and check that CI compiles the module that holds the headline theorem ([[arxiv-much-can-you-trust-lean-4-hardware]]).
7. **Re-run proofs in CI on every code change.** s2n replayed its proofs 956 times in about a year, with three manual updates ([[link-continuous-formal-verification-amazon-s2n]]). Add negative tests: patch in a realistic bug and confirm the proof fails ([[link-continuous-formal-verification-amazon-s2n]]).
8. **Test your specification against official test vectors before you prove anything.** Microsoft does this for SymCrypt ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]). Review the specification and the main theorem by hand, because the proof does not check them ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
9. **Publish a list of trusted models and axioms with each proof release.** This covers intrinsics, pointer wrappers, and the Rust standard library ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
10. **Keep AI agents out of the trusted base.** Agents may write proofs. A checker accepts or rejects them. Agents may not edit specifications, axioms, or implementations without human approval ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]]).
11. **Test for side channels separately.** No source here proves constant-time behavior for SymCrypt or OpenSSL ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[axiom-formally-verifying-openssl-technical-report]]). A taint analysis built on Charon found no constant-time violations in three tested libraries and re-found KyberSlash in an older ML-KEM ([[arxiv-charon-analysis-framework-rust]]).
12. **Plan for crypto agility.** Store the algorithm name next to each key or signature so you can change it without a rewrite ([[anthropic-discovering-cryptographic-weaknesses-claude]]).
13. **Keep crypto libraries on a fast update path.** Expect more AI-found bugs, and watch OpenSSL advisories for fixes that the Axiom work triggers ([[anthropic-discovering-cryptographic-weaknesses-claude]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]]).

## Evidence

- `peer-reviewed`: the s2n HMAC, DRBG, and handshake proofs ([[link-continuous-formal-verification-amazon-s2n]]); the OpenSSL HMAC proof in Coq ([[usenix-verified-correctness-security-openssl-hmac]]); SampCert, a Lean proof of differential-privacy samplers deployed in AWS ([[arxiv-verified-foundations-differential-privacy]]); the AI-assistant study ([[arxiv-do-users-write-more-insecure-code-ai]]).
- `preprint`: the SymCrypt Lean report ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]); CryptoProver ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]); the Lean hardware audit ([[arxiv-much-can-you-trust-lean-4-hardware]]); the zero-knowledge circuit paper ([[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]]); AlphaProof Code ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- `docs`: AWS-LC, HACL*, F*, Cryptol, SAW, VST, and the `lean-openssl` repository ([[aws-lc-verification-specs-proofs-aws-libcrypto]], [[hacl-evercrypt-manual]], [[fstar-lang-f]], [[galois-cryptol]], [[galois-saw-software-analysis-workbench]], [[princeton-verified-software-toolchain]], [[axiom-lean-openssl-lean-4-specification-tls-1]]).
- `vendor-claim`: Microsoft on SymCrypt in Windows Insider builds ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]), Harmonic on libcrux ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]), Axiom on OpenSSL, Project Everest deployments ([[project-everest]]), and Anthropic on cryptanalysis. Outsiders cannot yet confirm the numbers in these sources.
- The HACL* deployment list (Firefox NSS, Linux, mbedTLS, Tezos, ElectionGuard, WireGuard) is the project's own report. The landing page gives no dates, versions, or proof statements ([[hacl-evercrypt-manual]]).

## Tools and standards

- [[fstar-and-hacl-star]], [[saw-and-cryptol]], [[lean]], [[rocq]], [[compcert]], [[aeneas]], [[verus]], [[cbmc]], [[lean-openssl]], [[code-proof]], [[alphaproof-code]], [[aristotle]]
- Organizations: [[microsoft]], [[aws]], [[galois]], [[harmonic]], [[axiom-math]], [[google-deepmind]], [[lean-fro]], [[anthropic]]
- Standards named in the sources: FIPS 202, FIPS 203, FIPS 198-1, FIPS 180-4, RFC 8439, and RFC 9846 ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[usenix-verified-correctness-security-openssl-hmac]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[axiom-formally-verifying-openssl-technical-report]]).

## Related concepts

- [[rust-verification]]: how the Rust crypto proofs work.
- [[protocol-verification]]: proofs about protocol designs rather than code.
- [[formal-verification]], [[specification-gap]], [[proof-trust-base]], [[program-logics]], [[ai-assisted-formal-verification]].
- [[memory-safety]] and [[ai-generated-code-risks]].

## Contradictions / open questions

- **"First" claims.** DeepMind's blog calls its Signal result the first verification of a widely deployed crypto protocol implementation "by any method" ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], 2026-11-10). Project Everest lists a verified Signal protocol core and the HACL* manual lists LibSignal* as a verified application ([[project-everest]], [[hacl-evercrypt-manual]]). Axiom calls its OpenSSL result the first proof for the TLS 1.3 client. Its own report cites the 2015 Coq proof of OpenSSL HMAC as prior work ([[axiom-formally-verifying-openssl-technical-report]], [[usenix-verified-correctness-security-openssl-hmac]]). The scopes differ, so these claims do not directly conflict.
- **Blog and paper disagree in strength.** The DeepMind blog says "mathematically proving code runs correctly without flaws". The paper lists a trusted base, assumptions, and uncovered scenarios ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Use the paper.
- **Size of the trusted Lean code for Signal.** The DeepMind paper says about 26,000 lines of trusted specifications and AArch64 semantics ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], 2026-11-10). The Beneficial AI Foundation post says about 26 kLOC of Lean for AArch64 semantics alone ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], 2026-11-10). The paper's semantics file is 7,532 lines. Check which figure is right.
- **AWS-LC and SAW.** The README says new proof work moved to `s2n-bignum` (HOL Light) and CBMC. The older SAW and NSym proofs stay in CI ([[aws-lc-verification-specs-proofs-aws-libcrypto]]). A statement "AWS-LC is verified with SAW" is true only for the named subset. The Galois pages list SAW support for Rust, while the 2018 s2n paper covers C, Java, and Cryptol ([[galois-saw-software-analysis-workbench]], [[link-continuous-formal-verification-amazon-s2n]]).
- **Generated verified code and size limits.** In 2018 the s2n authors said generated verified code (Everest, HACL*) did not meet AWS size and speed limits for a whole TLS stack ([[link-continuous-formal-verification-amazon-s2n]]). Later sources list HACL* in Firefox, Linux, and Python ([[fstar-lang-f]]). The sources do not say whether the limits changed.
- **When SymCrypt Rust ships.** Microsoft says the proved ML-KEM and SHA-3 Rust code ships in Windows Insider builds today (July 2026) ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]). The September 2026 report says SymCrypt plans to ship compiled Rust through the Eurydice Rust-to-C compiler ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]). The sources do not say which path the Insider build uses.
- **Lean trust base.** The Lean FRO slides say the Lean compiler is outside the trusted base. The Lean 4.12 post says `bv_decide` proofs use `Lean.ofReduceBool`, which puts the compiler in the trusted base for those proofs ([[lean-scalable-software-verification-lean-4]], [[lean-4-12-0-release-post]]). The SymCrypt report lists `native_decide` and `bv_decide` soundness as trusted ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
- **Missing Lean versions.** The Axiom, DeepMind, Microsoft, and Harmonic sources name no Lean version. `lean-openssl` pins Lean v4.35.0, which is after the kernel fix ([[axiom-lean-openssl-lean-4-specification-tls-1]]).
- **Scope of `lean-openssl`.** The repository holds a Lean specification, an RSA-PSS unforgeability proof, and an HTTPS demo with unverified I/O. It does not claim that OpenSSL's C code meets the spec ([[axiom-lean-openssl-lean-4-specification-tls-1]]).
- **Open:** the Harmonic post links an Aristotle project that this wiki has not opened, and it names no Lean version, checker, or Rust model ([[harmonic-proving-libcrux-ml-kem-against-fips-203]]). Cryspen's earlier `libcrux` proof record was not read.

## Appears in

[[anthropic-discovering-cryptographic-weaknesses-claude]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]], [[arxiv-charon-analysis-framework-rust]], [[arxiv-do-users-write-more-insecure-code-ai]], [[arxiv-much-can-you-trust-lean-4-hardware]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], [[arxiv-verified-foundations-differential-privacy]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[axiom-openssl-formally-verified]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[fstar-lang-f]], [[galois-cryptol]], [[galois-saw-software-analysis-workbench]], [[hacl-evercrypt-manual]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]], [[lean-4-12-0-release-post]], [[lean-fro]], [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]], [[lean-scalable-software-verification-lean-4]], [[lean-theorem-proving-industry-lean]], [[link-continuous-formal-verification-amazon-s2n]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[oss-security-lean-4-kernel-soundness-bug]], [[princeton-verified-software-toolchain]], [[project-everest]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], [[usenix-verified-correctness-security-openssl-hmac]]
