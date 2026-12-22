# Code Proof For Everybody — Meta Superintelligence Labs (raw capture)

> Source: https://research.meta.ai/blog/code-proof-for-everybody/
> Publisher: Meta Superintelligence Labs (research.meta.ai) · Date: 2026-12-14
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 22,730 characters; whole page). Condensed paraphrase.

Reading time on the page: 16 minutes. Team: Peter O'Hearn, Sacha-Élie Ayoun, Shuchao Bi, Maya Bechler-Speicher, Ákos Hajdu, Mark Harman, Pascal Kesseli, Yong Lin, David Pichardie, Azalea Raad, Robert Rusch, Opale Sjöstedt, Martin Trojer, Zheng Zhao. Tool and model named: Muse Code (harness) with the Muse Wonder Full model.

## Introduction (no heading)

- AI agents get better at finding inputs that exploit bugs, and also at finding logical proofs. A proof can show that a formal safety property holds for every input to a piece of code.
- Meta lists related 2026 work: Kaashoek and Zeldovich (xv6), Anthropic and Theorem, Google DeepMind (AlphaProof Code), Harmonic (Aristotle), &Truth, GenProof, Math Inc, and Amazon Science (Verus).
- Meta describes Leanified Hoare Logic (LHL), a minimal embedding of Hoare logic into the Lean proof assistant. It also releases `code-proof`, an agentic skill.
- Meta says it used LHL internally to prove theorems about foundational libraries and found "serious bugs".

## Two patches and a proof

- Example: path traversal in Apache HTTP Server, CVE-2021-41773. The fix in 2.4.50 was incomplete (CVE-2021-42013). Version 2.4.51 patched it again.
- Meta built a proof about the C code of Apache 2.4.51 with Muse Code and Muse Wonder Full, and checked it in Lean.
- What the proof says: when the request-path code returns with an alias match, the result is the alias's configured directory plus a suffix with no `.` or `..` segments.
- Limits stated: the guarantee covers the path string Apache builds, not how the filesystem resolves it (for example through symbolic links). It shows one security property holds for every input in scope, not that the code does everything it should.
- The proof uses a loop invariant on the path normalizer: the output so far acts like a stack of directory names.

## Leanified Hoare Logic

- A Hoare triple has the form `{precondition} code {postcondition}`. Triple semantics: for all terminating executions, if the precondition holds at the start, then the postcondition holds at the end and no runtime error occurs.
- LHL language: while loops, assignment, arrays. A program is an abstract syntax tree in Lean. States map variables to values. Pre- and postconditions are sets of states. An operational semantics written in Lean defines executions and errors. This is a "deep embedding".
- Demo: a proof that `quicksort()` sorts for all inputs.

## LHL in the wild: Cert, Flight, and Breeze

- **Cert.** Uses the CompCert semantics of C as the states and transitions. Status: a `ProofCert` verifier for sequential C only; concurrency is under development. Applied to the Apache patch, other CVE patches, Karatsuba multiplication, Dijkstra shortest path, Heapsort, and whole small repos such as fastLZ (compressor and decompressor match reference specs and cause no undefined behavior). Used inside Meta to optimize performance-sensitive code while it keeps correctness.
- **Flight.** An LLM generates a semantics for one program "on the fly". Meta checks that semantics against the program's runtime by running compiler conformance tests. Applied to about 62k lines of internal C++ ("Project Z"), converted to about 252k lines of Lean. Found "numerous bugs, some high severity". Example proved property: every range is copied to a new owner before it is deleted. Lessons: explicit modularization makes proof search more automatic; human review of verification assumptions is still slow and project-specific. Meta also released `muta-assist` (mutation testing of semantics against an interpreter), and proved refinement between the C++ embedding and ARM64 machine-code semantics (a subset of sail-arm, LNSym, and standalone models), function by function. Flight covers 14 programming languages.
- **Breeze.** Maps a program straight into the LHL language, as if LHL were a compiler target, and proposes candidate specs at the same time. Used on "Project J", where an agent wrote programs by hill-climbing against test objectives. Found hundreds of bugs in the first iteration. Agent-written fixes often added new bugs. After Breeze stopped finding bugs, Meta moved to Flight. Samples show Breeze succeeding where Flight still finds a bug, and three Breeze examples for concurrency CVEs.

## Get started (releases)

- `facebookresearch/leanified-hoare-logic` repo and tech report arXiv 2612.19763.
- `facebookresearch/proofcert` repo (ProofCert verifier for C).
- `facebookresearch/code-proof` repo: an agentic skill that packages ProofCert, Flight, and Breeze modes, `muta-assist`, and select proofs for classic algorithms, CVE patches, and small repos.

## Appendix

- **LHL in the lab.** Quicksort proof effort in tokens: 1.38M tokens for a "semantic" proof (directly on the triple semantics) and 1.08M tokens for a VCGen proof (verification-condition generation, as in Dafny and Verus). Meta calls this a modest win for VCGen, and says the tech report shows it holds across more programs. Meta was surprised that pure semantic reasoning did so well, and credits recent LLMs. It builds verifiers from pure semantic reasoning first, then lets humans and LLMs build stronger methods. Its VCGen came from optimizing an earlier version with an LLM.
- **Proofs, tests, and vibes.** A proof holds only inside its own world: an idealized program and an idealized intent. Even rigorous semantics have gaps (citing Harman et al., ICSE 2027 keynote). Proof changes where testing must look, not whether to test. "Vibe formalization" means AI proposes a formal description of a program, its spec, and its semantics. Meta presents it as a source of testable hypotheses, and as a placeholder until CompCert-style semantics exist. Flight takes this to the extreme with per-program semantics.
