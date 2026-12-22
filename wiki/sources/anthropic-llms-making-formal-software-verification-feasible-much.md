---
title: LLMs are making formal software verification feasible at a much larger scale
type: source
created: 2026-12-16
updated: 2026-12-21
author: Anthropic Frontier Red Team, with Theorem
date: 2026-10-22
source_url: https://www.anthropic.com/research/formal-verification
source_path: raw/anthropic-llms-making-formal-software-verification-feasible-much.md
source_id: S367
publisher: Anthropic (with Theorem)
evidence: vendor-measured
edition: OSS-Fuzz proof campaign, October 2026; proofs in Rocq (version not stated) over RISC-V and Linux semantics from Theorem
models: [claude-opus-5-5, "Opus 5"]
as_of: 2026-10-22
status:
superseded_by: []
tags: [formal-verification, oss-fuzz, risc-v, rocq, theorem, claude, proof-reuse]
---

# LLMs are making formal software verification feasible at a much larger scale

> Anthropic and Theorem report that Claude proved the absence of crashes on any input under 64 MB for 239 fuzz entry points in 123 OSS-Fuzz libraries, at RISC-V machine-code level, and found bugs on the way.

## Summary

Anthropic turned existing fuzz tests into formal specifications: "this fuzz test never crashes for any input under 64 MB". Claude then wrote proofs about the compiled RISC-V code, using Theorem's RISC-V and Linux process semantics. The Rocq proof checker validates the proofs. Over a few weeks, Claude patched the bugs it found and proved 239 entry points across 123 OSS-Fuzz libraries, about 180 million lines of Rocq in total. Attempting the proofs found hundreds of bugs, some that fuzzers are unlikely to find. Anthropic adds smaller case studies (zlib in the Linux kernel, a Python interpreter in Rust, a PDF reader) and shows that newer models and shared proofs lower the token cost. It states the limits plainly: "formally verified" does not mean bug-free.

## Key points

- **Scale.** 239 entry points; 123 libraries; about 180 million lines of Rocq; typical proof about 600,000 lines; median binary 18,000 RISC-V instructions.
- **Property.** No crash (ASan error or failed assertion) for any input under 64 MB, every modeled Linux response, and every memory layout. Assumes a single-threaded static binary, fixed memory budget, RISC-V with Linux (musl libc).
- **What to trust.** The RISC-V and Linux process models; the exact theorem statements; the Rocq checker (and, by footnote, the hardware, OS, and OCaml compiler under it).
- **Bugs.** Hundreds found. Examples: a counter underflow causing an out-of-bounds write on about 20 MB inputs; an out-of-bounds read needing a 64 MB input and over 2 GB memory; a rediscovery of CVE-2026-56132 in libexpat; a logic bug where a file-loading restriction was not always enforced.
- **Reward-hacking guard.** Claude could make a theorem easy by rewriting the program, so Anthropic penalized patches, rewarded proving which inputs a patch changes, and audited patches.
- **Other studies.** RFC 1950 specification and proof for the Linux kernel's zlib (x86 binary, Claude-written semantics); a Rust Python interpreter proved with Verus, identical to CPython on 99.95% of 1.7 million random programs; a PDF reader where verification found "as many security bugs in one week as are typically reported in a year".
- **Cost trend.** On 36 small tasks, Opus 5.5 proved half with about 40% fewer tokens than Opus 5. Agents that could copy each other's proofs used 17% fewer tokens.
- **Limits.** Real machines run x86 or ARM with glibc, not the modeled RISC-V with musl. ASan misses some memory-safety bugs. Not every entry point was proved. A caller can still misuse a library.

## Practical takeaways

- Use your fuzz harnesses as specifications. A fuzz test that never crashes is a precise property that an agent can try to prove. Start with one entry point of a small C library in your product.
- Treat failed proof attempts as bug reports. Anthropic found real bugs while proofs failed.
- Run proof agents under the guard that Anthropic used: log every patch, penalize edits to the program, and review them. Otherwise the agent can win by changing the code.
- Reuse proofs. Keep finished proofs in one shared workspace so later agents can copy and adapt them.
- Pilot cost: proofs took hundreds of millions of tokens. Estimate before you commit; Theorem offers to run its pipeline for open-source projects.
- Keep fuzzing. The proof covers one architecture, one libc, and bounded input size.

## Entities

[[anthropic]], [[oss-fuzz]], [[rocq]], [[verus]], [[claude-code]], [[sel4]].

## Concepts

[[ai-assisted-formal-verification]], [[fuzzing]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]], [[ai-vulnerability-discovery]].

## Notable claims & data

- Model-scoped: "Opus 5.5 ... about 40% fewer tokens than Opus 5" holds for 36 tasks, three attempts each, 5M-token budget. The post gives model names, not API IDs; `models:` above uses the likely IDs and needs a check against the vendor's model list.
- Cost context: seL4 took 2 person-years to write and 20 to verify (as cited by Anthropic; see [[sel4-proofs]]).
- Anthropic reports that Claude generated x86 semantics and found "hundreds of mistakes" in official reference documentation. Nobody outside Anthropic can check this yet.
- Version gap: the Rocq version is not stated.

## Connections

- Same wave of results: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[meta-code-proof-everybody]], [[axiom-formally-verifying-openssl-technical-report]].
- [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]] says Theorem, Anthropic, and Google verify at machine level.
- Related Anthropic work: [[anthropic-llms-secure-source-code]].
- Fuzzing context: OSS-Fuzz; see also [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]].
