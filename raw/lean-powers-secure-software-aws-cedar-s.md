# Lean Powers Secure Software at AWS: Cedar's Journey with Verified Development — Lean FRO (raw capture)

> Source: https://lean-lang.org/use-cases/cedar/
> Publisher: Lean FRO (lean-lang.org use-case page; features Emina Torlak and Kesha Hietala) · Date: undated (manifest: 2024, per the use-case index)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). The page is short and was read in full.

## From mathematical proofs to software security

- The page says AWS scientist Emina Torlak and former AWS scientist Kesha Hietala used Lean to verify Cedar, the AWS open-source authorization policy language. It calls this an endorsement of formal verification in production software.
- Lean is known for formalized mathematics. This case shows use for software verification.

## The Cedar verification approach

- Cedar lets developers write fine-grained permissions as policies separate from application logic.
- The Cedar runtime has three core components: an evaluator (values of expressions), an authorizer (applies policies to make a decision), and a validator (type-checks policies to prevent evaluation errors).
- AWS calls its process "verification-guided development". It builds executable Lean models next to the production Rust code. The Lean models are about 10 times smaller than the production code. They serve as verification targets and as readable documentation.
- AWS generates millions of random inputs and checks that the Lean model and the Rust code give identical outputs (differential testing).
- Figures on this page: Lean runs at about 5 microseconds per test case, Rust about 7 microseconds per test case. (The FSE paper reports medians of 6 and 10 microseconds.)
- Release rule stated on the page: no new Cedar version ships unless its model, proofs, and differential tests are current.

## Benefits listed

- Accessible to software engineers: models and proofs in Lean follow familiar programming style.
- Minimal trust: Lean's small trusted core means developers trust only the proof-checking kernel, not the whole toolchain.
- Production-ready: AWS built the process into Cedar's development workflow.

## Links on the page

Lean FRO roadmap; core Lean documentation; the AWS Open Source Blog post on Cedar and Lean; Cedar's Lean models on GitHub.
