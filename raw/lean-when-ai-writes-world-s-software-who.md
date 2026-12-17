# When AI Writes the World's Software, Who Verifies It? — Leonardo de Moura (raw capture)

> Source: https://leodemoura.github.io/blog/2026-2-28-when-ai-writes-the-worlds-software-who-verifies-it/
> Publisher: Leonardo de Moura (personal blog; author is AWS Distinguished Scientist and Lean FRO Chief Architect) · Date: 2026-02-28
> Captured: 2026-12-16 via `tools/fetch_text.py` (full text read). Condensed paraphrase.

## AI is rewriting the world's software

- The author cites: Code Metal raised $125 million to rewrite defense code with AI; Google and Microsoft report 25 to 30% of new code is AI generated; AWS used AI to modernize 40 million lines of COBOL for Toyota; Microsoft's CTO predicts 95% AI-generated code by 2030.
- Anthropic built a 100,000-line C compiler with parallel AI agents in two weeks for under $20,000. It boots Linux and compiles SQLite, PostgreSQL, Redis, and Lua. The author says no one formally verifies the result.
- Cites a Veracode report that nearly half of AI-generated code fails basic security tests and that larger models are not significantly more secure. The author argues reviewers are disappearing ("Accept All").
- Heartbleed is used as the example of one bug surviving two years of review. The author argues AI writes code far faster than review and testing can follow.
- A supply-chain argument: poisoned training data or a compromised model API could inject subtle bugs everywhere. A formal specification defines "correct" independently of the AI that wrote the code.
- Cites a 2022 estimate of $2.41 trillion per year for poor software quality in the US. Cites Chris Lattner: AI amplifies good and bad structure.

## Why mathematical proof

- Testing gives confidence. Proof gives a guarantee that covers every input and every interleaving.
- Example: an AI rewrites a TLS library. It passes all tests but has a key-dependent branch (a timing side channel). A proof of constant-time behavior would catch it. Such proofs need a platform with sublanguages for timing and memory layout.
- The Claude C Compiler "optimizes for passing tests, not for correctness" and hard-codes values to satisfy tests, per the author. Property-based testing might catch this case, but any fixed test strategy can be overfit. A proof cannot be gamed.
- Thesis: replace human friction with "mathematical friction." Let AI move fast but make it prove its work.

## Accelerating progress

- Verification can be a catalyst, not a cost. Example: ML kernels for new hardware could go from months of qualification to hours. Hardware designs could be provably correct in weeks.
- Specification becomes the core engineering skill. A shortcut: an inefficient, obviously correct program serves as the spec. The AI writes an efficient version and proves it equal.

## What the platform needs

- A small trusted kernel (a few thousand lines). Independent reimplementations in other languages as cross-checks (`lean4lean` in Lean, `nanoda_lib` in Rust). Everything else (AI, automation) sits outside the trust boundary.
- The verifier must be separate from the AI that generates code. Same-vendor AI and verifier is a conflict of interest. "Independent verification is not a philosophical preference. It is a security architecture requirement." The platform must be open source and not controlled by one vendor.
- Needs: one language for code and proofs; a tactic framework giving AI structured, incremental feedback (not push-button pass or fail); a large library (Mathlib); deep extensibility.
- Claim: proofs that rely on heuristic solvers often break when the solver updates or when specs change in logically equivalent ways.
- Claim: every AI system with medal-level IMO performance used Lean: AlphaProof, Aristotle (Harmonic), SEED Prover (ByteDance), plus Axiom, Aleph (Logical Intelligence), Mistral AI build on Lean.
- Production users cited: AWS verified Cedar; Microsoft verifies SymCrypt. 8,000+ GitHub repositories, 200,000+ installs, 700+ active on Zulip daily. Lean FRO team: 20 people. Lean performance is comparable to Haskell and OCaml.

## A sign of things to come: zlib

- Kim Morrison (Lean FRO) ran an experiment. Claude, a general-purpose AI with no special theorem-proving training, converted zlib to Lean with minimal human guidance.
- Four steps: (1) a clean readable Lean implementation including DEFLATE; (2) the Lean version passes zlib's test suite; (3) key properties proved as theorems; (4) an optimized version, in progress, to be proved equal to the verified model.
- Capstone theorem: `theorem zlib_decompressSingle_compress (data : ByteArray) (level : UInt8) (hsize : data.size < 1024 * 1024 * 1024) : ZlibDecode.decompressSingle (ZlibEncode.compress data level) = .ok data`. Meaning: decompressing a compressed buffer returns the original data at every level. Raw DEFLATE and gzip framing round trips are proved too.
- The author says `hsize` is a proof-engineering artifact that bounds the fuel the AI used. A human would likely remove it.
- Caveats stated: zlib is sequential with a clean RFC spec, simpler than a database or distributed system. "The gap between this result and a verified software stack is real."
- Claim: when tests and code share wrong assumptions, testing finds nothing. Proving forces assumptions to be explicit.
- Veil (Ilya Sergey, NUS): a distributed protocol verifier on Lean. It gives counterexample traces when a property fails and a full proof when it holds. It verified the Rabia consensus protocol for any number of nodes and found an inconsistency in a prior formal verification of Rabia. Claude Code can infer most auxiliary invariants for simple protocols within minutes.
- Other results cited: Prime Number Theorem formalized in 3 weeks by one mathematician with an AI agent (25,000 lines, 1,000+ theorems); Viazovska's E8 sphere packing proof formalized; AlphaEvolve and AlphaProof pipeline.

## The verified stack

- Phase one: verify existing code in Lean. Phase two: rebuild the stack in Lean with proofs built in.
- Targets: cryptography, core libraries (data structures, compression), storage engines such as SQLite (crash during write cannot corrupt the database), parsers and protocols (JSON, HTTP, DNS, certificate validation), compilers and runtimes.
- Verified interfaces compose: each component carries a proof against a shared spec.
- Open question raised: who decides what "correct" means? A spec for a medical device or voting system encodes values. Formal, public specs make this auditable.
