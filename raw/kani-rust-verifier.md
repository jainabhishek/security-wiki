# The Kani Rust Verifier — "Getting started" page (raw capture)

> Source: https://model-checking.github.io/kani/
> Publisher: AWS / model-checking project · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Only the "Getting started" page was captured.

## Getting started

- Kani is an open-source verification tool that uses model checking to analyze Rust programs. It checks safety and correctness.
- Safety: Kani automatically checks many kinds of undefined behavior. This helps with `unsafe` blocks, where the compiler does not check the "unsafe superpowers".
- Correctness: Kani checks panics (for example `unwrap()` on `None`), arithmetic overflow, and custom properties written as assertions (`assert!(...)`) or function contracts.
- Because it uses model checking, Kani proves the property, disproves it with a counterexample, or runs out of resources.
- Kani analyzes programs with proof harnesses. A proof harness resembles a test harness, especially a property-based one.

## Project status

- Under active development. Releases are published on GitHub; major changes are in the RFC Book; use cases and features are on the blog.
- Support covers many but not all Rust features (concurrency is listed as unsupported). A Limitations page lists the supported features.
- Releases come every month. Each release syncs with a recent nightly Rust, so Kani tracks current language features. Users report issues on GitHub.
