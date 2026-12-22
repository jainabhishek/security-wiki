# Math Inc Brings AI-Driven Formal Verification to Critical Software — Math, Inc. (raw capture)

> Source: https://www.math.inc/release
> Publisher: Math, Inc. (Blog, "No. 6") · Date: undated (the page shows no date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Project

- Math Inc works with Galois and Oath, with support from RAND, to prove correctness of real-world C software with AI. Target: the WireGuard handshake implementation in the Linux kernel.
- Math Inc says it has shown that verification infrastructure for real-world C can be built quickly in Lean. It applies AI to math modelling, machine-checked proof construction, and supporting infrastructure.
- Tailscale reports more than 2.5 million active devices protected by WireGuard. WireGuard encrypts node traffic in Kubernetes clusters (Cilium docs).
- Long-term goal: scale to the whole Linux kernel and billions of lines of systems C. The company states a goal of "scalable autoverification of all future software".

## Method

- Math Inc contributes to open-source Cerberus (mainly by Kayvan Memarian, University of Cambridge). Cerberus gives C a precise, empirically validated mathematical model based on ISO C.
- AI system: Gauss, Math Inc's system for automating mathematical proof generation. It turns software behavior into formal statements that can be proved and checked.
- Two released milestones:
  1. An executable Cerberus-Lean model of the WireGuard handshake, derived from the C source through Cerberus's Core representation. It runs a full two-peer handshake in Lean, with explicit models of kernel services, and results match an independent reference implementation (repo: mathematics-inc/wireguard-handshake-cerberus-lean).
  2. A formalisation of Core's semantics linked to the interpreter by a refinement proof.
- A position piece, "Abstraction considered helpful", describes the approach.

## Deliverables listed

- A machine-checked result that the WireGuard handshake meets its formal spec (work toward this).
- Less specialist effort per proof.
- Better tools for reasoning about C control flow and memory.

## Status

- The page reports progress and two milestones. It does not claim a finished proof of the WireGuard handshake.
