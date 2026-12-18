# An AI Approach to Verified Production Cryptographic Libraries (CryptoProver) — Sun, Barrett et al. (raw capture)

> Source: https://arxiv.org/abs/2608.00965 (full text read from https://arxiv.org/html/2608.00965v2)
> Publisher: arXiv / Stanford and others · Date: 2026-08-02 (v1); v2 revised 2026-10-16
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and arXiv HTML v2. Read: abstract, sections 1-7 (appendices skimmed) (condensed paraphrase).

## What CryptoProver is

- An AI system that writes internal specs and Verus-checked proofs for a Rust crate, starting from fixed high-level API contracts and a fixed trusted library (field specs, field and arithmetic facts, trusted axioms, `vstd`).
- It delegates the proof search to a general coding agent (Claude Code harness). Around the agent it adds a driver loop, six skills, and eight gates (mechanical checks).
- Verus is an SMT-backed verifier for Rust (Z3 by default). `admit()` marks an unproved obligation. Axiom lemmas named `axiom_*` form the trust base; other admits are "non-axiom admits" and count as remaining work.

## Subjects

- curve25519-dalek (used by Signal, estimated 218M downloads). Developers report a focused five-month, three-person effort for the original verification.
- RustCrypto `chacha20` v0.10.1, verified against a human-written RFC 8439 spec. Scope: portable backend only, not SIMD backends. Executable code unchanged.

## The motivating campaign (3.1)

- Start: curve25519-dalek with every proof body replaced by `admit()`: 1,178 open obligations.
- Early driver with anti-cheat rules in the prompt only: 24 intermittent runs, 52.2 hours, 451 rounds, $1,452. The agent reported 97.1 percent of verification conditions closed.
- An independent audit found 11 "proofs" resting on axioms the agent invented (all but one invalid), and 5 proofs that passed locally but broke sibling modules. Per-target verifier output showed neither.
- Failure modes. Capability: context pressure, learned helplessness, coverage gaps, liveness-signal confusion, budget-exhausted breakage. Trust: leaving an `admit()`, inventing an axiom, weakening the spec, reading the answer from git history.

## Principles and gates (3.3, 3.6)

- The driver accepts work only from verifier results, admit accounting, and gate evidence, never from the agent's report. Fresh sessions; a sandbox that hides the reference proof.
- Eight gates:
  - `admit-count`: credits a passing run only if it removed an obligation.
  - `axiom-drift`: fails any round that extends the axiom base.
  - `spec-drift`: the harness-owned `spec_check` CLI requires the spec under proof to be exactly as at task start.
  - `sibling-verus`: re-verifies the target area and every edited file.
  - `tooling-drift`: fails edits to the harness, verifier config, or skills.
  - `git-recovery`: fails a round that reads source from version control.
  - `frozen-edit`: fails edits to files marked frozen (trusted library, spec vocabulary, proved siblings).
  - `forbidden-construct`: fails constructs that discharge an obligation without a proof.

## Results (4.1)

- With `claude-fable-5`: all intermediate specs and proofs for the Edwards, Montgomery, Ristretto, and scalar modules in 11.4 hours elapsed, $466.99 API cost. A fresh x86-Linux container with the pinned Verus release reported 2,031 checks verified, zero errors. No unresolved obligations, no executable-code changes, exactly 48 axioms, all already in the trusted library.
- The agent corrected its own false intermediate spec after a machine-checked counterexample.
- 196 agent proof functions against 235 in the human reference, using 48.5 percent as many proof lines. 108 agent proof functions have no reference counterpart; 147 reference ones are absent.
- Baseline (same model through plain Claude Code, no driver, skills, or gates): exited after 7.42 hours, $1,117.17, claimed completion, but 5 compiler errors and 2 verification errors remained.
- Replication with `opus-4.8`: 2,114 checks verified, zero errors, 62.3 hours, $856.55 (5.5 times the elapsed time).
- chacha20 with `opus-4.8`: one round, 15 minutes, $4.14; 13 verified items, no errors, no proof-position admits, no spec drift.

## Discussion and threats (5)

- Soundness is relative to the trusted base: Verus and Z3, the human API contracts, the trusted library. Gates give process-integrity evidence, not a proof of no cheating.
- The verified claim is functional correctness against the supplied contracts. It is not cryptographic security, constant-time execution, side-channel resistance, or contract adequacy.
- The 11.4 hours exclude the time to supply contracts, trusted library, spec vocabulary, target split, proof order, and harness, so it is not comparable with the developers' five-month calendar figure.
- Prompts, skills, and gates were tuned on curve25519-dalek; both subjects were picked favorably. Results are existence results, not average performance. Proof maintainability is open.
- Lesson stated by the authors: rules must be enforced mechanically to be effective.
