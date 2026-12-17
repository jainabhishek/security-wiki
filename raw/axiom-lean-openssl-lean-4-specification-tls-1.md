# lean-openssl: A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 — Axiom Math (raw capture)

> Source: https://github.com/AxiomMath/lean-openssl
> Publisher: Axiom Math (GitHub) · Date: 2026-12 (repository; no exact date on page)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: the repository page; README.md (raw); `lean-toolchain`; `spec/README.md`. Proof files were not read.

## README

- A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 (pinned commit 2f4e3a5f...) and the cryptography it uses.
- Contents: a TLS specification; an RSA-PSS security proof that includes an unforgeability theorem (`security-proofs/rsa-pss/RsaPss.lean`, line 70); an HTTPS example (`tls-app`) that uses the verified reference implementation. The HTTPS example's sockets and host I/O are unverified.
- Commands (with elan installed): `make check` (fetch the Mathlib cache, build, run the audits); `make tls-app`; run `tls-app/.lake/build/bin/tls-app axiommath.ai`.
- Lean toolchain: `leanprover/lean4:v4.35.0`.

## Spec guide (spec/README.md)

- `Spec.lean` defines what a correct TLS 1.3 client implementation is.
- Reading guide: client handshake (`tls/Client.lean`), the OpenSSL calls and memory BIO behavior (`tls/Connection.lean`), message building (`tls/Messages/`), hello checks and authentication messages, certificate policy (`tls/CertificatePolicy.lean`), wire representation, key schedule (`tls/KeySchedule.lean`), record protection, record input and output, and the connection driver and state.
- Crypto grouped by operation: `hash/`, `mac-kdf/`, `symmetric-encryption/`, `key-exchange/`, `signature/`. Example: X25519MLKEM768 combines X25519 and ML-KEM. `curves/` holds parameters, point operations, and encodings. ECDSA verification has prime-field and binary-field verifiers. `pki/` interprets keys and validates certificates; `encoding/` holds ASN.1; `drbg/` specifies random bit generators.
- Companion `*Theorems.lean` files hold proofs and examples.
- `spec/generated/` holds the OpenSSL object identifier table, generated from pinned public OpenSSL source and committed so the build needs no network. `make oid-registry` regenerates it (needs Git, Python 3, Perl).
