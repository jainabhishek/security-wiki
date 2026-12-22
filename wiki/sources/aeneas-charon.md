---
title: Charon (MIR extractor for Rust)
type: source
created: 2026-12-16
updated: 2026-12-16
author: AeneasVerif contributors
date: unknown
source_url: https://github.com/AeneasVerif/charon
source_path: raw/aeneas-charon.md
source_id: S334
publisher: AeneasVerif (GitHub)
evidence: docs
edition: beta software, no version number shown
tags: [rust, rust-verification, aeneas, mir, extraction, tool]
---

# Charon (MIR extractor for Rust)

> Charon is the front end of the Aeneas toolchain. It turns a Rust crate into one `.llbc` file that proof tools read. Its stated limits tell you what an Aeneas proof does not cover.

## Summary

Charon runs inside a Rust crate with `charon cargo`. It writes `crate_name.llbc`. That file holds the MIR of the crate and its dependencies, with type, trait, and implementation data. The repository README calls Charon beta software. The manual lists known unsoundness (issue 583), unsupported Rust features (issue 142), and missing lifetime information. This capture covers the repository page and two manual pages, not the code.

## Key points

- Command: `charon cargo` inside the crate; output `crate_name.llbc` (README, "Usage").
- Readers: the `charon-lib` Rust crate and OCaml bindings in `charon-ml`.
- Charon resolves traits, rebuilds constants, and turns closures, VTables, and drop glue into plain structs (manual, "What Charon does for you").
- It targets semantic analyses. Its output drops syntax such as the difference between `loop`, `while`, and `for` (manual, "Limitations").
- README status: "beta software", with open bugs and planned breaking changes.
- Manual "Limitations" lists a known unsoundness (issue 583) and missing lifetime data in function bodies.

## Practical takeaways

- Treat any proof that starts from Charon output as covering the Rust subset that Charon accepts. Read the open issues for unsupported features before you rely on a proof.
- Pin the Charon version and the Rust toolchain together. The repository has a `rust-toolchain` file and a `bump-rustc` skill, which shows that each Charon version tracks one `rustc` version.
- Do not use Charon for lint-style checks. The README says it does not help with syntactic analyses.

## Entities

[[aeneas]], [[lean]], [[rocq]]

## Concepts

[[rust-verification]], [[formal-verification]], [[proof-trust-base]], [[memory-safety]]

## Notable claims & data

- The README claims the correctness of Charon's translation is "well-tested". The README gives no test numbers, so treat this as `docs` of the project's own view, not an independent result.
- The limitations page names a known unsoundness without describing it. The description lives in GitHub issue 583, which this capture did not read.
- Repository page counts at capture time: 5,812 commits, 553 stars, 91 forks.

## Connections

- Extends [[aeneas-verification-framework-rust-github-repo]], the Aeneas repository that consumes Charon output.
- Related to [[arxiv-aeneas-rust-verification-functional-translation]], the paper on the Aeneas translation.
- Related to [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], which applies the Aeneas toolchain to cryptographic code.
