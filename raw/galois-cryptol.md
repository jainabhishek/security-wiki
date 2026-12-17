# Cryptol (Galois docs) — Galois (raw capture)

> Source: https://tools.galois.com/cryptol (redirect from cryptol.net)
> Publisher: Galois · Date: undated (docs page "Last updated 1 year ago")
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://tools.galois.com/cryptol · https://tools.galois.com/saw

## Cryptol

- Cryptol is a mathematically focused language to create, analyze, and verify cryptographic algorithms. Specifications are executable, so users can run them, generate test vectors, and prove theorems.
- SAW extends Cryptol to verify implementations in C, Java, and Cryptol.
- Bridging the gap: a crypto algorithm normally has a non-executable math spec and a reference implementation, with no easy way to check one against the other. Cryptol specs are executable and verifiable. SAW can prove equivalence of fast hand-written implementations to the spec.
- The open-source `cryptol-specs` repository holds specs for traditional and post-quantum algorithms.
- Impact claim: used in national security, fintech, and cloud computing. The U.S. Government and Galois open-sourced Cryptol; the first fully public version came in 2014.

## SAW (Software Analysis Workbench)

- SAW formally verifies properties of code in C, Java, Rust, and Cryptol, using SAT and SMT solvers. SAWScript is its scripting language. It has an RPC API and a Python client (`saw-client`).
- It uses symbolic execution: it runs code on symbolic inputs, unrolls loops, and translates the code to a circuit form. This suits code with bounded loops, such as crypto.
- Most common use: prove a production C or Java implementation equivalent to a Cryptol spec.
- Galois used SAW on AES, SHA, and ECDSA, and on libgcrypt and Bouncy Castle. With Amazon, it proved the HMAC implementation in s2n (the TLS library).
- Crux is a related tool listed on the SAW site.
