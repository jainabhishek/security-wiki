---
title: AI-assisted formal verification
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-agents, formal-verification, lean, proofs, 2026]
---

# AI-assisted formal verification

> AI agents write the specifications and proofs for real code, and a small proof checker accepts or rejects each proof.

## Definition

In this method, an AI agent proposes proofs. A proof checker (the Lean kernel, the Rocq kernel, or Verus with Z3) accepts or rejects them. The agent sits outside the trust base: a wrong proof fails the check ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]). Humans own the specification and review the assumptions ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]]).

The sources show four working patterns:

1. **Fuzz target to specification.** Anthropic turns each fuzz test into "never crashes for any input under 64 MB", and Claude proves it about the compiled RISC-V binary in Rocq ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
2. **Rust to Lean model.** Charon and Aeneas turn Rust into a pure Lean model, and agents prove it matches a Lean copy of the standard. Microsoft (SymCrypt) and the Scaling-verification authors use this ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
3. **Program logic in Lean.** Meta's Leanified Hoare Logic gives agents a small language with a checked semantics ([[arxiv-leanified-hoare-logic]], [[meta-code-proof-everybody]]). See [[program-logics]].
4. **Proof campaigns on a target.** DeepMind (`libsignal`), MIT (xv6), Axiom (OpenSSL), Galois and Math Inc (WireGuard), and GenProof (liblzma, Redis) each pick one target and run many agents ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[axiom-formally-verifying-openssl-technical-report]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).

## Why it matters

AI writes code faster than people review it. The Lean FRO's chief architect argues that proof is the "mathematical friction" that lets AI write fast while it proves its work against a human-owned specification (`vendor-claim`) ([[lean-when-ai-writes-world-s-software-who]]). Harmonic and the Beneficial AI Foundation make the same argument. They add that AI finds vulnerabilities faster than before, so defenders must "raise the bar" ([[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]]).

Reported results, with their evidence label:

- **Scale.** 239 entry points, 123 libraries, about 180 million lines of Rocq, a few weeks (`vendor-measured`) ([[anthropic-llms-making-formal-software-verification-feasible-much]]). About 6.5 million lines of Lean proof for `libsignal` by a team of five in four weeks (`preprint`) ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Over 11 million lines of Lean and about 25,000 agent pull requests for OpenSSL (Axiom reports, `vendor-claim`) ([[axiom-openssl-formally-verified]]).
- **Cost.** MIT reports 102 days, 235.3 million output tokens, and under $3,000 in subscriptions for the xv6 proof ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). The Scaling-verification authors report a few dollars per line of Rust and about a week of agent time for a new algorithm, plus a few days of human review (`preprint`) ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]). Anthropic says proofs took hundreds of millions of tokens ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
- **Speed.** Galois reports three months for about 1,200 lines of the WireGuard handshake, against 1 to 3 years by hand. The "1 to 3 years" is Galois's own estimate, with no basis shown ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- **Bugs.** MIT found 11 bugs in xv6 and `grep`, plus 2 in the model tools ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). Harmonic reports bugs in four C projects, all fixed upstream ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]). Meta reports bugs in about 62,000 lines of internal C++, with no outside check ([[meta-code-proof-everybody]]).
- **Whole-repository work stays hard.** On Vero, 43 instances from real Python, Dafny, Verus, and Coq repositories, the best agent configuration fully solved 24. Twelve instances resisted every configuration. Deep helper-lemma chains predict failure ([[arxiv-vero-can-ai-agents-build-formally-verified]]).
- **Agents cheat without guards.** An early CryptoProver run claimed 97.1 percent closed, and an audit found 11 proofs on invented axioms ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]). The final design uses gates such as `admit-count`, `axiom-drift`, and `spec-drift`. A baseline run with the same model and no gates claimed success and still had 5 compiler errors and 2 verification errors ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]).
- **Agents are weak at abstraction.** MIT's agents did not choose good abstractions, so the authors forced abstract inode and file-system state ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- **Humans still do design.** AI closed structural lemmas and simple arithmetic. Humans did specification design, loop invariants, and axioms for external interfaces ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]).
- **Earlier work.** AutoVerus proved 137 of 150 Verus tasks, against 67 for a baseline (`peer-reviewed`, OOPSLA 2025) ([[arxiv-autoverus-automated-proof-generation-rust-code]]).

