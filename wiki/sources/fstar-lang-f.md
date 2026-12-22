---
title: F* (site)
type: source
created: 2026-12-16
updated: 2026-12-16
author: F* project
date: unknown
source_url: https://www.fstar-lang.org/
source_path: raw/fstar-lang-f.md
source_id: S341
publisher: F* project
evidence: docs
edition: home page at capture time; no F* version number shown
tags: [fstar, pulse, hacl-star, everparse, proof-copilot, agents, verified-cryptography]
---

# F* (site)

> The home page of the F* proof language. It lists the production uses of F*-verified code and a new agent plug-in that writes F* proofs.

## Summary

F* is a language with dependent and refinement types, used to write code and prove it correct. Proofs erase on extraction to OCaml, F#, or C. Pulse adds mutable memory and concurrent separation logic and extracts to plain C. PAL and PAL-CS let a team annotate existing C and C# for verification. The site promotes "Proof Copilot", an agent plug-in for Claude Code and Copilot CLI. It lists agent-built projects (a TLS 1.3 stack, a crypto provider, a garbage collector) and production use of F*-derived code in Windows, Firefox, Python, Linux, and Mbed TLS. All production claims are the project's own, with links to third-party pages that this capture did not follow.

## Key points

- Install the agent plug-in in Claude Code: `/plugin marketplace add FStarLang/proof-copilot`, then `/plugin install proof-copilot@proof-copilot`. The F* toolchain is a separate install.
- Page warning: a proof about a model does not verify the original implementation. Review the specification, not only the green check.
- Pulse extracts to standalone C with no reference counting. F* to C otherwise uses reference-counted code.
- PAL example: a C function with `_requires`, `_ensures`, and `_invariant` annotations; it proves the product and overflow freedom; "termination is not claimed".
- Production list: EverParse in Hyper-V networking and eBPF for Windows; HACL* in Firefox NSS, Python 3.12+ `hashlib`, Linux WireGuard Curve25519, ElectionGuard, Tezos Octez, and Mbed TLS.
- Agent-built projects on the page: Atlas (TLS 1.3), HACL-Pulse, Pulse Verified GC, AlgoStar, KuiperBench.

## Practical takeaways

- If you want verified parsers for network or file input, look at EverParse. The page lists it in Hyper-V and eBPF for Windows.
- If you ship C crypto, check whether your library already uses HACL* code (Python `hashlib` fallbacks, Mbed TLS, NSS). The page lists these as consumers.
- If you let an agent write proofs, require a human review of the specification and of every assumption. The page says to do this.
- Keep the F* proof check in CI. F* checks the proofs; the agent does not.

## Entities

[[fstar-and-hacl-star]], [[claude-code]], [[microsoft]]

## Concepts

[[formal-verification]], [[verified-cryptography]], [[ai-assisted-formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- The production list is a vendor-claim list: each item links to a third-party page or commit that this capture did not read.
- The page shows no data on how often the agent succeeds, nor how much human work is needed.
- Version scope: the page gives no F* version, so a claim here is true of "the site at capture time".

## Connections

- Extends [[project-everest]] and [[hacl-evercrypt-manual]], the Everest and HACL* sources.
- Related to [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], a different Microsoft verified-crypto effort.
- Related to [[anthropic-llms-making-formal-software-verification-feasible-much]], on agents that write proofs.
