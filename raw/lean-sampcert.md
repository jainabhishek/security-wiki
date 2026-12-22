# SampCert (GitHub repository README) — leanprover (raw capture)

> Source: https://github.com/leanprover/sampcert
> Publisher: leanprover (GitHub organization) · Date: undated (the README cites version 1.0.0, May 2024; repo shows 669 commits when captured)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The repo page and README read. Other files and the paper were not read.

## Repository facts (from the page)

- Name and tagline: "SampCert: Verified Differential Privacy". License: Apache-2.0. Site: leanprover.github.io/SampCert. 114 stars, 23 forks, 669 commits on `main`.
- Files seen: `lakefile.lean`, `lean-toolchain`, `lake-manifest.json`, `Dockerfile`, `pbuild.sh`, `REPRODUCING.md`, `paper_mapping.md`, `CITATION.cff`, `ffi.cpp`, `FastExtract.lean`, `SampCertCheck.lean`, `VMC.lean`, directories `SampCert/`, `Tests/`, `.github/workflows`.

## README

- SampCert is a verified implementation, in Lean and Mathlib, of randomized algorithms. It includes the discrete Gaussian sampler for differential privacy, key results about zero-concentrated differential privacy, and some verified (unbounded) private queries.
- The README says SampCert is deployed in the AWS Clean Rooms Differential Privacy service.
- It proves deep properties of its randomized algorithms and uses Mathlib heavily, for example the Poisson summation formula.
- Principal developer: Jean-Baptiste Tristan. Also: Markus de Medeiros. Others who contributed ideas or deployment tools: Leo de Moura, Anjali Joshi, Joseph Tassarotti, Stefan Zetzsche, Aws Albharghouti, Muhammad Naveed, Tristan Ravitch, Fabian Zaiser, Tomas Skrivan.
- Citation: Tristan, "SampCert: Verified Differential Privacy", version 1.0.0, May 2024, DOI 10.5281/zenodo.11204806.