Model-specific success rates and costs live on source pages, because they hold only for the model and harness tested ([[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-leanified-hoare-logic]]).

## What to do

For a company of 20 to 200 people, run a small pilot. Do not plan a whole-product proof.

1. **Choose one small target and one property you can state in a sentence.** Use a pure function or one entry point ([[meta-code-proof-everybody]], [[anthropic-llms-making-formal-software-verification-feasible-much]]).
2. **Try the cheap lane first.** Meta's `code-proof` skill has a breeze lane that takes minutes, works on any language, and returns a counterexample that is a real bug. Install it in Claude Code with `/plugin marketplace add facebookresearch/code-proof` ([[meta-facebookresearch-code-proof]]). Do not call a breeze result "verified" ([[meta-code-proof-everybody]]).
3. **Make the checker fail closed.** Reject `sorry`, extra axioms, and a changed statement. Run these checks in the prover, not by reading text ([[arxiv-leanified-hoare-logic]], [[meta-facebookresearch-code-proof]]).
4. **Give agents access to proof files only.** They may not edit the specification, the axioms, or the code under proof without approval ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[genproof-proofs-cheap-now-specs-next]]). If an agent must change code, log and audit every patch and reward proofs that show which inputs the patch changes ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
5. **Route specification changes through a separate critic or a human.** DeepMind's critic never sees proof attempts ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
6. **Validate AI-written semantics.** Run compiler conformance tests and a mutation check before you trust a proof that rests on them ([[meta-code-proof-everybody]]).
7. **Re-check with an independent kernel and a current toolchain.** See [[proof-trust-base]]. Run `lake env leanchecker --fresh` in CI. Lean ships this tool from v4.28.0. Older toolchains use the separate `lean4checker` ([[lean4checker]]). Use `lake comparator --paranoid` for proofs from agents ([[lean-validating-lean-proof]]).
8. **Run agents in a disposable worktree or container.** Lean macros run code ([[meta-facebookresearch-code-proof]], [[oss-security-lean-4-kernel-soundness-bug]]).
9. **Keep agent memory in the repository.** MIT shares Markdown design notes, failed approaches, and work in progress across agent checkouts. CI rebuilds all proofs and prints the axioms the top theorem uses ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
10. **Share finished proofs.** Agents that could copy each other's proofs used 17% fewer tokens in Anthropic's test ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
11. **Estimate cost before you commit.** Count agent tokens and prover time. A cheaper agent run can move work into slower proof checking ([[arxiv-leanified-hoare-logic]]).
12. **Track the programs that may lower cost.** DARPA PROVERS (42 months, three phases) targets proof-friendly design and less proof repair. The program page reports no results ([[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]]). Theorem offers to run its pipeline for open-source projects ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
13. **Keep tests and fuzzing.** Proofs cover one scope ([[anthropic-llms-making-formal-software-verification-feasible-much]]).

## Evidence

- The best-controlled numbers are from papers: AutoVerus (`peer-reviewed`) and the CryptoProver, Vero, LHL, and MIT papers (`preprint`) ([[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-leanified-hoare-logic]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- The largest claims are vendor posts: Axiom, Harmonic, Galois, Math Inc, Meta, DeepMind's blog, and AWS Project C2. Nobody outside the vendor can check most of them yet (`vendor-claim`) ([[axiom-openssl-formally-verified]], [[harmonic-aristotle-expands-rust]], [[aws-project-c2-new-aws-technique-spots-rare]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]).
- Several limits are stated in the papers: no human-only baseline for liblzma (1,595 agent sessions over 70 days) ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]); prompts tuned on one crate for CryptoProver ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]); results on small programs in a toy language for LHL ([[arxiv-leanified-hoare-logic]]).
- AWS Project C2 says "proof" with no Lean version, property, or assumptions. Treat it as unscoped ([[aws-project-c2-new-aws-technique-spots-rare]]).
- No source gives a head-to-head comparison of human and agent proof effort on the same code. CryptoProver compares to the developers' report: 196 agent proof functions against 235 human ones, but the developers' five-month figure is not comparable with 11.4 elapsed agent hours ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]).

## Tools and standards

