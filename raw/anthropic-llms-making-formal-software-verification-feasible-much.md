# LLMs are making formal software verification feasible at a much larger scale — Anthropic (raw capture)

> Source: https://www.anthropic.com/research/formal-verification
> Publisher: Anthropic Frontier Red Team (with Theorem) · Date: 2026-10-22
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 27,415 characters; whole post; the linked PDF appendix and expert report were not read). Condensed paraphrase.

## Summary

- With Theorem, Anthropic used Claude to prove security properties at the assembly level (RISC-V) in over 100 open-source libraries. Anthropic calls this the first large-scale effort of its kind on production software at that level.
- While writing the proofs, Claude found bugs that had survived "trillions of test runs".
- Anthropic publishes a subset of the proofs (`theorem-labs/oss-verify-proofs`) and the RISC-V and OS semantics (`theorem-labs/rocq-linux-process-semantics`). Theorem offers to run the pipeline for other open-source projects and publishes a Claude skill (`oss-verify`, `add-project`).

## Introduction

- Context: over 1,000 Linux kernel vulnerabilities disclosed recently; models chain small bugs into exploits.
- Cost context: seL4 took 2 person-years to implement and 20 to verify.
- Result: Claude proved that 123 open-source libraries exit normally, with no memory-safety error or failed assertion, for every input under 64 MB, every modeled Linux OS response, and every memory layout. Assumptions: a single-threaded static binary with a fixed memory budget, on a RISC-V CPU with Linux.

## Turning tests into proofs

- Method: turn each existing fuzz test into a specification: "this fuzz test never crashes for any input under 64 MB". The compiled RISC-V executable, Theorem's RISC-V and Linux process semantics, and the no-crash property yield the specification. Claude writes the proof. The Rocq kernel checks it.
- Source projects: Google OSS-Fuzz. C and C++ builds use AddressSanitizer (ASan), so memory errors cause crashes.
- Scale: 239 entry points across 123 OSS-Fuzz libraries, in a few weeks. About 180 million lines of Rocq; a typical proof about 600,000 lines; binaries with a median of 18,000 RISC-V instructions.
- What a developer must trust: the RISC-V and Linux process models; the exact theorem statements; the Rocq proof checker (and, in a footnote, the hardware, OS, and OCaml compiler under it). The Rocq version is not stated.
- Anthropic stresses that this does not mean the libraries have no bugs.

## Finding and fixing bugs

- Attempting the proofs found hundreds of bugs. Claude patched bugs and re-proved the regenerated specification. Reward-hacking guard (footnote 6): patches were penalized, extra credit went to proving which inputs a patch changes and how few, and patches were logged and audited.
- Bugs a fuzzer would unlikely find: a counter underflow in a decompressor leading to an out-of-bounds write on about 20 MB inputs with a rare layout; an out-of-bounds read in an image decoder needing a 64 MB input and over 2 GB memory; an out-of-bounds read needing a call sequence across two handles to one file; a rediscovery of CVE-2026-56132 in libexpat (deeply nested input); a logic bug where a file-restriction feature was not always enforced.
- Properties beyond memory safety come free when the fuzz test checks them (for example LZO compress-then-decompress equals the original). For `cpp-httplib`, Claude had to prove on machine code that libc++'s red-black tree rebalancing keeps depth logarithmic.

## Other case studies

- Claude wrote a formal spec of RFC 1950 (zlib) and proved the Linux kernel's zlib x86 binary correct against it, using Claude-generated, heavily tested x86 semantics. Only minor, unexploitable corner-case bugs were found. Repeated for half a dozen other libraries.
- A Python interpreter in Rust, proved with Verus to follow CPython semantics from an academic paper: identical behavior in 99.95% of 1.7 million random programs.
- Attempts on widely used applications found a logic bug latent over a decade, and, for a PDF reader, "as many security bugs in one week as are typically reported in a year".

## This is just the beginning

- Proofs can take hundreds of millions of tokens.
- 36 small verification tasks from real OSS-Fuzz code: Opus 5.5 proved half of them with about 40% fewer tokens than Opus 5 (three independent attempts per task, 5M-token budget).
- Proof reuse: when agents could copy each other's proofs, they used 17% fewer tokens than working alone; the solo cost of the same task was higher in 30 of the 34 completed proofs.
- Theorem's roadmap targets the Nix ecosystem (glibc, OpenSSL, cURL).

## Limitations (stated by Anthropic)

- "Formally verified" does not mean bug-free. A checker cannot tell whether the specification matches reality.
- The real machine differs from the model: proofs cover single-threaded static RISC-V binaries linked to musl libc; most users run x86 or ARM with glibc.
- Coverage gaps: ASan misses some memory-safety bugs; not all entry points were proved; verifying every entry point does not cover a whole library; callers may misuse the library.
- Footnote 7: Claude generated the ISA semantics for x86 itself; Anthropic reports it found hundreds of errors in official reference documentation and a few hardware bugs, and that the semantics can boot an Ubuntu userspace on a Linux kernel.
