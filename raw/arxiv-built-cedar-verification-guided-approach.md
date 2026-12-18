# How We Built Cedar: A Verification-Guided Approach — Disselkoen et al. (raw capture)

> Source: https://arxiv.org/abs/2407.01688 (PDF read: https://arxiv.org/pdf/2407.01688)
> Publisher: arXiv; FSE Companion '24 (ACM, doi 10.1145/3663529.3663854) · Date: 2024-07-01
> Captured: 2026-12-16 via `tools/fetch_text.py` on the arXiv PDF, pages 1-9 of 9 (condensed). Whole paper read except the appendix bug list.

Authors: Craig Disselkoen, Aaron Eline, Shaobo He, Kyle Headley, Michael Hicks, Kesha Hietala, John Kastner, Anwar Mamat, Matt McCutchen, Neha Rungta, Bhakti Shah, Emina Torlak, Andrew Wells (mostly AWS).

## Abstract (paraphrase)

Verification-guided development (VGD) is the process used to build Cedar, an authorization policy language. Steps: (1) write an executable model and prove properties about it; (2) write fast production code and use differential random testing (DRT) to check that it matches the model; (3) use property-based testing (PBT) on parts that have no model. Proofs found 4 bugs in the Cedar policy validator. DRT and PBT found 21 more bugs.

## 1 Introduction

- Cedar is an open-source policy language. An application sends a request to the Cedar authorization engine, which evaluates policies and returns allow or deny. The engine is part of the application's trusted computing base.
- Models are written in Lean. Production code is Rust. DRT generates millions of inputs (policies, data, requests) and compares outputs.
- Two alternatives rejected: (a) build Cedar in Lean and ship generated C (small developer pool, few libraries, debugging through generated C, C is memory-unsafe so a compiler bug could create a vulnerability); (b) verify the Rust directly with Aeneas, Kani, Prusti, Creusot, or Verus (cannot yet handle much of the standard library, limited idioms and scale; code would need non-idiomatic changes each release).
- Models, Rust code, and test setup are open source at https://github.com/cedar-policy.

## 2 The Cedar language

- Policies have an effect (`permit` or `forbid`), a scope (principal, action, resource), and optional `when` conditions. Supports RBAC and ABAC styles. Example app: TinyTodo with three sample policies.
- The authorizer returns Deny if no `permit` policy is satisfied or any `forbid` policy is satisfied. Otherwise Allow.
- A policy that errors at run time is ignored. The validator checks policies against a schema so that conforming requests never cause type errors.
- The symbolic compiler encodes policies to SMT-LIB (sound, complete, decidable) so a solver can prove two policy sets equivalent (UNSAT means equivalent).

## 3 Lean models and proofs

- Models exist for the evaluator, authorizer, and validator. The symbolic compiler model was in progress.
- The Lean `isAuthorized` model is a few lines: allow when `forbids` is empty and `permits` is not.
- Lean needs well-founded recursion. The team wrote custom set and map types, with invariants as separate theorems. Writing termination proofs exposed a non-termination bug in the validator definition. Three more bugs appeared during the validator soundness proof (4 in total).
- Table 1 (lines of code): Lean model 1,673; Lean proofs 5,714; Rust production 15,693; Rust tests 20,458; Rust other 31,391. Validator: model 532, proofs 4,686, Rust 6,702. The parser has no Lean model.
- Proved properties: (1) forbid trumps permit; (2) default deny; (3) explicit allow; (4) order independence; (5) sound slicing; (6) validation soundness (an accepted policy never causes a type error); (7) termination.
- Proof-to-model ratio about 3.4 : 1. All proofs check and models compile in about 3 minutes. Median run time in DRT: Lean authorizer 6 microseconds, Rust 10 microseconds.

## 4 Differential random testing

- Uses `cargo-fuzz` (libFuzzer, coverage-guided). Inputs are generated type-directed: schema first, then entity store, then policies and requests. A second generator allows ill-typed conditions to reach error handling. Both are kept.
- Table 2 testers and bugs found: authorizer parity (ABAC type-directed) 6; validator parity 4; parser roundtrip 6; formatter roundtrip 2; validation soundness 3 (found before the soundness proof was finished); parser safety (random bytes) 0; RBAC parity 0. Total 21.
- Run daily on Amazon ECS: 4 vCPUs and 8 GB memory per target, 6 hours each. A minimized corpus is saved for CI per release.
- Examples: DRT found a bug in a third-party Rust IP-address parser, so the team wrote its own parser. DRT disagreement over string size (bytes versus codepoints versus graphemes) led the team to drop an unreleased feature.
- Input quality: 35.5% of `when` conditions from the type-directed ABAC generator were boolean literals. An expression generator cut that to 9.7%.
- Limits: testing missed the non-termination bug (the chance of generating the input is tiny). Generators build syntax trees, so they cannot find parser bugs on malformed text. Grammar-based mutation testing is planned.

## 5-6 Related work and conclusion

- VGD sits between full formal verification of the deployed code and testing alone. The authors say tradeoffs may change as Lean and Rust verification tools mature.
- Conclusion: prove a readable model; test that production matches it. Claimed result: fast idiomatic code, a model proved correct, and subtle bugs found that evaded code review and unit tests.
