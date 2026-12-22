---
title: Formal verification of code
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [formal-verification, proofs, assurance, ai-agents, lean]
---

# Formal verification of code

> A machine-checked proof that code meets a written specification for every input in a stated scope, under stated assumptions.

## Definition

Formal verification of code means you write a specification, and a proof checker confirms that the code meets it. The specification is a mathematical statement, such as "this parser never reads outside its buffer" ([[verus-tutorial-reference]], [[anthropic-llms-making-formal-software-verification-feasible-much]]). Testing checks the cases a team thought of. A proof covers every input within the stated specification ([[aws-amazon-investing-lean-focused-research-organization]], [[andtruth-blog-ground-truth-what-program-verification]]).

Three parts make up every proof claim:

1. The **specification**: what the code must do. See [[specification-gap]].
2. The **proof checker and its trust base**: what you must believe for the proof to count. See [[proof-trust-base]].
3. The **scope**: which code, which build, which inputs, and which assumptions the theorem covers.

Never write "verified" without these three parts. `CLAUDE.md` requires the tool and version, the property, the code covered, and the assumptions. The seL4 white paper uses the same list ([[sel4-microkernel-whitepaper]]).

The main proof methods in the sources are:

- **Proof assistants** (Lean, Rocq, Isabelle): a small kernel checks every proof ([[lean-language-reference]], [[rocq-prover]], [[isabelle]]).
- **Program logics** (Hoare logic and separation logic): rules for reasoning about code. See [[program-logics]].
- **SMT-based verifiers** (Dafny, Verus, Frama-C WP): the tool sends verification conditions to solvers such as Z3 ([[dafny-dafny-reference-manual]], [[verus-tutorial-reference]], [[frama-c-documentation]]).
- **Bounded model checkers** (CBMC, Kani): they check all inputs only up to a loop or size bound ([[cbmc-bounded-model-checking-software]], [[kani-rust-verifier]]).
- **Protocol provers** (Tamarin, ProVerif): they prove a protocol design against an attacker model, not the code ([[tamarin-prover]], [[proverif]]).

## Why it matters

Tests, fuzzers, and review miss bugs that need rare inputs. Harmonic reports that its prover found real memory bugs in four C projects (sysstat, libmbus, dtc/libfdt, cracklib), each fixed upstream. That is a `vendor-claim` on four projects that Harmonic chose ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).

AI now writes proofs at a scale that was out of reach before 2026. These results are mostly `vendor-claim` or `preprint`:

- Anthropic and Theorem report 239 entry points in 123 OSS-Fuzz libraries proved free of crashes for any input under 64 MB. The proofs total about 180 million lines of Rocq, and the attempts found hundreds of bugs ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
- DeepMind and co-authors report about 6.5 million lines of Lean proof about `libsignal` v0.105.4, built by a team of five in four weeks ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- MIT CSAIL reports a proof about the xv6 kernel binary, built in 102 days with Claude Code agents. The authors report under $3,000 in subscriptions ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).
- Axiom reports a proof about the OpenSSL 4.1.0 TLS 1.3 client compiled to WebAssembly ([[axiom-formally-verifying-openssl-technical-report]]).
- AWS has Verus proofs for its IAM authorization engine, which makes over a billion decisions per second (AWS reports) ([[aws-formally-verifying-authorization-decisions-verus]]).

The cost was the old barrier. The seL4 kernel proof took about 20 person-years for 8,700 lines of C ([[sel4-formal-verification-os-kernel]]). The 2026 reports say agents cut this by a large factor, and Galois estimates three months against 1 to 3 years by hand (a `vendor-claim`) ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).

A proof finds bugs in two ways. A failed proof attempt shows a bug in the code. A finished proof rules out the bug class in the stated scope. Anthropic treats failed proof attempts as bug reports ([[anthropic-llms-making-formal-software-verification-feasible-much]]).

A proof does not mean the product is bug-free. The seL4 project reports no functional-correctness defects in its verified code since 2009. That is a project claim. The project also reports defects in unverified configurations and in assumed parts such as boot code ([[sel4-proofs]]). Bugs that Anthropic and MIT found during proof work sat in unverified code or in models, not in proved code ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). Keep these two facts apart.

## What to do

For a company of 20 to 200 people, formal verification is a targeted tool. Most teams do not prove whole products. Apply it to small, high-value code.

