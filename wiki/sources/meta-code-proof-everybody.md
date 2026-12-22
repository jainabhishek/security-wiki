---
title: Code Proof For Everybody
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta Superintelligence Labs (Peter O'Hearn and 13 co-authors)
date: 2026-12-14
source_url: https://research.meta.ai/blog/code-proof-for-everybody/
source_path: raw/meta-code-proof-everybody.md
source_id: S362
publisher: Meta Superintelligence Labs (research.meta.ai)
evidence: vendor-claim
edition: Leanified Hoare Logic, ProofCert, and code-proof releases of December 2026; no Lean version stated
models: [Muse Wonder Full]
as_of: 2026-12-14
status:
superseded_by: []
tags: [meta, code-proof, leanified-hoare-logic, proofcert, vibe-formalization, apache-httpd]
---

# Code Proof For Everybody

> Meta's blog post that releases Leanified Hoare Logic, the ProofCert C verifier, and the `code-proof` agent skill, and describes three ways Meta proves real code with Lean.

## Summary

Meta Superintelligence Labs describes how it uses an AI agent (Muse Code with the Muse Wonder Full model) to write Lean proofs about code. The base is Leanified Hoare Logic (LHL), a small embedding of Hoare logic in Lean. Meta shows one worked example: a proof about the Apache HTTP Server 2.4.51 path normalizer after two patches for CVE-2021-41773 and CVE-2021-42013. It then names three methods that differ in where the semantics come from: Cert (the CompCert semantics of C), Flight (a semantics that an LLM writes for one program and that tests check), and Breeze (map the program straight into LHL). Meta reports bugs found on internal code. The post is clear that a proof holds only inside its own model and that "vibed" semantics need human review.

## Key points

- **Apache example.** The proof says: when the request-path code returns a match, the result is the alias directory plus a suffix with no `.` or `..` segments. It concerns the path string, not how the filesystem resolves it (symbolic links are out of scope). It is not a proof that the code does everything it should.
- **Cert.** Uses CompCert's C semantics. `ProofCert` works for sequential C only; concurrency is under development. Used on the Apache patch, other CVE patches, classic algorithms, and small repos such as fastLZ.
- **Flight.** An LLM writes the semantics "on the fly"; compiler conformance tests check it. Applied to about 62k lines of internal C++ (about 252k lines of Lean). Meta reports "numerous bugs, some high severity". Meta covers 14 languages with Flight.
- **Breeze.** Maps a program into LHL and proposes specs. Found hundreds of bugs in its first iteration on an agent-written program ("Project J"). Agent fixes often introduced new bugs.
- **Lessons.** Explicit module boundaries make LLM proof search work. Human review of assumptions is still needed and costs time.
- **Tools released.** `leanified-hoare-logic` repo and arXiv 2612.19763; `proofcert` repo; `code-proof` agent skill with Flight and Breeze modes; `muta-assist`, a mutation tester for semantics.
- **Appendix numbers.** Quicksort proof: 1.38M tokens for the "semantic" method, 1.08M tokens for VCGen.
- **Limits stated.** A proof ties an idealized program to an idealized intent. The semantic gap stays. Proof moves testing to the models and specifications.

## Practical takeaways

- To try this on your code: install the `code-proof` skill from the `facebookresearch/code-proof` repo and run it on one small, pure C function (a parser or a path normalizer). Pick a property that you can say in one sentence, such as "output has no `..` segment".
- For a CVE patch, ask the agent for a proof of the property that the patch is meant to enforce. A unit test shows one blocked input. A proof covers every input in scope.
- If your language has no rigorous semantics (C++ and others), use Flight or Breeze only as bug finders. Do not describe the result as a verified system. Review the generated semantics by hand.
- Record the assumptions for every proof next to the code: semantics source, model name and version, property, and what is out of scope.
- Run the mutation check (`muta-assist` or your own) on any LLM-written semantics before you trust a proof that rests on it.

## Entities

[[meta]], [[lean]], [[code-proof]].

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[specification-gap]], [[proof-trust-base]], [[ai-vulnerability-discovery]], [[static-analysis]].

## Notable claims & data

- Bug counts on Project Z and Project J are Meta's claims about internal code. Nobody outside Meta can check them.
- Model-scoped: proof-effort numbers hold for Muse Wonder (Full) in the Muse Code harness (`models:` above; the post gives no API model ID).
- The post cites several other 2026 efforts (Kaashoek and Zeldovich, Anthropic and Theorem, DeepMind, Harmonic, &Truth, GenProof, Math Inc, Amazon Verus). It agrees with them that proof is "becoming more practically viable".

## Connections

- Companion paper: [[arxiv-leanified-hoare-logic]]. Code pages: [[meta-facebookresearch-code-proof]], [[meta-facebookresearch-leanified-hoare-logic]], [[meta-facebookresearch-proofcert]].
- Cites and agrees with: [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[genproof-proofs-cheap-now-specs-next]], [[math-inc-brings-ai-driven-formal-verification]].
- Same warning about the specification gap as [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] (specifications are the hard part) and [[anthropic-llms-making-formal-software-verification-feasible-much]] ("formally verified" does not mean bug-free).
