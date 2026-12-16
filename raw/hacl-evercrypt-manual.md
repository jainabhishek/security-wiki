# HACL* and EverCrypt Manual — HACL*/Project Everest (raw capture)

> Source: https://hacl-star.github.io/
> Publisher: HACL*/Project Everest (documentation site) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 3,255 characters; the landing page only, not the sub-pages). Condensed paraphrase.

Page title: "A High Assurance Cryptographic Library — HACL* and EverCrypt Manual".

## A High Assurance Cryptographic Library

- HACL* is a formally verified cryptographic library. It is written in F* and compiled to C.
- Developers: the Prosecco team at INRIA Paris, Microsoft Research, and Carnegie Mellon University.
- The library, its applications, and its verification tools are developed and maintained as part of Project Everest.
- EverCrypt is a cryptographic provider. It combines HACL* with ValeCrypt, a collection of verified assembly code for cryptographic primitives. One library results.
- The manual describes the HACL* and EverCrypt APIs. It points readers to a paper titled "HACL*, Vale, and EverCrypt" for how the parts relate.
- Source code: the `hacl-star` repository under `project-everest` on GitHub, with ValeCrypt in the `vale` folder and EverCrypt in the `evercrypt` folder.
- HACL*, Vale, and EverCrypt ship together as a collection of C and assembly files. A user can take single components or use the full library through the EverCrypt provider.

## Deployments listed on the page

The page says code from HACL*, ValeCrypt, and EverCrypt runs in several production systems:

- Mozilla Firefox's NSS
- the Linux kernel
- mbedTLS
- the Tezos blockchain
- the ElectionGuard Electronic Voting SDK
- the WireGuard VPN

The page then warns that HACL*, Vale, and EverCrypt "remain ongoing research projects" and that a team should treat them as such. A team that wants to use the code in production should first talk to the HACL* maintainers.

## Manual contents (table of contents only; the sub-pages were not fetched)

- HACL*, Vale, and EverCrypt: list of supported algorithms; underlying research; "What is verified software?"; history and publications; verification tools.
- Using the crypto library: picking a distribution; compiling a full distribution; integrating the code; bindings for other languages.
- Digging into the F* source code: finding the F* source; reading F* preconditions; static versus run-time checks.
- HACL* APIs: AEAD Chacha20-Poly1305; hashing SHA-2 and SHA-3; ECDH X25519; signatures Ed25519; NaCl API Box and SecretBox; randomness.
- EverCrypt APIs: CPU autodetection (`EverCrypt_AutoConfig2.h`); AEAD (`EverCrypt_AEAD.h`); CTR mode (`EverCrypt_CTR.h`); hashing (`EverCrypt_Hash.h`); HMAC (`EverCrypt_HMAC.h`); HKDF (`EverCrypt_HKDF.h`); HMAC-DRBG (`EverCrypt_DRBG.h`); non-agile APIs; deprecated APIs; which API to use.
- Verified applications: Everest/miTLS, LibSignal*, MerkleTree.

No version number, date, or per-algorithm proof statement appears on this page.
