---
title: Verified Foundations for Differential Privacy (SampCert)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Markus de Medeiros, Muhammad Naveed, Tancrède Lepoint, Temesghen Kahsai, Tristan Ravitch, Stefan Zetzsche, Anjali Joshi, Joseph Tassarotti, Aws Albarghouthi, Jean-Baptiste Tristan
date: 2024-12-02
source_url: https://arxiv.org/abs/2412.01671
source_path: raw/arxiv-verified-foundations-differential-privacy.md
source_id: S320
publisher: arXiv 2412.01671; PLDI 2025 (Proc. ACM Program. Lang. 9, PLDI, Article 191)
evidence: peer-reviewed
edition: arXiv v3 (2025-04-29); PLDI 2025
tags: [lean, differential-privacy, sampcert, aws, verified-sampling]
---

# Verified Foundations for Differential Privacy (SampCert)

> A PLDI 2025 paper on SampCert, a Lean library that proves differential privacy samplers correct and that AWS deploys.

## Summary

Differential privacy (DP) fails in practice when random number generation or noise sampling is wrong, often because of floating-point. SampCert states DP generically (`AbstractDP`), instantiates it for pure DP and zero-concentrated DP, and proves discrete Laplace and Gaussian samplers correct against their mass functions. It uses Mathlib results, including Fourier analysis and the Poisson summation formula. The proofs use more than 12,000 lines of Lean. AWS deployed the samplers by translating SLang to Dafny and then to Python. A Lean FFI route to C++ adds 57 lines of C++ to the trusted base. The authors list limits: discrete domains only, no floating-point algorithms, and databases modeled as lists.

## Key points

- `AbstractDP` is generic over DP definitions and requires at least approximate DP.
- Trusted base for deployment: the Lean-to-Dafny-to-Python translation, or five C++ functions (57 lines) that read single bytes from `/dev/urandom`.
- Performance: the extracted Gaussian sampler is more than 2x faster than the Canonne et al. reference sampler for the tested range. `diffprivlib` is faster for small standard deviations but uses floating-point constants.
- Deployed: only the samplers. The DP query implementations are executable but not deployed.
- The proof covers the math and the samplers. It does not cover timing side channels (named as future work).

## Practical takeaways

- If you ship differential privacy or any noise-based defense, use an exact (integer or rational) sampler with a proof or an audited library, not floating-point Laplace or Gaussian noise.
- When you extract code from a proof, list what the extractor and the runtime add to the trusted base.

## Entities

[[lean]], [[aws]], [[dafny]]

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[verified-cryptography]]

## Notable claims & data

- Lean version is "Lean v4" in the paper; no point version is printed.
- The Lean FRO slides (S314) cite this work as deployed in AWS Clean Rooms Differential Privacy. This paper says AWS DP offerings use the verified samplers.

## Connections

Also covered in [[lean-sampcert]] and the slides [[lean-theorem-proving-industry-lean]]. Same use of Lean at AWS: [[aws-lean-verified-software-development]].
