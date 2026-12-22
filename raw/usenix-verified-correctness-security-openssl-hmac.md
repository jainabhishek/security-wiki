# Verified Correctness and Security of OpenSSL HMAC — Beringer, Petcher, Ye, Appel (raw capture)

> Source: https://www.usenix.org/system/files/conference/usenixsecurity15/sec15-paper-beringer.pdf
> Publisher: USENIX Security 2015 (Princeton University; Harvard and MIT Lincoln Laboratory) · Date: 2015-08
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 17 pages). Read in full: abstract, introduction, proof effort, related work summary, conclusion. Skimmed: sections 2 to 6 (proof details). Condensed paraphrase.

## Claim

- Machine-checked proofs in Coq that an OpenSSL implementation of HMAC with SHA-256 (version 0.9.1c of OpenSSL's HMAC and SHA-256, "lightly adapted" C code) implements the FIPS 198-1 and FIPS 180-4 specs and that the HMAC spec is a pseudorandom function (PRF), subject to formally stated assumptions about SHA-256.
- The authors say it is the first machine-checked proof that joins a source-program implementation proof, a compiler-correctness proof, and a cryptographic-security proof with no gaps at the spec interfaces.
- Tools, all inside Coq: Foundational Cryptography Framework (FCF) for crypto properties, Verified Software Toolchain (VST, "Verifiable C") for C programs, and CompCert for verified compilation of C to assembly.

## Architecture of the assurance case (16 steps, Figure 1)

- Formalize SHA (FIPS 180-4), HMAC (FIPS 198-1) and Bellare's functional characterization of HMAC; prove the two HMAC specs equivalent for any compression function and specialize to SHA-256.
- Verifiable C is proved sound against Leroy's C operational semantics. CompCert preserves the properties down to assembly (x86, Power, ARM semantics).
- Prove the SHA-256 and HMAC C programs meet their API specs. Formalize Bellare's assumptions about the compression function and prove, under them, that HMAC is a PRF (a mechanization of a 1996 proof variant). The assumption that the SHA compression function is a PRF is stated, not proved ("nobody knows how to prove this" in the figure).
- The paper lists what can go wrong: algorithmic problems, implementation problems (including side channels), and specification mismatch.

## Proof effort (section 7)

- SHA-256: 248 C lines, 6,574 Coq lines (the whole of SHA-256 incl. API spec and lemmas: functional spec 169 lines, lemmas 1,022).
- HMAC: 134 C lines, 2,832 Coq lines for the code proof; spec 25 C-API lines plus 533 Coq lines; supporting lemmas 875.
- FCF proof that HMAC is a PRF: 472 Coq lines. Connecting the VST proof to the FCF proof: 4,010 Coq lines (3,017 general, 993 for SHA-256).
- The authors say effort is hard to estimate because the project was used to improve the tools.

## Scope and limits (conclusion)

- Functional correctness implies no buffer-overrun defects in the proved code.
- Not addressed: side channels (timing, fault injection, leaks through dead memory). The approach does not worsen them, and standard C lets others apply side-channel analyses.
- Functional correctness does not by itself give security properties. Here the link to the crypto proof supplies that.
- Funding: DARPA and a Google ATAP grant.
