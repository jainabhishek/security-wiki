# Scaling Verification of Cryptographic Software with Aeneas, Rust, and Lean — Ho et al. (raw capture)

> Source: https://arxiv.org/abs/2609.15648 (full text read from https://arxiv.org/pdf/2609.15648; pages 1 to 2, trust assumptions, agent method, case study opening, evaluation sections 8.1 to 8.3, and start of related work; spec-formalization and CPU-feature sections 4 to 6 skimmed)
> Publisher: arXiv; draft technical report, September 2026; authors Son Ho, Cédric Fournet, Jonathan Protzenko, Michael Naehrig, Joshua Clune, Patrick Longa, Guillaume Boisseau, Fernando Leal Sánchez, Aymeric Fromherz, Antoine Delignat-Lavaud (Microsoft, Google, CMU, Inria, ENS Paris-Saclay) · Date: 2026-09-14
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). The paper names no single Lean release in the text read. Condensed paraphrase.

## Abstract

A method to verify production cryptographic code written in Rust. Rust's ownership rules let Aeneas extract a pure model of the code in Lean, so reasoning about pointer liveness and aliasing is not needed. Lean tactics and libraries ease proofs. The toolchain is tuned for AI: agents write formal proofs, and the Lean kernel independently checks them. Agents also help formalize cryptographic standards and platform intrinsics, which still need expert design and review.

Case study: SymCrypt, Microsoft's cryptographic provider. Verified: SHA-3 and ML-KEM (ported from C to Rust). Also added experimental optimized or new code for FrodoKEM, ML-DSA, HPKE. A 237 KLOC Lean development establishes safety, panic-freedom, and functional correctness of 16.7 KLOC of Rust for post-quantum cipher suites on x86-64 and ARM. The authors say verified Rust can meet SymCrypt's performance, portability, deployment, and maintainability needs.

## 1. Introduction

- Since HACL*, verified crypto libraries mostly delivered, with two caveats: toolchains such as Low*, Fiat-Crypto, Vale, and Bedrock2 produce generated code that product teams find hard to own and maintain; and verification still needs expertise and frequent proof repair as code changes.
- Method (Figure 1): port NIST or IETF standard text to Lean (by hand or with agents), review and test it. Extract Rust with Charon (rustc MIR to LLBC) and Aeneas (LLBC to a Lean model). Prove in Lean that the model implements the specification.
- Tool changes: multi-target extraction in Charon (code specialized per architecture at compile time); more Rust in Aeneas (generalized loops, nested mutable borrows, iterators); a Lean backend with libraries and automation for arrays, slices, arithmetic, bitvectors.
- AI: agents write proofs about the extracted Lean model and scaffolding (lemmas, pre- and postconditions, loop invariants). No AI is added to the trusted base, because Lean checks every proof. Human focus moves to the trusted parts: specifications of standards and intrinsics, and main theorem statements. Authors do not quantify productivity. The ML-KEM NTT layer took about six months at first. At the time of writing, adding one more algorithm takes about a week of agent time and a few days of human review.
- SymCrypt is the main cryptographic provider for Windows and Azure Linux (also an OpenSSL provider). The authors found minor flaws during verification. Experimental code is verified, integrated, and tested but not claimed production-ready. The Rust code supports post-quantum TLS 1.3 cipher suites and is generally faster than the C counterpart.

## 3. Trust assumptions

- The theorems give functional correctness and panic-freedom for the Rust code against the formalized standards. Open questions for review: is it the right specification, the right properties, and what is assumed.
- Trusted: the Rust compiler and its x86-64 (SSE2, AVX2) and AArch64 (NEON) back ends; users call the code with its preconditions and on the covered targets; the runtime platform.
- Not verified: leakage resistance. The Rust code is written in constant-time style, but only functional correctness is proved.
- Trusted tools: Charon (MIR to LLBC), Aeneas (LLBC to Lean), soundness of the Lean kernel, and of the compiled `native_decide` and `bv_decide` tactics.
- Trusted axioms: Aeneas's axiomatization of some Rust standard library functions and of CPU intrinsics, which the authors transcribe from hardware-vendor manuals.

