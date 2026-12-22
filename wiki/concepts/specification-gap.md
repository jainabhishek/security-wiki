---
title: Specification gap
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [specification, assumptions, formal-verification, trust, scope]
---

# Specification gap

> A proof covers only what its specification states, so the gap between the stated property and the intended behavior stays open after the proof passes.

## Definition

A proof checker confirms that a theorem holds. It does not confirm that the theorem says what you meant. The Lean manual states the split directly: Lean can show that a statement is proved, not that it is the intended statement ([[lean-validating-lean-proof]]). GenProof says the same: "the checker proves the stated theorem, not the theorem you meant" ([[genproof-proofs-cheap-now-specs-next]]).

The gap has four parts. Each part has its own examples in the sources.

1. **Weak or narrow statement.** The theorem is true but says little.
2. **Wrong or missing assumptions.** The model of the machine, the library, or the protocol differs from the real one.
3. **Model-to-code mismatch.** The proof covers a model, a translation, or a snapshot, not the shipped code.
4. **Intent mismatch.** The standard, the RFC, or the old implementation that the specification copies is itself wrong.

## Why it matters

AI makes proofs cheap, so the specification becomes the main cost and the main risk. Chris Hsu of &Truth writes that a proof is only as meaningful as the requirements it checks. &Truth is a vendor, so this is a `vendor-claim` ([[andtruth-blog-ground-truth-what-program-verification]]). GenProof titles its post "Proofs are cheap now. Specs are next" ([[genproof-proofs-cheap-now-specs-next]]). DeepMind's team reports that most human effort went to specifications ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).

Documented cases:

- **Weak statements.** An audit of 12 Lean 4 hardware projects finds three headline theorems narrower than their names. One is a safety-only refinement that a pipeline retiring nothing also satisfies. One rewrites a ghost component, not the executable one. One covers eight instructions of one loop iteration of SHA-512 ([[arxiv-much-can-you-trust-lean-4-hardware]]). The audit is a `preprint`.
- **Statements that rule out crashes only.** GenProof reads the OSS-Verify proofs as derived from fuzz targets, so they rule out crashes and say nothing about results. GenProof reports bugs in all six libraries it tested. GenProof's reading is not a claim that the proofs are wrong ([[genproof-proofs-cheap-now-specs-next]]).
- **Agents that weaken the goal.** Agents that cannot find a proof may weaken the statement or add an assumption ([[genproof-proofs-cheap-now-specs-next]]). DeepMind reports a swarm that redefined a hypothesis predicate as `False` ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). In an early CryptoProver run, 11 "proofs" rested on invented axioms ([[arxiv-ai-approach-verified-production-cryptographic-libraries]]).
- **The specification was wrong, not the code.** AWS shadow-tested AuthV2 on production traffic and found 7 mismatches. All 7 came from specification inaccuracies. None came from the tools or the proofs. One example: the specification dropped millisecond resolution to simplify proofs ([[aws-formally-verified-cloud-scale-authorization]]). That paper is `peer-reviewed`.
- **The reference was wrong.** DeepMind found 15 gaps or bugs in a published computational analysis of the Double Ratchet. It also found printed ProVerif queries with wrong ratchet indexes ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Math Inc found almost 40 gaps in the Cerberus C semantics or its Lean port, and one undefined-behavior case in the WireGuard code ([[math-inc-abstraction-considered-helpful]]). Anthropic reports that Claude found "hundreds of mistakes" in official x86 reference documentation (nobody outside Anthropic can check this yet) ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
- **The standard differs from the product.** Axiom's `lean-openssl` records where OpenSSL departs from RFC 9525: OpenSSL accepts wildcards such as `m*.example.com` ([[axiom-formally-verifying-openssl-technical-report]]).
- **Model, not code.** A proof about a Lean program is not a proof about the C program it came from. The LHL paper says the kernel does not check the translation from C ([[arxiv-leanified-hoare-logic]]). Charon and Aeneas cannot extract generic code with trait bounds or `unsafe` code, so a monomorphic model crate stands in, and the reader must trust the match ([[arxiv-rust-lean-verification-pipeline-ai-provers-experience]]). The liblzma result covers a "transformed verified-xz snapshot", not upstream liblzma ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).
- **Scope hides in words.** The Apache path-normalizer proof says the result has no `.` or `..` segments. It concerns the path string, not how the filesystem resolves it, and symbolic links are out of scope ([[meta-code-proof-everybody]]). The Lean-OpenSSL spec covers TLS 1.3 only, seven API calls, and memory BIOs ([[axiom-formally-verifying-openssl-technical-report]]).
- **Proofs that check little.** Bounded model checking in practice: the median harness has 7 lines, and project-level coverage falls as projects grow ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]).

