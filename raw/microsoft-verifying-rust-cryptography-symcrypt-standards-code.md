# Verifying Rust cryptography in SymCrypt, from standards to code — Microsoft Research blog (raw capture)

> Source: https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/
> Publisher: Microsoft Research (Son Ho, Cedric Fournet, Antoine Delignat-Lavaud, Samuel Lee, Jason Fisher, Jessica Krynitsky) · Date: 2026-07-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Whole post read. Code samples were not reproduced.

## At a glance (post's list)

- SymCrypt develops new verified cryptography using Rust, Aeneas, and Lean.
- The proofs show the code safely and correctly implements standard algorithms, notably post-quantum cryptography.
- First release: verified code, specs, properties, and proofs for SHA-3 and ML-KEM.
- Aeneas verifies a large subset of Rust and gives automation in Lean.
- Agents write proofs that anyone can check independently.

## Introduction and motivation

- Testing and audits are not enough for crypto. Shipped code has reductions, bit tricks, SIMD intrinsics, and portability layers, so it rarely looks like the standard.
- Microsoft announced in June 2025 ("June last year") that new SymCrypt algorithms in Rust would be verified. SymCrypt is the cryptographic provider used in Windows and Azure.
- Two layers of assurance: Rust rules out broad classes of memory-safety bugs; Lean proofs show functional correctness against specifications derived from standards.
- Figure 1 splits work: agents (stochastic) write proofs and intermediate properties; tools are deterministic (compilation, code extraction, proof checking). Humans review the formalization of standards and the main properties.

## Status

- An open-source SymCrypt branch holds the specs and proofs next to the Rust code.
- The first release has complete proofs for the Rust ML-KEM and SHA3 code that ships in Windows Insider builds today.
- The same workflow is being extended to more Rust-native algorithms, for example AES-GCM, FrodoKEM, and ML-DSA.

## Standards to Lean specifications

- The Lean spec follows the standard's structure (NIST spec, IETF RFC) so reviewers can compare them side by side. Specs are executable and are run against official test vectors to catch transcription errors.
- Example: the ML-KEM number-theoretic transform (NTT) over 256 coefficients modulo q, with constant zeta = 17. The post also says a theorem links the model of the NTT to the intended operation over the polynomial ring.

## Connecting the spec to the code

- The team verifies the Rust code as engineers write it. Aeneas translates Rust's mid-level representation (MIR) into a pure Lean model; mutable borrows become value transformations.
- Example: Rust `fn ntt(&mut [u16; 256])` becomes `ntt : Array U16 256#usize -> Result (Array U16 256#usize)`. `Result` captures panics. The theorem: if the input array satisfies a well-formedness invariant, `ntt` returns the well-formed form of the result of `Spec.ntt`.
- Automation: Lean tactics for symbolic execution, arithmetic, arrays, and bit-vectors.

## Intrinsics and multiple architectures

- The code has x86-64 and aarch64 paths (SSE2 and Neon checks) plus a portable path. The toolchain compiles once per target and merges the models, so static `cfg` dispatch becomes dynamic dispatch in Lean.
- Low-level wrappers (raw pointers, platform instructions) are modeled by small reviewed Lean specs, or by Rust models tested against hardware docs. Surrounding safe Rust is proved against those models. This keeps the trusted surface narrow.

## Dashboards

- Generated dashboards show theorems in developer terms: preconditions, postconditions, covered functions, trusted models, remaining assumptions. When Rust code changes, models and proofs are regenerated and replayed; a broken proof signals either a needed proof update or a real discrepancy with the spec.

## Agentic proofs

- Agents help in two places: translating standards into Lean specs (audited because specs are executable and tested) and writing and maintaining proofs (unfolding models, applying helper specs, discharging arithmetic, repairing proofs after refactors).
- Agents work only on the proof side and need not change the Rust. The result is accepted only if Lean validates it and the final theorem has no unreviewed assumptions.
- The post says work that took months of specialist effort can be "accelerated dramatically". It gives no numbers.

## Conclusion

- Claim: verified crypto can be fast, portable, maintainable, and developer-owned, with machine-checked evidence that it implements the standards.
