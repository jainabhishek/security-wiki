# aws-lc-verification: specs and proofs for AWS libcrypto — awslabs (raw capture)

> Source: https://github.com/awslabs/aws-lc-verification
> Publisher: AWS (awslabs, GitHub) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Only the repository README was read; `SPEC.md` and the proof scripts were not.

## Purpose and recent change

- The repository holds specifications, proof scripts, and other files that formally verify parts of AWS libcrypto (AWS-LC). Stated aim: locate bugs and raise assurance of correctness and security.
- Recent change in approach: the team now uses newer tools than SAW and NSym.
  - Assembly (x86_64 and AArch64): the `s2n-bignum` repository, built on the HOL Light prover. It holds code and proofs for low-level crypto: common elliptic curves, RSA, and the assembly parts of ML-KEM and ML-DSA.
  - ML-KEM: the production code is in `mlkem-native`. It includes `s2n-bignum` code and adds proofs of memory safety and type safety for the C parts, using CBMC.
  - ML-DSA: proof files sit next to the code in `mldsa-native`.
- The proofs in this repository stay in CI. Future work goes to `s2n-bignum` for assembly and CBMC for C.

## What is in the repository

- C and x86_64 proofs use SAW with Cryptol specs from the Galois `cryptol-specs` repository.
- AArch64 proofs use NSym (symbolic simulation of Arm machine code), with specs translated from Cryptol.
- Coq proofs check properties of some Cryptol specs.
- Run with Docker. One Dockerfile per proof family: `Dockerfile.saw_x86`, `Dockerfile.saw_x86_aes_gcm`, `Dockerfile.saw_aarch64`, `Dockerfile.coq`, `Dockerfile.nsym`. Submodules must be initialized first (`git submodule update --init`, plus the `Coq/fiat-crypto` submodules).

## Verified code (only a subset, only some platforms)

| Algorithm | Variants | Platform | Caveats | Tool |
|---|---|---|---|---|
| SHA-2 | 384, 512 | SandyBridge+ | NoEngine, MemCorrect | SAW |
| SHA-2 | 384, 512 | neoverse-n1, neoverse-v1 | NoEngine, NoInline, MemCorrect, ArmSpecGap, ToolGap, LaxPointer | SAW, NSym |
| HMAC | with SHA-384 | SandyBridge+ | NoEngine, MemCorrect, InitZero, NoInline, CRYPTO_once_Correct | SAW |
| AES-KW(P) | 256 | SandyBridge+ | InputLength, MemCorrect, NoInline | SAW |
| AES-GCM | 256 | SandyBridge-Skylake | MemCorrect, NoInline, GcmSpecGap, GcmMultipleOf16, GcmADNotVerified, GcmIV12Tag16, GcmWellFoundedInduction | SAW |

- The proof checks the listed API operations (for example `EVP_DigestInit/Update/Final`) against a spec for crypto behavior and for state and memory management.
- Proofs run on code that Clang produced: Clang 10 for C, Clang 10 or 14 for assembly. The README says results also apply to any compiler that produces semantically equivalent code.
- Platforms: SandyBridge+ (x86-64 with AES-NI, CLMUL, AVX); SandyBridge-Skylake (same, without AVX-512); neoverse-n1 (aarch64 without SHA512); neoverse-v1 (aarch64 with SHA512).

## Caveat definitions (assumptions behind each result)

- SAWCore_Coq: certain facts are admitted in the `saw-core-coq` Coq library.
- EC_Fiat_Crypto: finite-field specs come from Fiat-Crypto, while the build uses `s2n-bignum`, which is verified against a different spec. The result holds only if both agree. A Fiat-Crypto-only build removes this gap.
- ECDH_InfinityTestCorrect: the "point at infinity" test is not verified; the proof assumes it returns false, justified by Coq proofs.
- EC_Pub_Mul_Correct: assumes the public point multiplication `aG + bP` used in ECDSA verification is correct.
- InputLength / OutputLength: correct only for chosen lengths, for all values of each length.
- NoEngine: verified only when the `ENGINE*` argument is null.
- MemCorrect: `OPENSSL_malloc` and `OPENSSL_free` are assumed correct.
- InitZero: `init` requires a zeroized context; contexts cannot be reused without zeroizing.
- ECDSA_k_Valid: assumes `bn_rand_range_words` returns a `k` that gives a valid signature. ECDSA_SignatureLength: one ASN.1 signature length.
- CRYPTO_refcount_Correct, CRYPTO_once_Correct, ERR_put_error_Correct: those functions are assumed correct.
- NoInline / OptNone: correct only if certain functions are not inlined or optimized.
- PubKeyValid: public key validity checks are not verified.
- SAWBreakpoint: SAW's breakpoint feature assumes the inductive hypothesis, with no well-foundedness check.
- ArmSpecGap: the Cryptol spec for NSym proofs differs from the one for SAW (recursions instead of recursive comprehensions). Loop bodies are shown equivalent; the top-level loop is not.
- ToolGap: adjacent components use different tools with different semantics and memory models; the proof assumes one tool's result carries to the other, and that parameters flow correctly.
- GcmSpecGap (optimized AES-GCM spec), GcmMultipleOf16 (whole blocks only), GcmADNotVerified (additional data not verified), GcmIV12Tag16 (12-byte IV, 16-byte tag), GcmWellFoundedInduction (inductive hypotheses assumed).
- LaxPointer: benign pointer comparisons across allocation blocks are allowed via `enable_lax_pointer_ordering`.

## Functions compiled with optimization disabled

- Some functions are patched with `noinline` so SAW overrides still match, for example `bn_mod_add_words`, `bn_reduce_once_in_place`, `bn_sub_words`, `value_barrier_w`, `HMAC_Update`, `HMAC_Final`, `HKDF_extract`, `HKDF_expand`, `SHA384_Update`, `SHA384_Final`, `EVP_DigestSignUpdate`, `EVP_DigestVerifyUpdate`, `ec_compute_wNAF`.
- `ec_scalar_is_zero` is overridden with a spec that always returns 0, so SAW does not loop forever inside `ECDSA_do_sign`.
- `ec_GFp_nistp384_point_mul_public` is marked `optnone` because the proof uses SAW's breakpoint feature for a loop invariant.