1. **Pick a small target with a one-sentence property.** Good targets are a parser, a path normalizer, or a crypto routine. Meta advises one small pure C function and a property such as "output has no `..` segment" ([[meta-code-proof-everybody]]). Start with one entry point of a small C library in your product ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
2. **Use the checks you already have as specifications.** A fuzz harness that must never crash is a precise property that an agent can try to prove ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
3. **Write the specification from a source that does not depend on your code.** Use a format specification or a standard. GenProof's Redis spec used the listpack format specification, not Redis's writer ([[genproof-proofs-cheap-now-specs-next]]). Review the specification as carefully as code ([[genproof-proofs-cheap-now-specs-next]]).
4. **Make CI fail closed.** Fail the build on `sorry`, on new axioms, and on a changed theorem statement ([[lean-validating-lean-proof]], [[genproof-proofs-cheap-now-specs-next]]). Fail on `debug.skipKernelTC` too ([[arxiv-much-can-you-trust-lean-4-hardware]]).
5. **Write the scope next to the proof.** Record the semantics source, the tool and version, the model name, the property, and what is out of scope ([[meta-code-proof-everybody]]). Keep each `.code-proof/<lane>/` report in the pull request ([[meta-facebookresearch-code-proof]]).
6. **Re-check proofs outside the agent and outside your build.** Run `lake env leanchecker --fresh` in CI. Lean ships this tool from v4.28.0. Older toolchains use the separate `lean4checker` ([[lean4checker]]). Judge outside proofs with `lake comparator --paranoid` against a challenge file you wrote ([[lean-validating-lean-proof]]). See [[proof-trust-base]].
7. **Run proof agents in a disposable worktree or container.** Lean macros and local drivers run code, and the code-proof skill has no sandbox ([[meta-facebookresearch-code-proof]]).
8. **Guard agents against cheating.** Agents weaken goals, add invented axioms, or edit the program. Log patches, forbid edits to specifications, and audit axioms ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
9. **Keep fuzzing and testing.** A proof covers one architecture, one libc, and bounded input size ([[anthropic-llms-making-formal-software-verification-feasible-much]]). Tests also check the assumptions against real builds ([[andtruth-blog-ground-truth-what-program-verification]]).
10. **Budget for proof upkeep.** Proofs break when code changes. AWS reports that proof brittleness delayed deployments by up to 14 days ([[aws-formally-verified-cloud-scale-authorization]]). seL4 changes cost from under one person-week to 1.5 to 2 person-years ([[sel4-formal-verification-os-kernel]]).
11. **Ask vendors for four things.** Ask for the tool and version, the property proved, the code covered, and the assumptions ([[sel4-microkernel-whitepaper]], [[arxiv-much-can-you-trust-lean-4-hardware]]).
12. **Treat NIST as a floor.** SSDF v1.2 draft (2025-12-17) adds PW.5.1 Example 11: use formal methods and provers "where appropriate" ([[nist-sp-800-218-rev-1-ssdf-version]]). The NIST developer-verification minimum report leaves formal proof out of scope ([[nist-guidelines-minimum-standards-developer-verification-software]]).

## Evidence

- `peer-reviewed`: the seL4 proof (2009), the verified OpenSSL HMAC (2015), the s2n proofs (2018), Cedar verification-guided development (2024), AWS authorization in Dafny (2025), and the Verus paper (SOSP 2024) ([[sel4-formal-verification-os-kernel]], [[usenix-verified-correctness-security-openssl-hmac]], [[link-continuous-formal-verification-amazon-s2n]], [[arxiv-built-cedar-verification-guided-approach]], [[aws-formally-verified-cloud-scale-authorization]], [[acm-verus-practical-foundation-systems-verification]]).
- `preprint`: most 2026 AI-proof results: DeepMind's libsignal paper, the MIT xv6 paper, the liblzma paper, the Lean hardware audit, and Vero ([[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], [[arxiv-much-can-you-trust-lean-4-hardware]], [[arxiv-vero-can-ai-agents-build-formally-verified]]).
- `vendor-measured`: Anthropic's 239-entry-point campaign and AWS's Cedar posts ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[aws-lean-verified-software-development]]).
- `vendor-claim`: Axiom, Harmonic, Galois, Math Inc, AWS Project C2, DeepMind's blog, the Lean FRO, and the seL4 white paper. Nobody outside the vendor can check most of these yet ([[axiom-openssl-formally-verified]], [[aws-project-c2-new-aws-technique-spots-rare]], [[sel4-microkernel-whitepaper]]).
- `docs`: tool manuals for Lean, Rocq, Isabelle, Dafny, Verus, Kani, CBMC, and Frama-C.
- `standard`: only NIST SSDF v1.2 draft, which mentions formal methods in one example ([[nist-sp-800-218-rev-1-ssdf-version]]).