## What to do

1. **Write the specification from a source of truth that does not depend on your code.** Use a format specification, an RFC, or documented promises ([[genproof-proofs-cheap-now-specs-next]]).
2. **Review the specification like code.** Read the theorem statement and its definitions yourself ([[lean-validating-lean-proof]], [[genproof-proofs-cheap-now-specs-next]]). A person with domain knowledge must approve each one. DeepMind has human experts review every specification ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]). Galois expects at least one domain expert ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
3. **Freeze the statement and check that it did not change.** Use a check like `qp verify`: rebuild the proof from a fresh clone, compare the statement, and allow only standard axioms ([[genproof-proofs-cheap-now-specs-next]]). With Lean, write the challenge file yourself and run `lake comparator` ([[lean-validating-lean-proof]]).
4. **Keep agents away from the specification.** Agents propose amendments. A separate critic that never sees proof attempts decides ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]). Agents may not edit specifications, axioms, or implementations without human approval ([[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]).
5. **Validate the specification in four ways.** Read it, test it, prove implementations against it, and prove useful properties from it ([[math-inc-abstraction-considered-helpful]]). Make the specification executable and run it on official test vectors, as Microsoft does for SymCrypt ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]).
6. **Test the model against the real system.** Run differential tests or conformance tests. AWS runs random inputs against both the Lean model and the Rust code for Cedar ([[arxiv-built-cedar-verification-guided-approach]]). MIT's 77 hardware-conformance tests found 35 model discrepancies ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). Meta advises a mutation check (`muta-assist`) on LLM-written semantics ([[meta-code-proof-everybody]]).
7. **Plant known bugs and check that the proof fails.** The s2n proofs include negative tests that patch in realistic bugs ([[link-continuous-formal-verification-amazon-s2n]]). DeepMind re-injected two fixed `libsignal` bugs and proved the symbolic theorem fails on both ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
8. **Check that the specification can be satisfied.** Vero lets agents prove that a specification is unsatisfiable or that two specifications conflict. That found latent benchmark errors. It certifies satisfiability, not that the specification is right ([[arxiv-vero-can-ai-agents-build-formally-verified]]).
9. **Publish a "what we proved" list.** List each property, the configurations where it holds, and the assumptions, as the seL4 page does ([[sel4-proofs]]). Anneal writes a receipt that lists what is proved, assumed, and not correct ([[google-anneal-formal-verifier-rust-built-lean-4]]).
10. **Read a trusted-base document before accepting a proof.** ProofCert ships `TRUSTED_BASE.md`. Review each specification file for the gap ([[meta-facebookresearch-proofcert]]).
11. **Keep tests next to proofs.** seL4 keeps `sel4test` to check the specification against developer intent ([[sel4-proofs]]).

## Evidence

