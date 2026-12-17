# Proving libcrux-ml-kem Against FIPS 203 With Aristotle — Harmonic (raw capture)

> Source: https://www.harmonic.fun/news/libcrux-ml-kem-verification/
> Publisher: Harmonic (Engineering) · Date: 2026-12-08
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Linked Aristotle project and Lean files were not opened.

## Background

- A key encapsulation mechanism (KEM) has three operations: key generation (public key `pk`, secret key `sk`), encapsulation (Bob encrypts a secret to Alice's key, producing ciphertext `c` and a shared key), and decapsulation (Alice recovers the key).
- ML-KEM is a KEM based on Learning With Errors in module lattices. `libcrux-ml-kem` is a Rust implementation that has drawn attention from the formal verification community (Cryspen).
- Harmonic cites an NSA announcement (December 2026) and a White House executive order (June 2026) that push a faster move to post-quantum cryptography. It asked its Lean-based prover Aristotle to contribute to verifying `libcrux`.

## What Aristotle was asked to do

- Formalize FIPS 202 (SHA3) and FIPS 203 (ML-KEM) in Lean.
- Prove that the Rust code of `encapsulate` and `decapsulate` from `libcrux-ml-kem` behaves as the specs say.
- Prove that `encapsulate` and `decapsulate` agree on the shared key when used as intended.

## Properties proved (as stated in the post)

1. Encapsulate: for every 1184-byte public key `ek` and any 32 bytes of randomness `m`, `libcrux_ml_kem::mlkem768::portable::encapsulate` is safe and returns `(c, K)` equal to the Lean spec of FIPS 203 Algorithm 17.
2. Decapsulate: for every 2400-byte secret key `dk` and any 1088-byte ciphertext `c`, `libcrux_ml_kem::mlkem768::portable::decapsulate` is safe and returns what the Lean spec of Algorithm 18 returns. This includes the "implicit reject" case that returns a fake key.
3. Corollary: if Bob is honest, the ciphertext `c` and Alice's re-encryption `c'` coincide, so both parties get the same shared key.
4. Lemmas: safety and functional correctness of the `libcrux-sha3` functions: sha256, sha512, shake256, shake128_init, shake128_absorb_final, shake128_squeeze_first_three_blocks, shake128_squeeze_next_block.

## Scope and conclusion

- Scope is limited to ML-KEM-768 and the `portable` implementation. The post says nothing blocks other parameter sets.
- The post shows the Lean spec of Algorithms 17 and 18 as code. It states no Lean version, no model of Rust semantics, no proof size, and no list of assumptions.
- It ends with a sales message to use Aristotle to upgrade Rust or C code to post-quantum schemes.
