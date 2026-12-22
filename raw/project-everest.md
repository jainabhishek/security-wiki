# Project Everest — home page (raw capture)

> Source: https://project-everest.github.io/
> Publisher: Project Everest (Microsoft Research, Inria, Carnegie Mellon University, MSR-INRIA joint center) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The home page was read in full. Linked papers were not read.

## Overview

- Project Everest ran from 2016 to 2021. Goal: build and deploy formally verified parts of the HTTPS ecosystem (TLS and its crypto algorithms) in the F* proof-oriented language. Many offshoots continue.
- The page says the work reached production systems: Windows kernel, Hyper-V, Linux, Firefox, Python, and others.
- All code was written and proved in F*, except the TLS handshake proof in miTLS-fstar, which stayed incomplete. The team invented the State Separating Proof technique and wrote a pen-and-paper proof of the TLS key schedule. A later mechanical check of that proof happened in the context of Bert13, a Rust TLS 1.3 implementation (ePrint 2025/980).
- Lessons feed later projects: Pulse (concurrent separation logic), EverParse and PulseParse (verified parsers to harden attack surfaces), and the Rust tools Hax, Verus, and Aeneas.
- The overview paper: "Project Everest: Perspectives from Developing Industrial-grade High-assurance Software".

## Artifacts with proofs (partial list from the page)

- TLS 1.3 record layer: reference implementation in F*, security reduced to assumptions on the ciphers. Plugged into miTLS; interoperates with Chrome and Firefox. miTLS powers Microsoft's main QUIC implementation (per the page).
- HACL*: verified crypto library; each primitive is verified for memory safety, functional correctness, and secret independence. It gives standalone C code. ValeCrypt: verified assembly (Vale tool), proves memory safety, correctness, and timing and memory-access secret independence. EverCrypt: provider that bundles HACL* and ValeCrypt and picks the fastest implementation for the CPU, with an agile API and verified Merkle trees. The page lists deployment in Firefox, the Linux kernel, mbedTLS, Tezos, ElectionGuard, and WireGuard.
- QUIC record layer: packet and header encryption verified in F*, with the rest of QUIC in Dafny. Nearly 2 GB/s record-layer throughput; the whole QUIC implementation is within 21% of an unverified baseline.
- Signal*: a verified reimplementation of the core Signal protocol in F*, extracted to WebAssembly.
- DICE*: verified DICE measured boot in F*, integrated in STM32H753ZI boot firmware with negligible size and boot-time effect.

## Tools

- F*: functional language with effects, dependent types, and SMT automation; extracts to OCaml, F#, C, Wasm, or assembly.
- Vale: verified assembly, supports x86, x64, ARM and Windows, Mac, Linux; uses Dafny and F*.
- Low* and KaRaMeL: a C-like subset of F* with a memory model, compiled to C.
- EverParse: generates verified parsers and formatters from format specs, used in QUIC, DICE, and the Azure networking stack.
- Steel: concurrent separation logic in F* (SteelCore).

## Getting started

- Clone `project-everest/everest`, then run `./everest check`, `./everest pull`, `./everest make`, `./everest test`, `./everest clean`. The generated C and assembly for HACL*, ValeCrypt, and EverCrypt are under version control.