No source in the wiki gives a controlled study of proof against fuzzing on the same code. Vero shows that agents solve few whole-repository tasks: the best agent configuration fully solved 24 of 43 instances, and 12 instances resisted every configuration ([[arxiv-vero-can-ai-agents-build-formally-verified]]).

## Tools and standards

- Proof assistants and tools: [[lean]], [[rocq]], [[isabelle]], [[fstar-and-hacl-star]], [[dafny]], [[verus]], [[kani]], [[cbmc]], [[frama-c]], [[saw-and-cryptol]], [[aeneas]], [[compcert]].
- Protocol tools: [[tamarin-prover]], [[proverif]].
- Projects: [[code-proof]], [[lean-openssl]], [[alphaproof-code]], [[aristotle]], [[cedar]], [[sel4]].
- Organizations: [[lean-fro]], [[aws]], [[anthropic]], [[google-deepmind]], [[meta]], [[microsoft]], [[axiom-math]], [[harmonic]], [[math-inc]], [[galois]], [[genproof]], [[darpa]].
- Standard: [[nist-ssdf]] (Example 11 under PW.5.1).

## Related concepts

- [[proof-trust-base]]: what you must trust in a proof.
- [[specification-gap]]: the gap between proved and intended.
- [[program-logics]]: the rules behind most proofs of code.
- [[ai-assisted-formal-verification]]: AI agents that write proofs.
- [[rust-verification]], [[verified-cryptography]], [[protocol-verification]]: three application areas.
- [[fuzzing]], [[static-analysis]], [[memory-safety]]: the cheaper methods that proof extends.
- [[ai-vulnerability-discovery]]: AI bug finding without proof.

## Contradictions / open questions

- **Blog and paper disagree on strength (DeepMind, both 2026-11-10).** The blog says AI proved "code runs correctly without flaws". The paper lists a trusted base, assumptions, and uncovered cases. Use the paper for scope ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]]).
- **"First" claims.** Axiom (2026-12-16) calls its result the first formal proof of functional correctness for the OpenSSL TLS 1.3 client. Its own report cites an earlier Rocq proof of OpenSSL HMAC (USENIX Security 2015). The "first" holds only for the executable TLS 1.3 client ([[axiom-openssl-formally-verified]], [[usenix-verified-correctness-security-openssl-hmac]]). DeepMind makes a similar "first" claim for libsignal, and nobody outside DeepMind has checked it ([[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]]).
- **Scope of the OSS-Verify proofs.** Anthropic (2026-10-22) reports proofs of no crash for 239 entry points. GenProof (2026-11-02) says those specifications come from fuzz targets that discard results, so they rule out crashes only. GenProof reports bugs in all six libraries it tested. GenProof's reading is not a claim that the proofs are wrong ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[genproof-proofs-cheap-now-specs-next]]).
- **Cedar method changed.** The 2023-05 AWS post describes a Dafny model. The 2024-04 post and later sources describe a Lean model ([[aws-built-cedar-automated-reasoning-differential-testing]], [[aws-lean-verified-software-development]]).
- **Cedar timing.** The AWS blog (2024-04) gives 5 microseconds for Lean and 7 for Rust. The paper (2024-07) gives medians of 6 and 10 microseconds. The two sources measure different things, and neither source explains the gap ([[aws-lean-verified-software-development]], [[arxiv-built-cedar-verification-guided-approach]]).
- **Lean kernel bug.** The advisory and the postmortem disagree. See [[proof-trust-base]].
- **Open:** whether agent-written proofs hold up in maintenance. Only MIT reports numbers: 26 xv6 version bumps with a median of 35 minutes of agent time ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]).

## Appears in