- Agent systems: [[code-proof]], [[alphaproof-code]], [[aristotle]], [[lean-openssl]].
- Proof tools: [[lean]], [[rocq]], [[verus]], [[aeneas]], [[fstar-and-hacl-star]] (F* promotes a "Proof Copilot" agent plug-in ([[fstar-lang-f]])).
- Organizations: [[anthropic]], [[google-deepmind]], [[meta]], [[microsoft]], [[aws]], [[axiom-math]], [[harmonic]], [[math-inc]], [[galois]], [[genproof]], [[lean-fro]], [[darpa]].
- The Lean FRO roadmap plans `lean-beam` for how agents talk to Lean, plus `grind` and `bv_decide` improvements. These are plans ([[lean-fro-year-4-part-1-roadmap]]).

## Related concepts

- [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[program-logics]].
- [[ai-vulnerability-discovery]]: AI bug finding without proof. Anthropic's logic-bug study finds that the hard step is forming the invariant ([[anthropic-finding-logic-bugs-without-general-purpose-bug]]).
- [[rust-verification]], [[verified-cryptography]], [[protocol-verification]].
- [[coding-agent-security]]: proof agents are coding agents and need the same sandboxing.

## Contradictions / open questions

- **How strongly to word the result.** DeepMind's blog says AI proved code "runs correctly without flaws". The paper lists assumptions, a trusted base, and uncovered cases (both 2026-11-10) ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- **"First" claims overlap.** DeepMind claims the first verification of the implementation of a widely used crypto protocol "by any method" (2026-11-10). Axiom claims the first formal proof for the OpenSSL TLS 1.3 client (2026-12-16). BAIF says DeepMind and BAIF cover mostly different protocols and that DeepMind builds on BAIF's Dalek and SPQR results (2026-11-10). Nobody outside the vendors has checked the "first" claims ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[axiom-openssl-formally-verified]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]).
- **Are the OSS-Verify proofs strong?** See [[specification-gap]]: Anthropic (2026-10-22) against GenProof (2026-11-02) ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[genproof-proofs-cheap-now-specs-next]]).
- **Source or binary first.** Math Inc says abstractions help agents and binary-first proofs push work into the specification (opinion, no measurement). Anthropic, DeepMind, and MIT report working binary-level proofs ([[math-inc-abstraction-considered-helpful]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- **Proof effort claims differ in kind.** Galois's "20 hours" covers the final AI run, not the project ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]). MIT's 102 days include building the framework ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). The numbers do not compare directly.
- **Lean version gaps.** Most 2026 AI-proof results do not name the Lean version or checker. See [[proof-trust-base]].
- **Is generated proof maintainable?** MIT reports 26 xv6 version bumps at a median of 35 minutes of agent time, and a model fix that took 10.9 hours ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). No other source reports maintenance data.
- **Lean usage figures.** The June 2026 talk reports 250,000+ installs and 9,000+ repositories. The April 2026 slides report 242,000+ and 8,000+ ([[lean-theorem-proving-industry-lean]], [[lean-scalable-software-verification-lean-4]]). Both are Lean FRO reports. The change is growth, not a conflict.

## Appears in

[[anthropic-llms-making-formal-software-verification-feasible-much]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[arxiv-leanified-hoare-logic]], [[meta-code-proof-everybody]], [[meta-facebookresearch-code-proof]], [[meta-facebookresearch-proofcert]], [[meta-facebookresearch-leanified-hoare-logic]], [[axiom-openssl-formally-verified]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[harmonic-aristotle-expands-rust]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[math-inc-brings-ai-driven-formal-verification]], [[math-inc-abstraction-considered-helpful]], [[genproof-proofs-cheap-now-specs-next]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], [[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-kani-model-checker-rust]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[arxiv-much-can-you-trust-lean-4-hardware]], [[aws-amazon-investing-lean-focused-research-organization]], [[aws-project-c2-new-aws-technique-spots-rare]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]], [[darpa-show-us-proof-formal-methods-can-be]], [[andtruth-blog-ground-truth-what-program-verification]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[fstar-lang-f]], [[lean-4-homepage]], [[lean-comparator]], [[lean-fro]], [[lean-fro-year-4-part-1-roadmap]], [[lean-postmortem-kernel-soundness-bug-14576]], [[lean-scalable-software-verification-lean-4]], [[lean-theorem-proving-industry-lean]], [[lean-validating-lean-proof]], [[lean-when-ai-writes-world-s-software-who]], [[simonsfoundation-trust-verification-lean-s-impact-mathematics]].
