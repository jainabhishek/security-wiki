# OpenSSL, formally verified — Axiom Math (raw capture)

> Source: https://openssl.axiommath.ai
> Pages read: https://openssl.axiommath.ai (project site); https://axiommath.ai/research/verifying-openssl/ (blog post, 2026-12-16); https://axiommath.ai/research/technical-report-openssl/ (technical report, 2026-12-16). The proofs and the `lean-openssl` repo were not read.
> Publisher: Axiom Math (with the OpenSSL Foundation) · Date: 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Dec 2026 vendor announcement, no outside review seen.

## Project site

- Claim: Axiom compiled OpenSSL's TLS 1.3 client to WebAssembly and proved in Lean that whenever it returns an answer, the answer equals the answer of a human-readable Lean reference implementation of TLS 1.3.
- Numbers on the site: 345k lines of WebAssembly verified; more than 11 million lines of Lean checked by Lean's kernel; about 25,000 pull requests by Axiom agents; reference implementation `AxiomMath/lean-openssl` of about 14,000 lines of Lean.
- Chain: OpenSSL 4.1.0 C code, compiled by clang, to `tls_client.wasm`, imported into Lean, proved equal to `lean-openssl`, read against RFC 9846.
- What is checked: the compiled WebAssembly itself. Native builds of OpenSSL are not covered.
- Not covered (site wording): the proof is for one TLS 1.3 connection in a fixed setup; it does not show the program always finishes; it does not cover side-channel resistance; it does not cover the server side.

## Blog post (Axiom, 2026-12-16)

- Announced with the OpenSSL Foundation: "first formal proof of functional correctness for the OpenSSL TLS 1.3 client". Quote from Matt Caswell (OpenSSL Foundation Executive Director): Axiom shared findings responsibly and gave time to assess.
- Approach: compile to Wasm (typed functions, explicit control flow), write `lean-openssl` in Lean 4, prove equal outputs for supported setups.
- Axiom reports the proofs surfaced "several subtle logical issues" in OpenSSL that fuzzing and testing had missed. They are being fixed privately before public advisories. No details given.
- Extra result: using Lean-checked computational bounds, Axiom proved that forging OpenSSL RSA-PSS signatures without the private key is as hard as breaking the underlying cryptographic assumptions.

## Technical report (Axiom, 2026-12-16)

- Target: a Wasm binary built from OpenSSL production C code with clang 23.1.1. Axiom defines operational semantics for Wasm in Lean.
- Theorem: a standalone client running the Wasm binary and `lean-openssl` give identical output bytes on termination, against an untrusted server.
- Scope and assumptions (listed on the page): multi-threading and architecture-specific assembly are off at build time; fixed configuration (TLS 1.3 only, X25519MLKEM768 and X25519 key exchange, RSA certificates, default cipher suites, standard certificate and hostname checks); in-memory BIOs, not sockets; one client connection; seven API functions modeled (`SSL_connect`, `SSL_read_ex`, `SSL_write_ex`, `SSL_shutdown`, `SSL_get_error`, `BIO_write`, `BIO_read`); connect first, then reads and writes in any order, then shutdown; buffers within 1 GiB; server certificate keys RSA, Ed25519, or ECDSA P-384; listed signature schemes; no IP or AS-number extensions; every trust anchor has an RSA key; proofs cover results on termination only; no claims after out-of-memory or retry-limit events; no side-channel or timing claims; memory allocation assumed to succeed within Wasm's 4 GiB address space.
- Spec: `lean-openssl` is built from RFC 9846 and is executable, so it can be cross-fuzzed and diff-tested against native OpenSSL. It records implementation choices (for example random bytes come from a three-level AES-256 CTR_DRBG hierarchy) and OpenSSL deviations from the RFC (for example OpenSSL accepts wildcard hostnames such as `m*.example.com`, which RFC 9525 does not).
- RSA-PSS result: verification is sound, forgery reduces to standard hardness assumptions, and an RFC deviation (accepting signatures shorter than k octets) breaks strong unforgeability by allowing malleability, but standard new-message unforgeability still holds.
- Background cited by Axiom: Heartbleed (2014), OSS-Fuzz since 2016, earlier OpenSSL HMAC proof in Rocq, an earlier formal analysis of the TLS 1.3 handshake state machine.