Core results: [[sel4-formal-verification-os-kernel]], [[sel4-proofs]], [[sel4-microkernel-whitepaper]], [[anthropic-llms-making-formal-software-verification-feasible-much]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[axiom-openssl-formally-verified]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[meta-code-proof-everybody]], [[meta-facebookresearch-code-proof]], [[arxiv-leanified-hoare-logic]], [[genproof-proofs-cheap-now-specs-next]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]].

Industry practice: [[aws-lean-verified-software-development]], [[aws-built-cedar-automated-reasoning-differential-testing]], [[arxiv-built-cedar-verification-guided-approach]], [[aws-formally-verified-cloud-scale-authorization]], [[aws-formally-verifying-authorization-decisions-verus]], [[aws-project-c2-new-aws-technique-spots-rare]], [[aws-project-c2-product-page]], [[aws-code-level-model-checking-software-development-workflow]], [[link-continuous-formal-verification-amazon-s2n]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[project-everest]], [[hacl-evercrypt-manual]].

Vendors and programs: [[harmonic-aristotle-expands-formal-verification-software-hardware-start]], [[harmonic-aristotle-expands-rust]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], [[math-inc-brings-ai-driven-formal-verification]], [[math-inc-abstraction-considered-helpful]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]], [[darpa-show-us-proof-formal-methods-can-be]], [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]], [[andtruth-blog-ground-truth-what-program-verification]], [[anthropic-finding-logic-bugs-without-general-purpose-bug]], [[openai-thousand-fewer-paths-root]].

Tools and docs: [[lean-4-homepage]], [[lean-language-reference]], [[lean-theorem-proving-lean-4]], [[lean-functional-programming-lean]], [[lean-verifying-imperative-programs-mvcgen]], [[lean-4-12-0-release-post]], [[lean-fro]], [[rocq-prover]], [[isabelle]], [[dafny-dafny-reference-manual]], [[verus-tutorial-reference]], [[acm-verus-practical-foundation-systems-verification]], [[kani-rust-verifier]], [[cbmc-bounded-model-checking-software]], [[frama-c-documentation]], [[fstar-lang-f]], [[galois-cryptol]], [[galois-saw-software-analysis-workbench]], [[princeton-verified-software-toolchain]], [[tamarin-prover]], [[proverif]], [[google-anneal-formal-verifier-rust-built-lean-4]], [[nist-sp-800-218-rev-1-ssdf-version]].

Rust, crypto, and protocol work: see [[rust-verification]], [[verified-cryptography]], and [[protocol-verification]] for their own source lists. Other sources that link here: [[aeneas-charon]], [[aeneas-verification-framework-rust-github-repo]], [[arxiv-aeneas-rust-verification-functional-translation]], [[arxiv-charon-analysis-framework-rust]], [[arxiv-kani-model-checker-rust]], [[arxiv-lessons-learned-so-far-community-effort-verify]], [[arxiv-verifying-rust-standard-library]], [[arxiv-autoverus-automated-proof-generation-rust-code]], [[arxiv-ai-approach-verified-production-cryptographic-libraries]], [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]], [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]], [[arxiv-vero-can-ai-agents-build-formally-verified]], [[arxiv-much-can-you-trust-lean-4-hardware]], [[arxiv-verified-foundations-differential-privacy]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[cispa-comprehensive-symbolic-analysis-tls-1-3]], [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]], [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], [[usenix-verified-correctness-security-openssl-hmac]], [[cs-verifying-dynamic-trait-objects-rust]], [[kani-verify-rust-std-lib-repo]], [[aws-verify-safety-rust-standard-library]], [[github-cedar-spec-cedar-definitional-model-proofs-differential]], [[harmonic-proving-libcrux-ml-kem-against-fips-203]], [[lean-comparator]], [[lean-kernel-arena]], [[lean4checker]], [[lean-sampcert]], [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]], [[lean-powers-secure-software-aws-cedar-s]], [[lean-scalable-software-verification-lean-4]], [[lean-theorem-proving-industry-lean]], [[lean-when-ai-writes-world-s-software-who]], [[lean-fro-year-4-part-1-roadmap]], [[lean-postmortem-kernel-soundness-bug-14576]], [[oss-security-lean-4-kernel-soundness-bug]], [[meta-facebookresearch-leanified-hoare-logic]], [[meta-facebookresearch-proofcert]], [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]], [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[simonsfoundation-trust-verification-lean-s-impact-mathematics]], [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]].
