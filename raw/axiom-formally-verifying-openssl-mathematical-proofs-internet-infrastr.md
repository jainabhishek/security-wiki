# Formally Verifying OpenSSL: Mathematical Proofs for Internet Infrastructure — Axiom Math (raw capture)

> Source: https://axiommath.ai/research/verifying-openssl/
> Publisher: Axiom Math (with the OpenSSL Foundation) · Date: 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 4,214 characters; whole page). Condensed paraphrase.

Announcement blog post by Axiom. It has a quote from Matt Caswell, Executive Director of the OpenSSL Foundation. Links: website openssl.axiommath.ai, code github.com/AxiomMath/lean-openssl, and a separate technical report.

## Announcement

- Axiom Math and the OpenSSL Foundation announce what they call the first formal proof of functional correctness for the OpenSSL TLS 1.3 client.
- Caswell's quote says Axiom shared its findings responsibly and gave OpenSSL time to assess them. He says this is how the Foundation wants researchers to work with it.
- Axiom's argument: OpenSSL has years of testing and continuous fuzzing. Black-box testing checks only scenarios that developers expect. A proof covers every execution path.

## Our approach: WebAssembly to Lean 4

- Axiom targets compiled WebAssembly (Wasm), so it does not rewrite the C code and does not trust a complex compiler toolchain. Wasm keeps typed functions and explicit control flow, and it is platform-independent.
- `lean-openssl`: a new implementation of the TLS 1.3 client written in Lean 4.
- The proof: for supported setups, the compiled Wasm binary and the Lean specification give the same outputs for every possible input.

## Bugs that fuzzing missed

- Axiom reports that the proofs surfaced "several subtle logical issues" in OpenSSL that years of fuzzing and testing had missed.
- Axiom works with the OpenSSL maintainers to fix them in private before public security advisories. The post names no bug and no CVE.

## Extending proofs to cryptography

- Axiom says it extended the proof to cryptographic security guarantees.
- Example: using Lean-checked computational bounds, it proved that forging an RSA-PSS signature against OpenSSL's implementation, without the private key, is as hard as breaking the underlying cryptographic assumptions.

## Future

- Axiom expects all critical infrastructure code to ship with machine-checked proofs.
- It refers formal-methods researchers, cryptographers, and auditors to the technical report for the proof architecture, theorem statements, and scoped assumptions.

The post gives no Lean version, no proof size, no effort figures, and no list of bugs.
