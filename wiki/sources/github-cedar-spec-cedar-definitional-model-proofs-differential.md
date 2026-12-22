---
title: "cedar-spec: Cedar definitional model, proofs and differential-testing code"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Cedar policy contributors (AWS-originated)
date: unknown
source_url: https://github.com/cedar-policy/cedar-spec
source_path: raw/github-cedar-spec-cedar-definitional-model-proofs-differential.md
source_id: S336
publisher: Cedar policy (GitHub)
evidence: docs
edition: main branch at capture time; Lean version not stated on the pages read
tags: [cedar, lean, authorization, differential-testing, fuzzing, verification]
---

# cedar-spec: Cedar definitional model, proofs and differential-testing code

> The repository that holds the Lean model of the Cedar authorization language, the proofs about it, and the fuzzing code that compares the model with the Rust implementation.

## Summary

Cedar is a policy language for authorization. This repository holds a Lean definition of Cedar (`cedar-lean`), a fuzzing and differential-testing harness (`cedar-drt`), and generators for test inputs (`cedar-policy-generators`). The Lean part defines the evaluator, the authorizer, the type checker, and a compiler to SMT terms. It proves properties such as "a satisfied forbid policy means deny". The harness runs the Rust implementation and the Lean model on the same random inputs and compares results. The proofs cover the Lean model. The link to the Rust code comes from differential testing, not from a proof.

## Key points

- Layout: `cedar-lean`, `cedar-drt`, `cedar-policy-generators`, plus benchmarking, CLI, and FFI folders (README, "Repository Structure").
- Authorization theorems (`Cedar/Thm/Authorization.lean`): forbid wins; a request is allowed only with a satisfied permit; default is deny; the result ignores policy order and duplicates.
- Type soundness (`Cedar/Thm/Typechecking.lean`): a well-typed expression produces a value of its type or one of three named errors: `entityDoesNotExist`, `extensionError`, `arithBoundsError`.
- Symbolic compiler (`Cedar/Thm/SymbolicCompilation.lean`): proved sound and complete. Verification checks built on it are also proved sound and complete (`Cedar/Thm/Verification.lean`).
- Slicing theorems cover policy slicing and level-based entity slicing.
- Run DRT with `cargo fuzz run -s none <target>`. The README says the build "has only been tested on Amazon Linux 2".

## Practical takeaways

- Copy the pattern if you ship a policy or rules engine: write a small reference model, prove its key properties, and fuzz the production code against the model on every change.
- Build the checks from the README: `cd cedar-lean && lake update && lake build Cedar`, and `docker build . -t cedar_drt` for the fuzzing harness.
- If you use Cedar, read `Cedar/Thm/Authorization.lean` to see exactly which authorization properties hold for the model.
- Read the proofs as facts about the Lean model. A bug in the Rust code that the fuzzer misses is not ruled out.

## Entities

[[cedar]], [[lean]], [[aws]]

## Concepts

[[formal-verification]], [[fuzzing]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- The proofs name the Lean model, not the Rust code. Link between them: differential random testing (README). No coverage numbers appear on the pages read.
- The Lean version is not stated on the pages read. A claim about these proofs needs the Lean version from `cedar-lean/lean-toolchain` and the checker used (see CLAUDE.md, "The word verified").
- Repository counts at capture: 820 commits, 246 stars, 59 forks.

## Connections

- Confirms [[arxiv-built-cedar-verification-guided-approach]] and [[aws-built-cedar-automated-reasoning-differential-testing]], which describe the same method.
- Extends [[lean-powers-secure-software-aws-cedar-s]] and [[aws-lean-verified-software-development]], the AWS posts that link here.
- Related to [[aws-formally-verified-cloud-scale-authorization]] and [[aws-formally-verifying-authorization-decisions-verus]], earlier and later AWS authorization verification work.
