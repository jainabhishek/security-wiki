---
title: "SampCert (repo): Verified Differential Privacy in Lean"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jean-Baptiste Tristan, Markus de Medeiros, and contributors
date: unknown
source_url: https://github.com/leanprover/sampcert
source_path: raw/lean-sampcert.md
source_id: S358
publisher: leanprover (GitHub)
evidence: docs
edition: README cites v1.0.0 (May 2024); repo state as captured 2026-12-16
tags: [lean, differential-privacy, aws-clean-rooms, verified-software]
---

# SampCert (repo): Verified Differential Privacy in Lean

> A GitHub repository for a Lean and Mathlib implementation of differential-privacy samplers with proofs, which the README says runs in a production AWS service.

## Summary

SampCert holds Lean proofs of the discrete Gaussian sampler and of results in zero-concentrated differential privacy. The README says AWS Clean Rooms Differential Privacy deploys it. The page is a repo landing page: it lists files and a short README, and it gives no theorem statements, no proof scope, and no Lean version. The companion paper is source [[arxiv-verified-foundations-differential-privacy]]. Read that paper for the exact properties proved.

## Key points

- Subject: randomized algorithms, in particular the discrete Gaussian sampler, with proofs in Lean and Mathlib.
- The README states a production use: AWS Clean Rooms Differential Privacy. The page offers no evidence beyond the README sentence.
- Reproduction files exist: `REPRODUCING.md`, `Dockerfile`, `pbuild.sh`, and `paper_mapping.md` (maps the paper to the code).
- License: Apache-2.0. Version cited: 1.0.0 (May 2024).

## Practical takeaways

- If you ship differential privacy, compare your sampler with a verified one before you write your own. The code is open (Apache-2.0).
- Check `paper_mapping.md` to see which theorems have Lean proofs. Do not assume the whole service is verified.
- Pin the Lean version in `lean-toolchain` when you reuse the code.

## Entities

[[lean]], [[aws]].

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]].

## Notable claims & data

- The deployment claim (AWS Clean Rooms) comes from the README. AWS-side documentation was not read for this capture.
- The page shows no date. Version 1.0.0 comes from the README citation block.

## Connections

The code behind [[arxiv-verified-foundations-differential-privacy]]. Part of the AWS Lean use in [[aws-lean-verified-software-development]] and [[lean-theorem-proving-industry-lean]].
