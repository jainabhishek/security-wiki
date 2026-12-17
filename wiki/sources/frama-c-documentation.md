---
title: Frama-C (site) and documentation
type: source
created: 2026-12-16
updated: 2026-12-16
author: Frama-C team (CEA List)
date: unknown
source_url: https://frama-c.com/
source_path: raw/frama-c-documentation.md
source_id: S345
publisher: Frama-C / CEA List
evidence: docs
edition: Frama-C 34.0 (Selenium), released 2026-12-14
tags: [frama-c, c, acsl, eva, wp, e-acsl, abstract-interpretation, runtime-errors]
---

# Frama-C (site) and documentation

> The home page of Frama-C, a platform for sound analysis and proof of C code. It describes three plug-ins: Eva (no runtime errors), WP (functional proofs), and E-ACSL (runtime checks).

## Summary

Frama-C combines analyses as plug-ins. Eva uses abstract interpretation to show that C undefined behavior cannot happen, within the class it supports. WP proves that code meets ACSL contracts, using SMT solvers (Alt-Ergo, CVC5, Z3). E-ACSL turns annotations into runtime checks. The page says WP solvers prove "up to 98%" of verification conditions on real case studies. It lists certification use for DO-178, IEC 60880, and Common Criteria EAL 6-7. The latest release is Frama-C 34.0 (2026-12-14). All claims are the project's own.

## Key points

- Release: Frama-C 34.0 "Selenium" on 2026-12-14. The previous release is 33.0 "Arsenic".
- Eva: sound abstract interpretation. It targets invalid memory access, uninitialized reads, integer overflow, division by zero, and dangling pointers. It reports every error in the supported class of undefined behaviors.
- WP: needs ACSL contracts and loop invariants. It makes one verification condition per annotation. Solvers: Alt-Ergo, CVC5, Z3.
- E-ACSL: checks annotations during one execution. It gives no guarantee for other executions. It skips annotations that Eva or WP already proved.
- E-ACSL needs bounded quantifiers, because only the executable part of ACSL can run.
- Page claim: the analyzers are sound, so they "never remain silent when a bug might happen".

## Practical takeaways

- Start with Eva on a small, security-sensitive C parser or decoder. It needs no annotations, and it reports possible memory errors.
- Add WP contracts only for functions whose behavior matters most (for example length checks). Expect to write loop invariants.
- Use E-ACSL in tests and fuzzing runs. It shows why a WP proof fails and it monitors Eva alarms.
- State the scope when you report a result: plug-in, Frama-C version, the set of undefined behaviors covered, and the assumptions (for example about libc).

## Entities

[[frama-c]]

## Concepts

[[formal-verification]], [[static-analysis]], [[memory-safety]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Claim: WP solvers discharge "up to 98%" of verification conditions on real case studies. The page gives no case study or method. Treat it as a project claim.
- Claim: use in certification for DO-178, IEC 60880, and Common Criteria EAL 6-7. The page gives no names of products.
- Eva is sound only for the undefined behaviors it models. The page says so ("in the class of undefined behaviors supported").
- Hardware, compilers, and libc behavior are outside the stated scope.

## Connections

- Related to [[princeton-verified-software-toolchain]] and [[meta-facebookresearch-proofcert]], other ways to show C code has no undefined behavior (in Rocq and Lean).
- Related to [[kani-rust-verifier]], which does bounded checking of memory safety for Rust.
