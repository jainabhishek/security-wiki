# Theorem Proving in Industry with Lean (Sebastian Ullrich, Dutch Formal Methods Day) — Lean FRO (raw capture)

> Source: https://lean-lang.org/presentations/20260604_DFMD
> Publisher: Lean FRO (Sebastian Ullrich, Head of Engineering) · Date: 2026-06-04 (talk date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (slide deck as HTML, all slides read). Condensed paraphrase.

Slide deck. The speaker is Sebastian Ullrich. The event is Dutch Formal Methods Day, June 4, 2026.

## zlib in Lean

- A general-purpose AI converted zlib (a C compression library) to Lean on its own. The Lean version passed the test suite. The AI then proved the code correct.
- Capstone theorem shown: `zlib_decompressSingle_compress (data : ByteArray) (level : UInt8) (maxOutputSize : Nat) (hsize : data.size ≤ maxOutputSize) : ZlibDecode.decompressSingle (ZlibEncode.compress data level) maxOutputSize = .ok data`. Repository: `github.com/kim-em/lean-zip`.
- Links to the blog post "When AI Writes the World's Software, Who Verifies It?" (see S316).

## What is Lean

- A programming language and a proof assistant. One language for code and proofs.
- Lean is implemented in Lean, so it is extensible. It is scalable. It has a small trusted kernel.

## Multiple independent kernels

- Reference kernel (C++), `nanoda` (Rust), `lean4lean` (Lean), `nanobruijn` (Rust), and more.
- `arena.lean-lang.org` hosts independent kernel implementations. Anyone can build a kernel and submit it.
- Claim: disagreement between independent kernels exposes bugs that neither would catch alone.

## The state of Lean (June 2026)

- 250,000+ unique installations: VS Code 143K plus Open VSX 107K.
- 9,000+ GitHub repositories depend on Lean.
- Industry users named: AWS, Google, Microsoft, Mistral, Nethermind, Galois, others.

## Lean beginnings

- Before Lean there was Z3, an SMT solver by Leonardo de Moura. Z3 powered bug-finding pipelines at Microsoft and caught thousands of defects.
- For whole-program verification, proofs built on Z3 were too brittle. Small code edits broke solver traces.
- De Moura started Lean in 2013 to merge interactive and automated theorem proving. Classical logic from the start. Early work with Jeremy Avigad (CMU) on a math library.
- Mathlib: 2.2M+ lines, 270,000+ formalized theorems, 750+ contributors.
- Liquid Tensor Experiment (2020, Peter Scholze's challenge, led by Johan Commelin) verified a proof Scholze still had "small lingering doubts" about.
- Six Fields medalists engaged: Tao, Scholze, Viazovska, Gowers, Hairer, Freedman. Projects listed: Carleson's Theorem (completed), Liquid Tensor Experiment (completed), Equational Theories Project (completed), Sphere Packing, Fermat's Last Theorem (Buzzard), Inter-Universal Teichmüller Theory (Mochizuki).
- ACM SIGPLAN Programming Languages Software Award 2025 citation (quoted on slide): Lean "has become the de facto choice for AI-based systems of mathematical reasoning."

## Software verification with Lean

### SampCert (AWS): verified differential privacy

- Differential privacy is hard to implement. Mironov's attack used floating-point behavior to break DP. Bugs in random number generation have destroyed guarantees in real systems.
- SampCert (Jean-Baptiste Tristan): 12,000+ lines of Lean proof. Discrete Laplace and Gaussian samplers proved correct with Fourier analysis and the Poisson summation formula from Mathlib.
- Deployment: a custom code extractor produces the deployed artifact. The artifact does not go through the Lean compiler. The trusted base includes the extractor, not the compiler.
- Performance claim: SampCert beats diffprivlib by more than 2x for discrete Gaussians. Deployed in AWS Clean Rooms Differential Privacy. PLDI 2025 paper "Verified Foundations for Differential Privacy."

### SymCrypt (Microsoft)

- Microsoft's core crypto library, rewritten in Rust. Aeneas translates safe Rust to pure functional Lean code.
- The team verifies the Rust as engineers write it. No special verification-friendly subset. Code keeps changing (AVX-512, Arm NEON optimizations), and proofs adapt.
- Quote (Son Ho, Microsoft): "We are verifying code faster than we can write it."

### Anneal (Google)

- Google's zerocopy team builds "literate verification" for unsafe Rust with Lean and Aeneas.
- Claim on slide: unsafe Rust accounts for about 2/3 of vulnerabilities in the Rust ecosystem. Safety invariants live only in prose comments.
- Developers write Lean specs in Rust doc comments. Constructs: `spec` blocks for safe code, `unsafe(axiom)` blocks for opaque unsafe operations with pre and post conditions, and type invariants for struct safety.
- Designed for AI agents. Antigravity demonstrated authoring unsafe Rust and proving its soundness.

### Move borrow checker (Ilya Sergey, NUS)

- Formalized and verified the borrow checker of the Move smart contract language in Lean. 39,000 lines of mechanized metatheory.
- "Claude (Opus 4.5/4.6)" handled proof repair, pattern propagation, and routine preservation cases. Humans still supplied new proof strategies. Inter-procedural reasoning for function calls took two days.
- 27 working days. Estimate without AI: 5 to 6 months.

### CSLib and Signal Shot

- CSLib: "a Mathlib for computer science." Steering committee includes Clark Barrett, Swarat Chaudhuri, Jim Grundy, Pushmeet Kohli, Leo de Moura, Fabrizio Montesi.
- Signal Shot: a public moonshot to verify the Signal protocol and its Rust implementation in Lean. Partners: Signal (Rolfe Schmidt), Beneficial AI Foundation (Max Tegmark), Lean FRO. Pieces: Aeneas, Mathlib and CSLib, symbolic automation (`grind`) and scalable verification generation (`SymM`), and AI.

## Proof automation

- Message: tactics are like game moves. Better tactics give shorter proofs and a more powerful AI. Compact proofs give better training data.
- `grind`: new automation shipped in Lean 4.22 (de Moura, Kim Morrison). Works like a virtual whiteboard inspired by SMT solvers. Engines: congruence closure, E-matching, constraint propagation, guided case analysis. Solvers: `cutsat` (linear integer arithmetic), commutative rings (Gröbner), `linarith`, AC. Native to dependent type theory. Produces ordinary Lean proof terms that the kernel can check.
- VC generators built on Lean: Aeneas, Velvet (Dafny-style verifier), `mvcgen` (monadic programs). Problem stated: VC generation with proof assistants has not scaled so far, as Chlipala's group documented for Rocq.
- Kraken (Google): an x64 model in Lean for verifying sequential software. Started after the Lean@Google Hackathon in December 2025.
- "Andres' Challenge" (Andres Erbsen, Google): a minimal scaling test. A tiny imperative language (`Cmd` with `skip`, `set`, `seq`, `input`), an operational semantics `Exec`, and a generated program with `n` repeated steps. With default `MetaM`, proof time grows superlinearly.
- `SymM`: new monadic framework for high-performance verification, built for tools such as Aeneas, `mvcgen`, and Velvet. Needs: efficient `apply`, preserved term sharing, reuse of `simp`/`grind` data across VCs. Without it, verifying something as large as Signal would be too slow.
- `mvcgen` ported to `SymM`: linear out to n=1000. Velvet ported to `SymM` (Lean FRO intern): before, about 3x slower than Dafny. After, faster than Dafny on 24 of 27 benchmarks and competitive on the other 3 (preliminary). Slide note: Dafny has a vast trusted base.

## Lean FRO

- Launched August 2023 by Leonardo de Moura and Sebastian Ullrich as a non-profit. 20 engineers. Public roadmap.

## Conclusion (slide)

- Proof assistant based verification gives the highest assurance, in mathematics and in industry.
- "Generative AI" is not enough. Classical AI and general scalability matter as much.
- Program verification can require framework changes to scale.