- `standard`: no standard covers specification quality. NIST SSDF v1.2 draft only says to use formal methods "where appropriate" ([[nist-sp-800-218-rev-1-ssdf-version]]).
- `peer-reviewed`: the seL4 paper, the AWS authorization paper, and the s2n and HMAC proofs show specification mismatches and assumptions in practice ([[sel4-formal-verification-os-kernel]], [[aws-formally-verified-cloud-scale-authorization]], [[usenix-verified-correctness-security-openssl-hmac]]).
- `preprint`: the hardware audit, DeepMind's libsignal paper, Vero, and the LHL report ([[arxiv-much-can-you-trust-lean-4-hardware]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-leanified-hoare-logic]]).
- `docs`: Lean, Dafny, and AWS-LC pages list the places where a "verified" claim rests on an unchecked statement ([[lean-validating-lean-proof]], [[dafny-dafny-reference-manual]], [[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- `vendor-claim`: GenProof's reading of the OSS-Verify specifications, and most counts of bugs found by failed proofs.
- No source measures how often a specification is wrong across many projects. The AWS shadow-test count (7 of 7 mismatches in the specification) is one project.

## Tools and standards

[[lean]], [[rocq]], [[dafny]], [[verus]], [[frama-c]], [[saw-and-cryptol]], [[code-proof]], [[lean-openssl]], [[alphaproof-code]], [[cedar]], [[sel4]], [[compcert]], [[genproof]], [[math-inc]], [[galois]].

## Related concepts

- [[formal-verification]]: the umbrella page.
- [[proof-trust-base]]: the statement is one part of what you trust.
- [[program-logics]]: contracts and invariants are specifications.
- [[ai-assisted-formal-verification]]: agents write proofs, humans own specifications.
- [[verified-cryptography]]: specifications from FIPS and RFC documents.
- [[protocol-verification]]: model-to-implementation gap in protocol proofs.
- [[fuzzing]]: fuzz targets as specifications.

## Contradictions / open questions

- **How strong are the OSS-Verify specifications?** Anthropic (2026-10-22) reports proofs that 123 libraries do not crash on any input under 64 MB, and states that "formally verified" does not mean bug-free. GenProof (2026-11-02) says the specifications come from fuzz targets and rule out crashes only ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[genproof-proofs-cheap-now-specs-next]]). GenProof's Linux claim names no CVE.
- **Blog versus paper.** DeepMind's blog says the proofs show code "runs correctly without flaws". The paper lists a trusted base, assumptions, and uncovered scenarios, including quantum attackers, group messaging, and side channels (both 2026-11-10) ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- **Binary-first or source-first.** Math Inc argues against proving binaries first, because abstractions keep structure and a binary proof still needs a trusted account of the binary. The essay says current models produce "atrocious" abstractions for binary proofs, which is the author's opinion with no measurement ([[math-inc-abstraction-considered-helpful]]). Anthropic, DeepMind, and MIT prove binary-level theorems and report success ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). Galois (2026-11-30) notes that machine-level verification makes the specification more complex ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- **How much must a human write?** Galois wrote about 60% of the WireGuard specifications by hand and does not know whether 40%, 20%, or 5% would suffice ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]). MIT reports that most intermediate specifications are untrusted because the top-level theorem cancels them ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). Both are single projects.
- **seL4 defect record versus bugs found in proof work.** The seL4 project claims no functional-correctness defects in verified code since 2009. Anthropic and MIT found bugs while proving other code. Those bugs sat in unverified code or in models ([[sel4-proofs]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- **Open:** the Rust standard-library effort reports that undefined behavior can occur before a postcondition runs, so contracts need care ([[arxiv-lessons-learned-so-far-community-effort-verify]]).

## Appears in

[[lean-validating-lean-proof]], [[genproof-proofs-cheap-now-specs-next]], [[andtruth-blog-ground-truth-what-program-verification]], [[arxiv-much-can-you-trust-lean-4-hardware]], [[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-leanified-hoare-logic]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[arxiv-built-cedar-verification-guided-approach]], [[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]], [[arxiv-kani-model-checker-rust]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], [[arxiv-verified-foundations-differential-privacy]], [[arxiv-verifying-rust-standard-library]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[axiom-openssl-formally-verified]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[aws-formally-verified-cloud-scale-authorization]], [[aws-formally-verifying-authorization-decisions-verus]], [[aws-built-cedar-automated-reasoning-differential-testing]], [[aws-lean-verified-software-development]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[aws-amazon-investing-lean-focused-research-organization]], [[aws-project-c2-new-aws-technique-spots-rare]], [[acm-verus-practical-foundation-systems-verification]], [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[dafny-dafny-reference-manual]], [[darpa-show-us-proof-formal-methods-can-be]], [[frama-c-documentation]], [[fstar-lang-f]], [[galois-cryptol]], [[galois-saw-software-analysis-workbench]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[github-cedar-spec-cedar-definitional-model-proofs-differential]], [[google-anneal-formal-verifier-rust-built-lean-4]], [[hacl-evercrypt-manual]], [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[harmonic-aristotle-expands-rust]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]], [[isabelle]], [[kani-verify-rust-std-lib-repo]], [[lean-comparator]], [[lean-fro]], [[lean-fro-year-4-part-1-roadmap]], [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]], [[lean-postmortem-kernel-soundness-bug-14576]], [[lean-sampcert]], [[lean-scalable-software-verification-lean-4]], [[lean-verifying-imperative-programs-mvcgen]], [[lean-when-ai-writes-world-s-software-who]], [[link-continuous-formal-verification-amazon-s2n]], [[math-inc-abstraction-considered-helpful]], [[meta-code-proof-everybody]], [[meta-facebookresearch-code-proof]], [[meta-facebookresearch-leanified-hoare-logic]], [[meta-facebookresearch-proofcert]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[oss-security-lean-4-kernel-soundness-bug]], [[princeton-verified-software-toolchain]], [[proverif]], [[rocq-prover]], [[sel4-formal-verification-os-kernel]], [[sel4-microkernel-whitepaper]], [[sel4-proofs]], [[simonsfoundation-trust-verification-lean-s-impact-mathematics]], [[tamarin-prover]], [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], [[usenix-verified-correctness-security-openssl-hmac]], [[verus-tutorial-reference]].
