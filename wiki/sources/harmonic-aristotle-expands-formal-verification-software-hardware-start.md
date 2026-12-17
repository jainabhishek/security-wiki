---
title: Aristotle Expands Into Formal Verification for Software and Hardware, Starting With C and Verilog
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harmonic
date: 2026-10-27
source_url: https://www.harmonic.fun/news/aristotle-software-hardware-verification/
source_path: raw/harmonic-aristotle-expands-formal-verification-software-hardware-start.md
source_id: S377
publisher: Harmonic
evidence: vendor-claim
tags: [formal-verification, c, verilog, ai-prover, ci, product-announcement]
---

# Aristotle Expands Into Formal Verification for Software and Hardware, Starting With C and Verilog

> Harmonic announces that its AI prover Aristotle now covers C and Verilog, and describes a CI workflow where engineers review proposed properties.

## Summary

On 2026-10-27 [[harmonic]] announced [[aristotle]] for software and hardware. Harmonic argues that AI-written code makes human review the weak point. It proposes machine-checked proofs of stated properties as a stronger check than tests and review.

## Key points

- Workflow: Aristotle proposes properties from the code, reports what it proved and did not prove with the assumptions for each, engineers review and commit the properties, and Aristotle runs in CI on every commit.
- C scope: functional correctness against specified requirements, and absence of certain classes of undefined behavior.
- Verilog scope: liveness, safety, and data-path properties.
- Harmonic reports that at Tensordyne Aristotle found bugs up to 110,000 cycles deep.
- Harmonic reports that on LibTomMath Aristotle fixed three bugs and sped up modular exponentiation by 31 to 38 percent, with the faster code "proved against the same spec".
- The post names no proof assistant, no spec language, and no proof sizes.

## Practical takeaways

- Keep the human review step. The reviewed property list is the spec, and a proof only covers what the spec states.
- Store the reviewed properties in the repository and run the prover in CI on every commit. Fail the build when a property loses its proof.
- Ask the vendor to list the assumptions behind each proof before you accept a "proved" label.

## Entities

[[harmonic]], [[aristotle]]

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[specification-gap]], [[memory-safety]], [[ci-cd-security]]

## Notable claims & data

- All figures (110,000 cycles; 31 to 38 percent; three bugs) are Harmonic's own claims. The post gives no method.

## Connections

- Followed by [[harmonic-aristotle-expands-rust]] (2026-11-16).
- Related Harmonic case posts: [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]].
