# Formally Verifying OpenSSL - Technical Report — Axiom Math (raw capture)

> Source: https://axiommath.ai/research/technical-report-openssl
> Publisher: Axiom Math · Date: 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 8,602 characters; whole page). Condensed paraphrase.

## Introduction (no heading)

- The report describes how Axiom shows safety and correctness guarantees for the OpenSSL TLS 1.3 client, using WebAssembly as an intermediate target.
- Release: `lean-openssl`, an executable specification of the TLS 1.3 client in Lean 4, plus cryptographic security proofs for its RSA-PSS implementation. It is a baseline for community inspection and later verification.
- Axiom reports that its proofs uncovered several issues in OpenSSL and that it works with maintainers on fixes before public disclosure.

## OpenSSL

- OpenSSL has hundreds of thousands of lines of C and over two decades of history.
- Report's context list: Heartbleed (CVE-2014-0160, 2014); continuous fuzzing in OSS-Fuzz since 2016; research on its state machine (protocol state fuzzing, FREAK, the ChangeCipherSpec injection bug CVE-2014-0224); a Rocq proof of the OpenSSL HMAC module; a formal analysis of the TLS 1.3 handshake state machine in OpenSSL.
- Axiom says end-to-end mathematical verification of the executable code "has remained elusive" until now.

## What was proven

- The proof target is a Wasm binary built from the OpenSSL production C code with clang 23.1.1. Axiom defines an operational semantics for Wasm in Lean.
- `lean-openssl` is a Lean formalization of TLS 1.3 built from RFC 9846. Axiom documented choices that the RFC leaves open and the places where OpenSSL deviates from the RFC.
- Theorem: a standalone client that runs the Wasm binary is equivalent to `lean-openssl` when it talks to an untrusted server. Both give identical output bytes when they stop.

### Scope and assumptions (the report's list)

- Multi-threading and architecture-specific assembly are disabled at build time.
- Fixed configuration: TLS 1.3 only; key exchange `X25519MLKEM768` and `X25519`; RSA certificates; OpenSSL's default cipher suites; standard certificate and hostname checks.
- The client uses OpenSSL memory BIOs (in-memory buffers) for network input and output, not sockets.
- The driver starts one client connection over in-memory buffers with the fixed configuration.
- Application operations are modeled with seven OpenSSL functions: `SSL_connect`, `SSL_read_ex`, `SSL_write_ex`, `SSL_shutdown`, `SSL_get_error`, `BIO_write`, `BIO_read`.
- Call order: connect first, then reads and writes in any order, then shutdown. Individual call buffers and unprocessed BIO data stay within 1 GiB.
- Server certificates: RSA, Ed25519, or ECDSA P-384 keys; signed with RSA PKCS#1 (SHA-1/2), ECDSA (SHA-256/384/512), RSA-PSS (SHA-2), or Ed25519; no IP or AS-number extensions.
- Trust anchors: every anchor has an RSA key; signed with RSA PKCS#1 (SHA-2), RSA-PSS (SHA-2), or Ed25519; extensions parse correctly, have no IP or AS-number extensions, and permit server authentication.
- Termination: the proofs do not evaluate infinite loops or unbounded recursion. Guarantees hold when the program terminates.
- If `lean-openssl` hits an out-of-memory error or exceeds a retry limit, the report makes no claim about Wasm behavior.
- The proof does not cover microarchitectural side channels or timing resistance.
- Memory allocation is assumed to succeed up to the Wasm 4 GiB address space.

### Specification

- `lean-openssl` has 14,000 lines of Lean 4. Axiom draws on its experience formalizing the Stacks project.
- Two cases when linking the specification to OpenSSL:
  - Implementation choices. Example: the ClientHello needs 32 random bytes, and the RFC does not say how to make them. OpenSSL uses a three-level hierarchy of AES-256 CTR_DRBGs.
  - Protocol deviations. Example: RFC 9525 allows a wildcard such as `*.example.com` only when it spans the whole leftmost label. OpenSSL also accepts wildcards at the start or end of a longer label, such as `m*.example.com`. `lean-openssl` models this and documents each case.
- `lean-openssl` is executable, so a team can run differential tests and cross-fuzzing against native C OpenSSL builds and standard test suites.

### Proving security properties

- Axiom proves security guarantees for the RSA-PSS scheme in OpenSSL: verification is sound, and forgery reduces to standard cryptographic hardness assumptions. Computational cost uses machine-checked bounds.
- The proof confirms that specific RFC deviations do not break security. Example: OpenSSL accepts signatures shorter than k octets. That breaks strong unforgeability (signature malleability), but the proof shows standard new-message unforgeability still holds.

The report gives no Lean version, no proof size, no bug list, and no checker name.
