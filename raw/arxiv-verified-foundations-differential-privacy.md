# Verified Foundations for Differential Privacy (SampCert) — de Medeiros et al. (raw capture)

> Source: https://arxiv.org/abs/2412.01671
> Publisher: arXiv 2412.01671 (v3, 2025-04-29); Proc. ACM Program. Lang. 9, PLDI, Article 191 (June 2025) · Date: 2024-12-02 (arXiv v1)
> Pages read: https://arxiv.org/abs/2412.01671 · https://arxiv.org/pdf/2412.01671
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page, then the 35-page PDF). Read in full: abstract, introduction, sections 3.2 to 4, limitations, conclusion. Skimmed: sections 2 and 3.3, related work, appendices. Condensed paraphrase.

Authors: Markus de Medeiros, Muhammad Naveed, Tancrède Lepoint, Temesghen Kahsai, Tristan Ravitch, Stefan Zetzsche, Anjali Joshi, Joseph Tassarotti, Aws Albarghouthi, Jean-Baptiste Tristan (AWS and academic co-authors).

## Abstract and claims

- Differential privacy (DP) is hard to implement correctly. Flaws in basic mechanisms and random number generation have been a source of real vulnerabilities.
- SampCert is, in the authors' words, the first comprehensive mechanized foundation for executable DP. It is written in Lean 4 with over 12,000 lines of proof.
- It offers a generic, extensible notion of DP (`AbstractDP`), a framework to build and compose DP mechanisms, and verified discrete Laplace and Gaussian samplers that avoid floating-point.
- Innovations: generic DP foundation instantiated for pure DP, zero-concentrated DP (zCDP), and others (Rényi DP); verified samplers; a simple probability monad ("SLang") and a proof technique for loops.
- Heavy use of Mathlib: Fourier analysis, measure and probability theory, number theory, topology. The zCDP proof for the discrete Gaussian follows Canonne et al. and uses the Poisson summation formula.
- The paper says SampCert's verified algorithms power the DP offering of AWS.

## Challenges the paper names

- Many definitions of DP (pure, approximate, Rényi, zCDP). Developing correct mechanisms (mistakes found in the Sparse Vector Technique). Sampling correctly: floating-point sampling has caused privacy breaches (Mironov's attack).
- The sampling algorithms verified come from Canonne et al. and are used by the US Census Bureau.

## Section 4: deployment

- AWS deployed the verified samplers. The DP queries are executable but not deployed, because they integrate with a large optimized database.
- Two routes to executable code. (1) Lean FFI to C++: five external functions, 57 lines of C++ added to the trusted base, one per SLang primitive plus a top-level evaluator. Randomness is read as single bytes from `/dev/urandom`. (2) Translate SLang to Dafny, then Dafny to Python. The Python route was used for the AWS deployment.
- Lean's soundness is not affected by `extern` definitions, but Lean cannot guarantee their runtime behavior. So the paper keeps them minimal.
- Performance (Python-extracted samplers, varying sigma): SampCert's Gaussian sampler is more than 2x faster than the Canonne et al. `sample_dgauss` for the range tested. `diffprivlib` runtime is linear in the standard deviation and is faster for small values, but uses floating-point for some constants. SampCert uses rational arithmetic throughout.

## Section 6: limitations

- Only countable (discrete) domains. No floating-point algorithms (limited Lean library support). Databases are plain lists, so group privacy is not expressible. `AbstractDP` must be at least as strong as approximate DP. Only single-parameter DP definitions.
- Future work: prove absence of timing side channels; verify a full DP query engine.

## Availability

- Code at `github.com/leanprover/SampCert` (dev branch); reviewed artifact available. Funding note: NSF grant 2338317 and an Amazon Research Award for two authors.
