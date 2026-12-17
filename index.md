# Index

The content catalog for this wiki. Read this first to find pages, then drill
in. During the first build, this file is also the **page plan**: source pages
link only to the concept and entity slugs listed here. A slug in this list may
not have its page yet.

## Overview

- [[overview]] — how to secure a codebase in 2026: the thesis and a map of the wiki

## Concepts

### Secure development lifecycle

- [[secure-development-lifecycle]] — SSDF, Microsoft SDL, OWASP SAMM: the practices a team runs from design to release
- [[secure-by-design]] — vendor-side defaults that remove classes of bugs (CISA Secure by Design, Google's safe coding)
- [[threat-modeling]] — finding what can go wrong before building: methods and when to run them
- [[secure-coding]] — coding rules for common weakness classes (OWASP Top 10, ASVS, CWE Top 25, cheat sheets)
- [[secure-code-review]] — human and AI review for security: what to check and how to gate merges
- [[static-analysis]] — SAST and code scanning (CodeQL, Semgrep-style rules, Pysa, Infer, Zoncolan)
- [[fuzzing]] — coverage-guided and grammar fuzzing, OSS-Fuzz, and how AI changes fuzzing
- [[memory-safety]] — memory-safe languages, the Rust migration evidence, and roadmaps
- [[vulnerability-management]] — CVE, CVSS, EPSS, KEV, and how to rank fixes

### Supply chain, build, and secrets

- [[software-supply-chain-security]] — threats to code you depend on and to your build, and the frameworks that answer them
- [[dependency-management]] — lockfiles, pinning, update cooldowns, dependency firewalls, and vetting new packages
- [[sbom]] — software bills of materials: formats (SPDX, CycloneDX), minimum elements, and use
- [[signing-and-provenance]] — SLSA levels, Sigstore signing, build provenance, and artifact attestations
- [[ci-cd-security]] — hardening CI/CD: workflow permissions, pinned actions, `pull_request_target`, runner isolation
- [[secrets-management]] — keeping secrets out of code: scanning, push protection, short-lived credentials, OIDC
- [[repository-access-control]] — branch rules, required reviews, least privilege, and immutable releases
- [[package-registry-security]] — npm and PyPI trusted publishing, staged publishing, and registry-level attacks

### AI agents that work on code

- [[coding-agent-security]] — the umbrella page: risks and controls for agents such as Claude Code, Codex, and Gemini CLI
- [[agent-sandboxing]] — filesystem and network isolation for agents, egress control, and container designs
- [[agent-permissions-and-approvals]] — approval prompts, auto modes, action classifiers, and approval fatigue
- [[agent-identity-and-credentials]] — what identity and keys an agent holds, and how to scope them
- [[agent-configuration-attacks]] — attacks through agent config and instruction files (settings files, rules files, `CLAUDE.md`, trusted folders)
- [[mcp-security]] — Model Context Protocol servers and connectors: tool poisoning, over-broad scopes, exposed servers
- [[prompt-injection]] — instructions planted in content an AI reads: attacks, benchmarks, and why no defense is complete
- [[prompt-injection-defenses]] — design patterns that limit damage: Rule of Two, CaMeL, FIDES, spotlighting, classifiers
- [[llm-application-security]] — risks in AI features a team ships (OWASP LLM Top 10, agentic Top 10)
- [[ai-red-teaming]] — testing AI systems and agents for failures, and failure-mode taxonomies
- [[agent-monitoring-and-audit-logging]] — recording and reviewing what agents do: action logs, monitors, and alerts

### AI-written code

- [[ai-generated-code-risks]] — insecure patterns in AI-written code and how to catch them
- [[package-hallucination]] — invented package names ("slopsquatting"): rates, attacks, and defenses

### Finding and fixing bugs with AI

- [[ai-vulnerability-discovery]] — AI systems that find bugs (Big Sleep, Codex Security, Claude, DARPA AIxCC systems)
- [[ai-patching]] — AI-written fixes: how they are generated, validated, and where they fail
- [[ai-security-benchmarks]] — benchmarks for AI cyber ability and safety (CyberSecEval, CyberGym, SEC-bench, AgentDojo)
- [[ai-cyber-capability-and-misuse]] — frontier models' offensive cyber ability, system-card ratings, and threat-actor reports

### Proving code correct

- [[formal-verification]] — the umbrella page: what a proof of code guarantees and what it costs
- [[ai-assisted-formal-verification]] — AI agents that write proofs of real code (Axiom, Meta, DeepMind, Anthropic and Theorem, MIT)
- [[proof-trust-base]] — what you must trust in a proof: kernels, checkers, axioms, the compiler, and the 2026 Lean kernel bug
- [[specification-gap]] — a proof covers only what its specification states: the gap between proved and intended
- [[program-logics]] — Hoare logic and separation logic: the reasoning rules behind most proofs of code
- [[rust-verification]] — tools for proving Rust code: Verus, Kani, Aeneas, Anneal, and the std-library challenge
- [[verified-cryptography]] — proved crypto code in production: HACL*, SymCrypt, libcrux, CryptoProver
- [[protocol-verification]] — proving protocol designs against an attacker: Tamarin, ProVerif, TLS 1.3, Signal

### Disclosure and response

- [[coordinated-vulnerability-disclosure]] — reporting and fixing bugs with maintainers, and the 2026 shift to shorter timelines
- [[incident-response]] — responding to a code or supply-chain compromise, including AI-system incidents

## Entities

### Organizations

- [[anthropic]] · [[openai]] · [[google]] · [[google-deepmind]] · [[project-zero]] · [[meta]] · [[microsoft]] · [[github]] · [[aws]]
- [[nist]] · [[cisa]] · [[ncsc-uk]] · [[enisa]] · [[mitre]] · [[owasp]] · [[openssf]] · [[darpa]] · [[lean-fro]]
- [[axiom-math]] · [[harmonic]] · [[math-inc]] · [[galois]] · [[genproof]]

### Standards and frameworks

- [[nist-ssdf]] — NIST SP 800-218 (v1.1 final; v1.2 draft) and SP 800-218A for AI
- [[owasp-top-10]] — OWASP Top 10:2025
- [[owasp-asvs]] — OWASP Application Security Verification Standard 5.0
- [[owasp-llm-top-10]] — OWASP Top 10 for LLM Applications 2026
- [[owasp-agentic-top-10]] — OWASP Top 10 for Agentic Applications 2026
- [[cwe-top-25]] — MITRE CWE Top 25 Most Dangerous Software Weaknesses, 2026
- [[slsa]] — Supply-chain Levels for Software Artifacts v1.2
- [[saif]] — Google's Secure AI Framework
- [[mitre-atlas]] — MITRE ATLAS adversarial AI knowledge base

### Products, tools, and systems

- AI coding agents: [[claude-code]] · [[codex]] · [[gemini-cli]]
- Agent protocols: [[model-context-protocol]]
- Vendor cyber-defense programs: [[daybreak]] (OpenAI) · [[project-glasswing]] (Anthropic)
- AI security systems and benchmarks: [[codex-security]] · [[claude-security]] · [[big-sleep]] · [[codemender]] · [[llamafirewall]] · [[cyberseceval]] · [[agentdojo]]
- Code security tooling: [[codeql]] · [[dependabot]] · [[oss-fuzz]] · [[openssf-scorecard]] · [[sigstore]] · [[osv]]
- Proof tools: [[lean]] · [[rocq]] · [[isabelle]] · [[fstar-and-hacl-star]] · [[dafny]] · [[verus]] · [[kani]] · [[cbmc]] · [[frama-c]] · [[saw-and-cryptol]] · [[tamarin-prover]] · [[proverif]] · [[aeneas]] · [[compcert]]
- Proof projects: [[code-proof]] · [[lean-openssl]] · [[alphaproof-code]] · [[aristotle]] · [[cedar]] · [[sel4]]

## Sources

Source pages live in `wiki/sources/`. `sources-manifest.tsv` lists every
approved source with its ID, slug, priority, and section. This section lists
source pages by section once they exist.

## Synthesis

_None yet._
