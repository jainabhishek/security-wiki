---
title: Aristotle Expands Into Rust
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harmonic
date: 2026-11-16
source_url: https://www.harmonic.fun/news/aristotle-rust-verification/
source_path: raw/harmonic-aristotle-expands-rust.md
source_id: S375
publisher: Harmonic
evidence: vendor-claim
tags: [formal-verification, rust, ai-prover, smart-contracts, product-announcement]
---

# Aristotle Expands Into Rust

> Harmonic announces Rust support for its AI prover Aristotle, with two Solana case results that only Harmonic reports.

## Summary

Harmonic announced on 2026-11-16 that [[aristotle]] now supports Rust, after earlier support for C and Verilog. Harmonic says Aristotle proves that Rust code has no undefined behavior and meets its spec, including inside `unsafe` blocks. It also says Aristotle can prove that a Rust rewrite of C code behaves the same as the C original. The post focuses on Solana smart contracts, where a missed bug can lose large sums.

## Key points

- Harmonic reports 28 proved results on the Manifest order book, plus a rounding bug that the team fixed.
- Harmonic reports a proof for Project 0 that the books stay consistent through deposits, withdrawals, borrows, repayments, and liquidations in any order.
- Harmonic says Aristotle runs on every new line of code. It contrasts this with manual audits that go out of date.
- The product is self-serve with consumption-based pricing. Harmonic partners with the Solana Foundation.
- The post does not name the spec language, the proof assistant, or the supported Rust subset. It gives no proof sizes or run times.

## Practical takeaways

- Treat the results as vendor claims. Ask Harmonic for the spec, the stated assumptions, and the proof checker before you rely on a "proved" label.
- If you run Rust code that moves money, ask what each proof covers. A proof covers only what its spec states.
- Compare with open tools such as [[verus]] and [[kani]] when you scope a pilot. Run any prover in CI on every commit, as Harmonic's companion post describes.

## Entities

[[harmonic]], [[aristotle]], [[verus]], [[kani]]

## Concepts

[[ai-assisted-formal-verification]], [[rust-verification]], [[formal-verification]], [[specification-gap]], [[memory-safety]]

## Notable claims & data

- Harmonic claims proof of "no undefined behavior" inside `unsafe` blocks. The post names no tool, version, or assumptions, so this page does not use the word "verified" for any code.
- Harmonic-reported figures: 28 proved results (Manifest); one rounding bug found.

## Connections

- Follows [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], the C and Verilog launch.
- Compare [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]] and [[harmonic-proving-libcrux-ml-kem-against-fips-203]].
- Open Rust-verification baseline: [[arxiv-ai-approach-verified-production-cryptographic-libraries]] and [[arxiv-autoverus-automated-proof-generation-rust-code]].