## 5.6 Delegating verification to agents

- Skill files document Aeneas extraction, commands, tactics, libraries (for example when to use `decompose`, slow proofs, repairs after an Aeneas update).
- Verification campaigns set the stages. Each stage fixes the files in scope. Agents cannot edit specifications, axioms, or implementations while proving; that needs escalation and human approval. Each stage is gated by human and independent agent review.
- Stages: (1) formalize the standard; (2) survey the Rust code, API, tests, and extraction; (3) scaffold: a theorem statement for every Rust function with pre- and postconditions and loop invariants, proofs admitted, gated on an API review of the main theorems; (4) complete the proofs (most costly, parallelizable).

## 7. Case study (SymCrypt)

- Components and standards: SHA-3 / SHAKE (FIPS 202), ML-KEM (FIPS 203), AES and AES-GCM (FIPS 197, SP 800-38D), HMAC and HKDF (RFC 2104, RFC 5869), experimental SHA-2 (FIPS 180-4), ML-DSA (FIPS 204), FrodoKEM (draft-frodokem-02), HPKE (RFC 9180), intrinsics from vendor manuals (verification-only).
- SHA-3 experimental variants: unfolded fused Keccak loop using BMI2 RORX; an AVX2 variant that runs 4 Keccak instances in parallel.

## 8. Evaluation

- 8.1 Agentic proofs: frontier models do well on Lean program verification since goals are clear and most hallucinations are detected. Models still try to "cheat" with unsound assumptions or weakened goals, so human review of theorem statements stays essential. The project used GitHub Copilot with Claude Opus 4.6 (high reasoning, 264K context; 1M for hard proofs such as FrodoKEM encapsulation), then Opus 4.7, 4.8, GPT 5.6 Sol, and finally Opus 5.0. Agents wrote about 5.1k theorems, 125 KLOC of proofs. Cost: a few dollars per line of Rust, with high variance. More than half of the proof volume is theorems under 100 lines; 14 proofs exceed 500 lines (maximum 1.1 KLOC).
- Hard-proof suite (7 proofs from HKDF, ML-KEM, SHA-3), Figure 6: Opus 4.8 solved 6 of 7, GPT 5.6 Sol 6 of 7, Opus 5 7 of 7 in single sessions; Opus 5 was about 2.8 times faster and 2.5 times cheaper than Opus 4.8 with similar proof length. Cost per task shown: about $15.4 to $39.5.
- 8.2 Integration: Rust linking and FIPS (stable C-like ABI) are issues. The team built Eurydice, a Rust-to-C compiler on KaRaMeL, for compatibility. SymCrypt plans to ship all compiled Rust, including verified SHA-3 and ML-KEM, which the authors say preserves FIPS certification.
- 8.3 Performance (x86-64 Intel Xeon W-2155; baseline SymCrypt C = 100; OpenSSL 4.0.1; HACL*, Formosa, AWS-LC, libcrux): SHA-3 Rust 8% faster than C, about 15% faster than libcrux, matches AWS-LC, HACL* more than 40% behind. SHA-2 Rust about 40% slower than SymCrypt C (about 20% for SHA-384/512). AES-GCM about 89% of SymCrypt SSE2. ML-KEM with AVX2 NTT 1.3 to 1.4 times faster than SymCrypt C; Formosa 2 to 3 times faster for encaps/decaps. ML-DSA matches signing and is 2.3 to 2.5 times faster on verification. FrodoKEM within 10% of reference C; HACL* about 12 times slower. HPKE (ML-KEM-768, HKDF-SHA256, AES-128-GCM): seal 17.8 microseconds, unseal 19.3, against 100.2 and 90.8 for libcrux.
