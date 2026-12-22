---
title: "Verifying the WireGuard Handshake: A Recipe for Automating Formal Verification"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Galois (Q&A with Santiago Cuéllar, interviewer Andrew Shaughnessy)
date: 2026-11-30
source_url: https://www.galois.com/articles/verifying-the-wireguard-handshake
source_path: raw/galois-verifying-wireguard-handshake-recipe-automating-formal-verifica.md
source_id: S364
publisher: Galois
evidence: vendor-claim
edition: Linux kernel WireGuard handshake (about 1,200 lines); the article gives no kernel version
status:
superseded_by: []
tags: [wireguard, galois, highvoltage, claude, specification, tamarin]
---

# Verifying the WireGuard Handshake: A Recipe for Automating Formal Verification

> A Galois Q&A that reports a three-month, Claude-assisted effort to verify the Linux WireGuard handshake, and says writing the specification is the hard part.

## Summary

Galois and Math, Inc. ran HighVoltage, a project that RAND's Center for AI, Security and Technology (CAST) conceived and funded. It targets about 1,200 lines of the WireGuard handshake in the Linux kernel. Galois reports that it used Claude to write specifications and proofs, and that the work took three months where manual methods would take 1 to 3 years. The team wrote about 60% of the specifications by hand. Then it told the AI to finish the specifications and write all proofs, which took about 20 hours. A UK team had already written a high-level model of the protocol in the Tamarin language. The new work links that model to the C code. The interview names the specification, not the proof, as the main open problem.

## Key points

- **Timeline claim.** Three months in total, mostly setup, against 1 to 3 years by manual methods (Galois's estimate).
- **Effort split.** About 60% of specifications written by hand; the AI wrote the rest and all proofs in about 20 hours.
- **Open question.** Would 40%, 20%, or about 5% hand-written specification suffice? The team does not know. Cuéllar believes the process can be automated.
- **Why this target.** WireGuard is critical (in Linux, used by Kubernetes and most VPNs). A Tamarin specification by experts already existed.
- **Recipe.** Pick targets that have usable tooling and a specification you can produce quickly. Verify that "low-hanging fruit" first.
- **Specification layers.** Behavioral goals, source semantics, compiler transformations, and machine behavior. Verifying at machine level makes the spec more complex, because lost abstraction returns.
- **Expert needed.** In DeepMind's result the specification came from a loop of AI proposals and human criticism. Cuéllar says AI-driven specification seems to need at least one domain expert.

## Practical takeaways

- Before you try AI-assisted proof on a component, check that a protocol-level model or an expert-written specification of the component exists. Without one, plan for the specification to take most of the effort.
- Write the high-level specification and the intermediate specifications yourself, and let the agent finish the rest. Galois says the intermediate specs help the AI "chain" proofs.
- Choose a component that is small (about 1,000 lines), security-critical, and widely deployed.
- Do not cite "3 months" as your own estimate. It rests on a pre-existing specification and a funded research team.

## Entities

[[galois]], [[tamarin-prover]], [[math-inc]], [[anthropic]], [[google-deepmind]].

## Concepts

[[ai-assisted-formal-verification]], [[specification-gap]], [[protocol-verification]], [[formal-verification]].

## Notable claims & data

- The article names no proof tool, proof checker, property list, or code version. A reader cannot tell what "verified" covers. Treat the result as a vendor claim until a technical report appears.
- "1 to 3 years" for the manual route is Galois's estimate, with no basis shown.
- The 20-hour figure covers the AI's finishing run, not the whole project.

## Connections

- Cites [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] (spec from a human-AI loop) and says Theorem, Anthropic, and Google verify at machine level; see [[anthropic-llms-making-formal-software-verification-feasible-much]].
- The Tamarin tool behind the existing protocol model: [[tamarin-prover]] (manifest page; also an entity in the plan).
- Same claim that specifications are the bottleneck: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[meta-code-proof-everybody]], [[genproof-proofs-cheap-now-specs-next]].
- Related Galois tooling: [[galois-saw-software-analysis-workbench]], [[galois-cryptol]].
