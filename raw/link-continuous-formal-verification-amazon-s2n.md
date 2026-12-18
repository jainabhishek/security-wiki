# Continuous Formal Verification of Amazon s2n — Chudnov et al. (raw capture)

> Source: https://link.springer.com/chapter/10.1007/978-3-319-96142-2_26
> Publisher: CAV 2018 (Computer Aided Verification), LNCS, pp. 430-446, open access; authors from AWS and Galois (Andrey Chudnov and others) · Date: 2018 (first online 2018-07-18)
> Captured: 2026-12-16 via `tools/fetch_text.py` (the open-access chapter text on the Springer page; full text read). Condensed paraphrase.

## Abstract

- Formal verification of s2n, the open source TLS implementation used in many Amazon services. Proofs run continuously: at each code change the proofs are re-established with little or no developer interaction.

## Why and how (sections 1 and 4)

- Reasons: customers in regulated sectors want concrete evidence of how security is established; continuous proof lets a distributed team change code at low cost.
- Earlier attempts failed because they needed too much developer effort per change, or because push-button symbolic model checking did not scale. Proofs built with the Verified Software Toolchain were not resilient to code changes, but their layered structure gave a spec to reuse.
- Scope: s2n's DRBG, HMAC, and TLS handshake. s2n is under 10k lines of C and loops are mostly bounded.
- The proof runs in s2n's CI (Travis CI) on every push and pull request. For the green "build passed" badge, all code updates must verify. In one year only three manual proof updates were needed.

## HMAC proof (section 2)

- Chain: security property (HMAC is indistinguishable from a random function, given assumptions on the hash) -> high-level Cryptol spec of FIPS 198-1 -> low-level incremental Cryptol spec (init, update, digest) -> the C code.
- Coq: the Cryptol spec is shown equal to the spec used in the Beringer et al. HMAC proof (see the OpenSSL HMAC paper), which carries the security result. Coq proofs are rerun only if the monolithic spec changes.
- SAW (Software Analysis Workbench) with bounded symbolic execution connects the C code (via LLVM) to the Cryptol spec using SAWScript Hoare-triple specs. Solvers: SAT and SMT (Z3, Yices). State invariants are manual but sit on function specs, not inside loops.
- Overrides: the hash functions are replaced by specs, so the proof assumes the hash implementations are correct.
- Bounded coverage: the proof is repeated for several parameters (six hash configurations, three key sizes, six message sizes each). Larger message sizes are sampled to cover all branches, short of a full proof. A Coq lemma that `update` calls compose lets fixed-size proofs extend to longer messages.
- CI cost: proofs average ten minutes. Travis gave each VM 60 minutes, so the team kept well under it to avoid false failures.
- Caveat: proofs apply to the compiled code only if compiled through LLVM as modeled.

## TLS handshake proof (section 3)

- Proves the s2n state machine implements a subset of TLS 1.2 (RFCs 5246, 5077, 6066) as a simulation (not equivalence, because s2n implements a subset) against an RFC spec written by hand in Cryptol. The RFC's own security is assumed, not proved. Also proves socket corking is not applied twice in a row.
- The proof revealed a bug (an incomplete handshake bug), which was fixed promptly.

## Operating it (section 4)

- Proof robustness: scripts only need updates when interfaces or state that affects the computation change. Unrelated new struct fields (the connection struct has about 50 fields) are shown to be handled memory-safely without proof updates. A future "strict" mode could flag new fields that touch the computation. The authors still recommend whole-program data flow analysis for data-handling concerns.
- Negative test cases: each proof also runs against patched code with realistic bugs (a broken side-channel mitigation, extra cork and uncork calls, early CCS allowed, the incomplete handshake bug) to show the proof fails when it should and to guard against tool bugs.
- Metrics: JSON stats in CI logs and a browser tool track lines proved and the number of re-analyses.
- Numbers: since CI deployment in November 2016, proofs were replayed 956 times (excluding forks) and updated 3 times, each before code review finished. Effort: HMAC about 3 months, DRBG about 3 months, TLS handshake 8 months (partly tool extension).
- Comparison: generated verified code (Everest, HACL*) did not yet meet AWS performance, power, and space limits for the whole TLS stack.
