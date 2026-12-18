# LNSym: Armv8 native-code symbolic simulator in Lean — leanprover (raw capture)

> Source: https://github.com/leanprover/LNSym
> Publisher: leanprover (GitHub; AWS-led per other sources, not stated on the page) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). The manifest also lists WebFetch; this capture used only the fetch tool.

## README

- LNSym is a symbolic simulator for Armv8 machine-code programs, written in Lean 4. The repository is the Lean counterpart of "NSym", the tool that the AWS-LC verification repository uses for AArch64 proofs.
- Prerequisite: Lean 4 and an editor plug-in. Build with `make` at the top level. It fetches Lean dependencies, builds the library (including the proofs), and runs conformance testing. Conformance testing is skipped on machines that are not Aarch64.
- Default invocation: `make all VERBOSE=--verbose NUM_TESTS=20`.
- Makefile targets: `clean`, `clean_all`, `specs` (specifications of native-code programs), `proofs`, `tests` (concrete tests), `cosim` (conformance testing), `awslc_elf` (ELF loading tests for AWS-LC), `benchmarks`, `profiler`.
- Variables: `VERBOSE` (prints disassembly of tested instructions; default on), `NUM_TESTS` (random tests per instruction class; default 20).
- Directory overview:
  - `Arm`: formalization of the Armv8 AArch64 ISA.
  - `Specs`: specifications of algorithms of interest.
  - `Proofs`: proofs of Arm native-code programs.
  - `Tests`: concrete tests of Arm native-code programs.
- Other folders: `Tactics`, `Correctness`, `Benchmarks`, `doc`, `scripts`. Apache-2.0 license. 327 commits, 132 stars, 32 forks. Topic tag: `lean4`.
- The README does not state a Lean version, a list of verified programs, or the trusted base.
