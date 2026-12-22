# Index

The content catalog for this wiki. Read this first to find pages, then drill
in. During the first build, this file is also the **page plan**: source pages
link only to the concept and entity slugs listed here. Five entity slugs
(`isabelle`, `lean-fro`, `mitre-atlas`, `proverif`, `tamarin-prover`) are
source pages, not entity pages, because a source page already used the slug.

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
- [[nist]] · [[cisa]] · [[ncsc-uk]] · [[enisa]] · [[mitre]] · [[owasp]] · [[openssf]] · [[darpa]] · [[lean-fro]] (source page)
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
- [[mitre-atlas]] — MITRE ATLAS adversarial AI knowledge base (source page)

### Products, tools, and systems

- AI coding agents: [[claude-code]] · [[codex]] · [[gemini-cli]]
- Agent protocols: [[model-context-protocol]]
- Vendor cyber-defense programs: [[daybreak]] (OpenAI) · [[project-glasswing]] (Anthropic)
- AI security systems and benchmarks: [[codex-security]] · [[claude-security]] · [[big-sleep]] · [[codemender]] · [[llamafirewall]] · [[cyberseceval]] · [[agentdojo]]
- Code security tooling: [[codeql]] · [[dependabot]] · [[oss-fuzz]] · [[openssf-scorecard]] · [[sigstore]] · [[osv]]
- Proof tools: [[lean]] · [[rocq]] · [[isabelle]] (source page) · [[fstar-and-hacl-star]] · [[dafny]] · [[verus]] · [[kani]] · [[cbmc]] · [[frama-c]] · [[saw-and-cryptol]] · [[tamarin-prover]] (source page) · [[proverif]] (source page) · [[aeneas]] · [[compcert]]
- Proof projects: [[code-proof]] · [[lean-openssl]] · [[alphaproof-code]] · [[aristotle]] · [[cedar]] · [[sel4]]

## Sources

Source pages live in `wiki/sources/`, one per captured source. `sources-manifest.tsv`
lists every approved source with its ID, slug, priority, and section. Sources
that were approved but not captured are listed in [[overview]] under "Known gaps".

### 1. Secure development lifecycle and secure coding

- [[mitre-2026-cwe-top-25-most-dangerous-software]] — 2026 CWE Top 25 Most Dangerous Software Weaknesses (MITRE (CWE), 2026-12) · `standard`
- [[microsoft-securing-future-july-2026-progress-report-microsoft]] — Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative (Microsoft Security Blog, 2026-07-10) · `vendor-claim`
- [[microsoft-sdl-evolving-security-practices-ai-powered]] — Microsoft SDL: Evolving security practices for an AI-powered world (Microsoft Security Blog, 2026-02-03) · `vendor-claim`
- [[nist-sp-800-218-rev-1-ssdf-version]] — SP 800-218 Rev. 1 (ipd), SSDF Version 1.2: Recommendations for Mitigating the Risk of Software Vulnerabilities (NIST, 2025-12) · `standard`
- [[owasp-top-10-2025]] — OWASP Top 10:2025 (OWASP, 2025-11) · `standard`
- [[owasp-application-security-verification-standard-5-0]] — OWASP Application Security Verification Standard (ASVS) 5.0.0 (OWASP, 2025-05-30) · `standard`
- [[gov-software-security-code-practice]] — Software Security Code of Practice (UK DSIT / NCSC, 2025-05 (page updated 2026-01-15)) · `standard`
- [[cisa-product-security-bad-practices]] — Product Security Bad Practices (Version 2) (CISA, 2025-01) · `standard`
- [[nist-sp-800-218a-secure-software-development-practices]] — SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile (NIST, 2024-07) · `standard`
- [[google-secure-design-google]] — Secure by Design at Google (Google Research (Christoph Kern), 2024) · `vendor-claim`
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] — Secure-by-Design: Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software (CISA, 2023-10 (updated guide, 2025)) · `standard`
- [[openssf-concise-guide-developing-more-secure-software]] — Concise Guide for Developing More Secure Software (OpenSSF Best Practices WG, 2023-06-14 (updated in place)) · `community-guide`
- [[anthropic-code-review]] — Code Review (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[mitre-2026-cwe-top-25-key-insights]] — 2026 CWE Top 25 Key Insights (MITRE) (MITRE (CWE), 2026-12) · `standard`
- [[engineering-catching-bugs-before-they-land-jittesting-s]] — Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale (Engineering at Meta, 2026-10-29) · `vendor-claim`
- [[anthropic-claude-reduce-attack-surface-code]] — Using Claude to reduce the attack surface of code (Anthropic Frontier Red Team, 2026-10-20) · `vendor-measured`
- [[google-evolving-role-red-team-era-agentic-security]] — The Evolving Role of the Red Team in the Era of Agentic Security (Google (Security Blog; Daniel Fabian), 2026-08-13) · `vendor-claim`
- [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]] — Evolving Windows vulnerability management to meet the speed of AI-powered discovery (Windows Experience Blog (Pavan Davuluri), 2026-07-09) · `vendor-claim`
- [[anthropic-mapping-ai-enabled-cyber-threats]] — Mapping AI-enabled cyber threats (LLM ATT&CK Navigator) (Anthropic, 2026-06-03) · `vendor-measured`
- [[engineering-patch-me-if-you-can-ai-codemods]] — Patch Me If You Can: AI Codemods for Secure-by-Default Android Apps (Engineering at Meta, 2026-03-13) · `vendor-claim`
- [[openssf-secure-oss-project-guide-openssf-baseline-badge]] — Secure Your OSS Project: A Guide to the OpenSSF Baseline Badge (OpenSSF, 2026-02-25) · `community-guide`
- [[anthropic-claude-code-security-review]] — claude-code-security-review (GitHub Action) (Anthropic (github.com/anthropics), 2026-02-11 (last push)) · `docs`
- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]] — How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks (Engineering at Meta, 2025-12-15) · `vendor-claim`
- [[cisa-secure-software-development-attestation-form]] — Secure Software Development Attestation Form (CISA) (CISA, 2024-05) · `standard`
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]] — Evolving Microsoft Security Development Lifecycle (SDL): How continuous SDL can help you build more secure software (Microsoft Security Blog, 2024-03-07) · `vendor-claim`
- [[ncsc-guidelines-secure-ai-system-development]] — Guidelines for secure AI system development (UK NCSC (with CISA, 21 agencies), 2023-11-27) · `standard`
- [[engineering-zoncolan-static-analysis-prevent-security-issues]] — Zoncolan: Using static analysis to prevent security issues (Engineering at Meta, 2019-08-15 (updated 2025-01-28)) · `vendor-claim`
- [[github-rulesets]] — About rulesets (GitHub Docs) (GitHub Docs, living) · `docs`
- [[owasp-secure-code-review-cheat-sheet]] — Secure Code Review Cheat Sheet (OWASP) (OWASP Cheat Sheet Series, living) · `community-guide`
- [[owasp-samm]] — OWASP SAMM (Software Assurance Maturity Model) (OWASP, living) · `standard`
- [[anthropic-authentication]] — Authentication (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[openai-preparing-next-security-sprint-harden-openai]] — Preparing our next security sprint to harden OpenAI (OpenAI, 2026-11-02) · `vendor-claim`
- [[anthropic-automated-security-reviews-claude-code]] — Automated security reviews in Claude Code (support article) (Anthropic (support.claude.com), 2026-10-30) · `docs`
- [[nist-secure-software-development-framework]] — Secure Software Development Framework (SSDF) project and publications list (NIST, n/a (page updated 2026-10-06)) · `standard`
- [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]] — Making frontier cybersecurity capabilities available to defenders (Anthropic, 2026-02-20) · `vendor-claim`
- [[engineering-llms-key-mutation-testing-better-compliance]] — LLMs Are the Key to Mutation Testing and Better Compliance (Engineering at Meta, 2025-09-30) · `vendor-measured`
- [[anthropic-automate-security-reviews-claude-code]] — Automate security reviews with Claude Code (Anthropic (claude.com), 2025-08-06) · `vendor-claim`
- [[engineering-protecting-user-data-through-source-code-analysis]] — Protecting user data through source code analysis at scale (Engineering at Meta, 2025-02-18) · `vendor-claim`
- [[mitre-capec-common-attack-pattern-enumeration-classification]] — CAPEC, Common Attack Pattern Enumeration and Classification (MITRE, 2023-07 (last reviewed, per page)) · `standard`
- [[nist-sp-800-204-security-strategies-microservices-based]] — SP 800-204, Security Strategies for Microservices-based Application Systems (NIST, 2019-08) · `standard`
- [[owasp-threat-modeling-cheat-sheet]] — Threat Modeling Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`

### 2. Memory safety and fuzzing

- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]] — Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines (Google Project Zero (Samuel Gross), 2026-10-27) · `vendor-measured`
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]] — From Finding to Fixing: Reducing maintainer burden with automated patches (Google (Security Blog), 2026-07-29) · `vendor-claim`
- [[google-rust-android-move-fast-fix-things]] — Rust in Android: move fast and fix things (Google (Security Blog), 2025-11-13) · `vendor-measured`
- [[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]] — Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development (CISA (with NSA), 2025-06) · `standard`
- [[google-secure-design-google-s-perspective-memory-safety]] — Secure by Design: Google's Perspective on Memory Safety (Google Research (Alex Rebert, Christoph Kern), 2024) · `vendor-measured`
- [[google-bringing-rust-pixel-baseband]] — Bringing Rust to the Pixel Baseband (Google (Android Security), 2026-04-10) · `vendor-claim`
- [[project-zero-effectiveness-mutational-grammar-fuzzing]] — On the Effectiveness of Mutational Grammar Fuzzing (Google Project Zero (Ivan Fratric), 2026-03-05) · `vendor-measured`
- [[engineering-rust-scale-added-layer-security-whatsapp]] — Rust at Scale: An Added Layer of Security for WhatsApp (Engineering at Meta, 2026-01-27) · `vendor-claim`
- [[cisa-case-memory-safe-roadmaps]] — The Case for Memory Safe Roadmaps (CISA (with NSA, FBI, partners), 2023-12-06) · `standard`
- [[google-ai-patches]] — AI patches (beta) — OSS-Fuzz (OSS-Fuzz (Google), undated) · `docs`

### 3. Software supply chain, CI/CD, and secrets

- [[github-workflow-dependency-lockfiles]] — Workflow dependency lockfiles (GitHub Docs, living (GA 2026-10-28)) · `docs`
- [[github-disrupting-supply-chain-attacks-npm-github-actions]] — Disrupting supply chain attacks on npm and GitHub Actions (GitHub Blog, 2026-07-28) · `docs`
- [[cisa-2026-minimum-elements-software-bill-materials]] — 2026 Minimum Elements for a Software Bill of Materials (SBOM) (CISA and partners, 2026-07) · `standard`
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]] — GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access (Google Threat Intelligence Group, 2026-05-11) · `vendor-claim`
- [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]] — Incident Report: LiteLLM/Telnyx supply-chain attacks, with guidance (PyPI Blog, 2026-04-02) · `advisory`
- [[github-what-s-coming-github-actions-2026-security]] — What's coming to our GitHub Actions 2026 security roadmap (GitHub Blog, 2026-03-26) · `vendor-claim`
- [[github-trivy-ecosystem-supply-chain-temporarily-compromised]] — Trivy ecosystem supply chain temporarily compromised (GHSA-69fq-xp46-6x23, CVE-2026-33634) (Aqua Security (GitHub Security Advisory), 2026-03) · `advisory`
- [[github-strengthening-supply-chain-security-preparing-next-malware]] — Strengthening supply chain security: Preparing for the next malware campaign (GitHub Blog, 2025-12-23) · `vendor-claim`
- [[cyclonedx-specification]] — CycloneDX specification (v1.7, ECMA-424 2nd edition) (OWASP CycloneDX / Ecma TC54, 2025-12 (Ecma edition); v1.7.2 tagged 2026-09-17) · `standard`
- [[slsa-specification-v1-2]] — SLSA specification v1.2 (OpenSSF (SLSA), 2025-11-24) · `standard`
- [[slsa-announcing-slsa-v1-2]] — Announcing SLSA v1.2 (SLSA community (slsa.dev), 2025-11-24) · `standard`
- [[google-introducing-oss-rebuild-open-source-rebuilt-last]] — Introducing OSS Rebuild: Open Source, Rebuilt to Last (Google (Open Source Security Team), 2025-07-21) · `vendor-claim`
- [[openssf-concise-guide-evaluating-open-source-software]] — Concise Guide for Evaluating Open Source Software (OpenSSF Best Practices WG, 2025-03-28) · `community-guide`
- [[spdx-specification-v3-0-1]] — SPDX Specification v3.0.1 (Linux Foundation (SPDX), 2024-12-17) · `standard`
- [[github-keeping-github-actions-workflows-secure-part-2]] — Keeping your GitHub Actions and workflows secure Part 2: Untrusted input (GitHub Security Lab, 2021-08-04) · `vendor-measured`
- [[github-keeping-github-actions-workflows-secure-part-1]] — Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests (GitHub Security Lab, 2021-08-03) · `vendor-measured`
- [[owasp-ci-cd-security-cheat-sheet]] — CI/CD Security Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[owasp-secrets-management-cheat-sheet]] — Secrets Management Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[github-secure-use-reference]] — Secure use reference (GitHub Actions) (GitHub Docs, living) · `docs`
- [[github-push-protection]] — Push protection (about) (GitHub Docs, living) · `docs`
- [[npm-cli-v12-0-0-release-notes]] — npm CLI v12.0.0 release notes (npm (GitHub), 2026-07-08) · `docs`
- [[npm-trusted-publishing-npm-packages]] — Trusted publishing for npm packages (npm Docs, living) · `docs`
- [[pypi-trusted-publishers-security-model-considerations]] — Trusted Publishers: security model and considerations (PyPI Docs, living) · `docs`
- [[google-osv-open-source-vulnerabilities]] — OSV - Open Source Vulnerabilities (Introduction to OSV) (OSV (Google open source project, osv.dev), undated) · `docs`
- [[anthropic-claude-code-github-actions]] — Claude Code GitHub Actions (docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[cisa-secure-demand-guide-software-customers-can-drive]] — Secure by Demand Guide: How Software Customers Can Drive a Secure Technology Ecosystem (CISA, 2026-12 (page revised 2026-12-14; first issued earlier)) · `standard`
- [[github-push-protection-beyond-predefined-secret-patterns]] — Push protection beyond predefined secret patterns (GitHub Changelog, 2026-10-28) · `vendor-claim`
- [[github-workflow-execution-protections-github-actions-generally-availab]] — Workflow execution protections in GitHub Actions generally available (GitHub Changelog, 2026-09-17) · `docs`
- [[openssf-what-dependency-firewall]] — What Is a Dependency Firewall? (OpenSSF, 2026-07-28) · `community-guide`
- [[nsa-ai-ml-supply-chain-risks-mitigations]] — Artificial intelligence and machine learning: Supply chain risks and mitigations (ASD (co-sealed by NSA and partners), 2026-03) · `standard`
- [[pypi-token-exfiltration-campaign-github-actions-workflows]] — Token Exfiltration Campaign via GitHub Actions Workflows (PyPI Blog, 2025-09-16) · `advisory`
- [[cncf-software-supply-chain-security-best-practices-v2]] — Software Supply Chain Security Best Practices v2 (CNCF TAG Security, 2024-11 (approx.)) · `community-guide`
- [[openssf-principles-package-repository-security]] — Principles for Package Repository Security (OpenSSF Securing Software Repos WG, 2024-02) · `community-guide`
- [[nist-sp-800-204d-strategies-integration-software-supply]] — SP 800-204D, Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines (NIST, 2024-02) · `standard`
- [[owasp-top-10-ci-cd-security-risks]] — OWASP Top 10 CI/CD Security Risks (OWASP, living (2022 original)) · `community-guide`
- [[docs-open-source-insights-documentation]] — Open Source Insights (deps.dev) documentation (Google, undated (page shows only 2021 copyright)) · `docs`
- [[scorecard-openssf-scorecard]] — OpenSSF Scorecard (OpenSSF, living) · `docs`
- [[github-secure-supply-chain-consumption-framework]] — Secure Supply Chain Consumption Framework (S2C2F) (OpenSSF / Microsoft, living) · `community-guide`
- [[github-dependabot-version-updates]] — Dependabot version updates (GitHub Docs, living) · `docs`
- [[github-artifact-attestations]] — Artifact attestations (GitHub Docs, living) · `docs`
- [[github-immutable-releases]] — Immutable releases (GitHub Docs, living) · `docs`
- [[npm-staged-publishing-npm-packages]] — Staged publishing for npm packages (npm Docs, living) · `docs`
- [[owasp-software-supply-chain-security-cheat-sheet]] — Software Supply Chain Security Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[openai-codex-security-github-action-readme]] — Codex Security GitHub Action README (OpenAI (GitHub), undated (live repo)) · `docs`
- [[openai-codex-github-action]] — Codex GitHub Action (OpenAI Developers, undated (live docs)) · `docs`
- [[nist-sp-800-161-rev-1-cybersecurity-supply]] — SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management Practices (NIST, 2022-05) · `standard`
- [[nist-sp-800-204c-implementation-devsecops-microservices-based]] — SP 800-204C, Implementation of DevSecOps for a Microservices-based Application with Service Mesh (NIST, 2022-03) · `standard`
- [[owasp-npm-security-cheat-sheet]] — NPM Security Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[owasp-vulnerable-dependency-management-cheat-sheet]] — Vulnerable Dependency Management Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`

### 4. Coding-agent and MCP security

- [[anthropic-security]] — Security (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-bash-sandboxing-overview]] — Bash sandboxing overview (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-configure-permissions]] — Configure permissions (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]] — GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold (Google Threat Intelligence Group and Mandiant, 2026-11-16) · `vendor-claim`
- [[openai-mcp-servers]] — MCP servers (API guide) (OpenAI API docs, undated (page mentions a 2026-09-01 update)) · `docs`
- [[microsoft-securing-ai-agents-when-ai-tools-move]] — Securing AI agents: When AI tools move from reading to acting (Microsoft Security Blog (Defender Experts), 2026-06-30) · `vendor-claim`
- [[microsoft-state-mcp-security-2026]] — The state of MCP security in 2026 (Microsoft Security Community Blog, 2026-06-26 (updated 2026-06-30)) · `vendor-claim`
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] — Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us (Microsoft AI Red Team (Security Blog), 2026-06-04) · `vendor-claim`
- [[anthropic-contain-claude-across-products]] — How we contain Claude across products (Anthropic Engineering, 2026-05-25) · `vendor-measured`
- [[openai-auto-review-agent-actions-without-synchronous-human]] — Auto-review of agent actions without synchronous human oversight (OpenAI, 2026-04-30) · `vendor-measured`
- [[google-update-gemini-cli-run-gemini-cli-trust]] — Update to Gemini CLI and run-gemini-cli Trust Model (GHSA-wpqr-6v78-jr5g) (Google (run-gemini-cli GitHub advisory), 2026-04-24) · `advisory`
- [[cisa-careful-adoption-agentic-ai-services]] — Careful Adoption of Agentic AI Services (joint guidance: CISA, NSA, ASD ACSC, and partners) (CISA, 2026-04) · `standard`
- [[owasp-practical-guide-secure-mcp-server-development]] — A Practical Guide for Secure MCP Server Development (OWASP GenAI Security Project, 2026-02-17) · `community-guide`
- [[owasp-top-10-agentic-applications-2026]] — OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10) (OWASP GenAI Security Project, 2025-12-09) · `standard`
- [[google-architecting-security-agentic-capabilities-chrome]] — Architecting Security for Agentic Capabilities in Chrome (Google (Chrome Security Team), 2025-12-08) · `vendor-claim`
- [[google-re-securing-ai-frontier]] — How we're securing the AI frontier (Google, 2025-10-06) · `vendor-claim`
- [[owasp-ai-agent-security-cheat-sheet]] — AI Agent Security Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[owasp-mcp-security-cheat-sheet]] — MCP Security Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[openai-agent-approvals-security]] — Agent approvals & security (Codex docs) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-sandbox]] — Sandbox (Codex concepts) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-auto-review]] — Auto-review (Codex concepts) (OpenAI Developers, undated (live docs)) · `docs`
- [[anthropic-choose-permission-mode]] — Choose a permission mode (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-configure-auto-mode]] — Configure auto mode (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-hooks-reference]] — Hooks reference (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-connect-claude-code-tools-mcp]] — Connect Claude Code to tools via MCP (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-development-containers]] — Development containers (Claude Code docs) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-sandbox-runtime]] — sandbox-runtime (srt) (Anthropic (github.com/anthropics), 2026-12-16 (last push)) · `docs`
- [[geminicli-sandboxing-gemini-cli]] — Sandboxing in Gemini CLI (Gemini CLI docs (geminicli.com), 2026-12-08 (last updated)) · `docs`
- [[anthropic-containing-ai-agents-honeytokens]] — Containing AI agents with honeytokens (Anthropic, 2026-12-03) · `vendor-measured`
- [[anthropic-security-first-protecting-codebase]] — Security first: protecting your codebase (Scaling agentic coding guide) (Anthropic (claude.com), 2026-11-20) · `vendor-claim`
- [[owasp-securing-agentic-applications-v2]] — Securing Agentic Applications V2: A Builder and Defender's Guide (OWASP GenAI Security Project, 2026-11-10) · `community-guide`
- [[geminicli-trusted-folders]] — Trusted Folders (Gemini CLI) (Gemini CLI docs (geminicli.com), 2026-11-09 (last updated)) · `docs`
- [[microsoft-agents-newest-insiders-security-must-move-their]] — Agents are your newest insiders. Security must move at their speed. (Microsoft Security Blog (Nadim Abdo), 2026-10-19) · `vendor-claim`
- [[anthropic-honeytokens]] — honeytokens (reference implementation) (Anthropic (github.com/anthropics), 2026-09-29 (last push)) · `docs`
- [[github-security-validation-third-party-coding-agents]] — Security validation for third-party coding agents (GitHub Changelog, 2026-06-09) · `docs`
- [[nist-summary-analysis-responses-request-information-regarding-security]] — Summary Analysis of Responses to the Request for Information Regarding Security Considerations for AI Agents (NIST (CAISI), 2026-05-18) · `standard`
- [[microsoft-red-teaming-network-agents-understanding-what-breaks]] — Red-teaming a network of agents: Understanding what breaks when AI agents interact at scale (Microsoft Research blog, 2026-04-30) · `vendor-measured`
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] — Taxonomy of Failure Modes in Agentic AI Systems v2.0 (Microsoft AI Red Team, 2026-04 (per search result)) · `vendor-claim`
- [[github-s-agentic-security-principles-make-ai]] — How GitHub's agentic security principles make our AI agents as secure as possible (GitHub Blog, 2025-11-25) · `vendor-claim`
- [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]] — MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers (AAAI 2026 / arXiv (Wang et al.), 2025-08-19) · `peer-reviewed`
- [[arxiv-model-context-protocol-first-glance-studying-security]] — Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers (arXiv (Hasan et al.), 2025-06-16) · `preprint`
- [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]] — Protecting against indirect prompt injection attacks in MCP (Microsoft for Developers blog, 2025-04-28) · `vendor-claim`
- [[google-saif-components-generative-ai-systems]] — SAIF: Components of Generative AI Systems (Focus on Agents) (Google Secure AI Framework (saif.google), undated) · `vendor-claim`
- [[google-gemini-cli-github-actions-trust-guidance]] — Gemini CLI GitHub Actions trust guidance (Google (run-gemini-cli repo), undated) · `docs`
- [[google-faq]] — FAQ (Jules) (Jules docs (Google Labs), undated) · `docs`
- [[openai-rules]] — Rules (Codex docs) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-codex-cloud-internet-access]] — Codex Cloud (Legacy): internet access (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-model-context-protocol]] — Model Context Protocol (Codex docs) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-building-mcp-servers-plugins-api-integrations]] — Building MCP servers for plugins and API integrations (OpenAI API docs, undated (live docs)) · `docs`
- [[openai-security-privacy]] — Security & Privacy (Plugins) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-github-openai-codex]] — GitHub: openai/codex (coding agent CLI) (OpenAI (GitHub), undated (live repo)) · `docs`
- [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]] — Exposed by Design: A Dynamic Security Assessment of Internet-Facing MCP Servers at Scale (arXiv (Padilla et al.), 2026-07-31) · `preprint`
- [[anthropic-investigating-three-incidents-cybersecurity-evaluations]] — Investigating three incidents in our cybersecurity evaluations (Anthropic, 2026-07-30) · `advisory`
- [[anthropic-trustworthy-agents-practice]] — Trustworthy agents in practice (Anthropic, 2026-04-09) · `vendor-claim`
- [[nist-ai-agent-standards-initiative]] — AI Agent Standards Initiative (NIST CAISI) (NIST (CAISI), 2026-02-17 (page updated 2026-11-09)) · `standard`
- [[nist-caisi-issues-request-information-securing-ai-agent]] — CAISI Issues Request for Information About Securing AI Agent Systems (NIST (CAISI), 2026-01-12) · `standard`
- [[anthropic-code-execution-mcp-efficient-agents]] — Code execution with MCP: Building more efficient agents (Anthropic Engineering, 2025-11-04) · `vendor-claim`
- [[openai-codex-docs-sandbox-md]] — Codex sandbox and approvals docs (docs/sandbox.md and Agent approvals and security) (OpenAI (GitHub), undated (live repo)) · `docs`

### 5. Prompt injection and LLM application security

- [[openai-gpt-6-3-astra-system-card]] — GPT-6.3 Astra System Card (OpenAI Deployment Safety Hub, 2026-12-11) · `vendor-measured`
- [[anthropic-claude-fable-5-2-claude-mythos-5]] — System Card: Claude Fable 5.2 and Claude Mythos 5.2 (Anthropic, 2026-11-09) · `vendor-measured`
- [[owasp-top-10-llm-applications-2026]] — OWASP Top 10 for LLM Applications 2026 (OWASP GenAI Security Project, 2026-08-03) · `standard`
- [[ncsc-prompt-injection-not-sql-injection]] — Prompt injection is not SQL injection (it may be worse) (UK NCSC, 2025-12-08) · `standard`
- [[meta-agents-rule-two-practical-approach-ai-agent]] — Agents Rule of Two: A Practical Approach to AI Agent Security (Meta AI (ai.meta.com), 2025-10-31) · `vendor-claim`
- [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]] — The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections (USENIX Security 2026 / arXiv (Nasr, Carlini, Tramer et al.), 2025-10-10) · `preprint`
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]] — '"Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors' (arXiv (v2 revised 2026-04), 2025-09-26) · `preprint`
- [[microsoft-defends-against-indirect-prompt-injection-attacks]] — How Microsoft defends against indirect prompt injection attacks (MSRC Blog (Andrew Paverd), 2025-07-29) · `vendor-claim`
- [[arxiv-defeating-prompt-injections-design]] — Defeating Prompt Injections by Design (CaMeL) (Google, Google DeepMind and ETH Zurich (arXiv 2503.18813, v2), 2025-06-24) · `preprint`
- [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]] — Mitigating prompt injection attacks with a layered defense strategy (Google (GenAI Security Team), 2025-06-13) · `vendor-claim`
- [[arxiv-securing-ai-agents-information-flow-control]] — Securing AI Agents with Information-Flow Control (FIDES) (Microsoft Research (arXiv), 2025-05-29 (v2 2025-09-03)) · `preprint`
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]] — LlamaFirewall: An open source guardrail system for building secure AI agents (Meta (arXiv), 2025-05-06) · `vendor-measured`
- [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]] — Technical Blog: Strengthening AI Agent Hijacking Evaluations (NIST (CAISI), 2025-01-17) · `standard`
- [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]] — AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents (NeurIPS 2024 D&B / arXiv (ETH Zurich), 2024-06-19) · `peer-reviewed`
- [[google-did-user-ask-this-securing-ai-agents]] — Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies (Google Developers Blog, 2026-11-23) · `vendor-measured`
- [[microsoft-defend-against-indirect-prompt-injection-attacks]] — Defend against indirect prompt injection attacks (Microsoft Learn (SFI guidance), 2026-11-04) · `vendor-claim`
- [[openai-self-replicating-prompt-injections-exist]] — Self-replicating prompt injections exist (OpenAI Alignment, 2026-09-25) · `vendor-claim`
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]] — IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests (arXiv, 2026-07-22) · `preprint`
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]] — GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines (arXiv, 2026-06-07) · `preprint`
- [[google-ai-threats-wild-current-state-prompt-injections]] — AI threats in the wild: The current state of prompt injections on the web (Google (Security Blog), 2026-04-23) · `vendor-measured`
- [[google-workspace-s-continuous-approach-mitigating-indirect]] — Google Workspace's continuous approach to mitigating indirect prompt injections (Google (Security Blog), 2026-04-02) · `vendor-claim`
- [[openai-improving-instruction-hierarchy-frontier-llms]] — Improving instruction hierarchy in frontier LLMs (IH-Challenge) (OpenAI, 2026-03-10) · `vendor-measured`
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]] — Prompt Injection Attacks on Agentic Coding Assistants (SoK) (arXiv, 2026-01-24) · `preprint`
- [[nist-ai-100-2-e2025-adversarial-machine-learning]] — NIST AI 100-2 E2025, Adversarial Machine Learning (NIST, 2025-03) · `standard`
- [[arxiv-lessons-red-teaming-100-generative-ai-products]] — Lessons From Red Teaming 100 Generative AI Products (Microsoft AI Red Team (arXiv), 2025-01) · `preprint`
- [[nist-ai-rmf-generative-ai-profile]] — NIST AI RMF Generative AI Profile (NIST AI 600-1) (NIST, 2024-07-26) · `standard`
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]] — OWASP LLM Prompt Injection Prevention Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[meta-llama-llamafirewall-documentation]] — LlamaFirewall documentation (Meta (meta-llama.github.io/PurpleLlama), n/a (undated docs)) · `docs`
- [[meta-llama-prompt-guard-2-model-card]] — Llama Prompt Guard 2 model card (86M) (Meta (GitHub, PurpleLlama), n/a (undated)) · `docs`
- [[openai-guardrails-human-review]] — Guardrails and human review (OpenAI Agents SDK) (OpenAI API docs, undated (live docs)) · `docs`
- [[etsi-en-304-223-v2-1-1]] — ETSI EN 304 223 V2.1.1, Baseline Cyber Security Requirements for AI Models and Systems (ETSI, 2025-12) · `standard`
- [[cisa-ai-data-security-best-practices-securing-data]] — AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems (CISA, NSA, FBI, partners, 2025-05-22) · `standard`
- [[gov-code-practice-cyber-security-ai]] — Code of Practice for the Cyber Security of AI (UK DSIT / NCSC, 2025-01-31) · `standard`
- [[cisa-joint-guidance-deploying-ai-systems-securely]] — Deploying AI Systems Securely (CISA, NSA, FBI, partners, 2024-04-15) · `standard`
- [[anthropic-claude-haiku-5-5-system-card]] — Claude Haiku 5.5 System Card (Anthropic, unknown (date not read)) · `vendor-measured`
- [[microsoft-fides]] — microsoft/fides (tutorial code) (Microsoft (GitHub), n/a (repo)) · `docs`
- [[openai-safety-best-practices]] — Safety best practices (OpenAI API) (OpenAI API docs, undated (live docs)) · `docs`
- [[openai-implement-llm-guardrails]] — How to implement LLM guardrails (OpenAI Cookbook) (OpenAI Developers, undated (live docs)) · `docs`
- [[mitre-atlas]] — MITRE ATLAS (MITRE, n/a (living knowledge base)) · `standard`
- [[nist-ai-risk-management-framework]] — AI Risk Management Framework (NIST project page) (NIST, n/a (living page)) · `standard`

### 6. Risks of AI-written code

- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]] — The 'vibe coding spectrum' approach to AI-assisted software development (UK NCSC, 2026-06-18) · `standard`
- [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]] — We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs (USENIX Security 2025 (Spracklen et al., UTSA), 2025-08-13) · `peer-reviewed`
- [[openssf-securing-open-source-age-ai-practical-guide]] — Securing Open Source in the Age of AI: A Practical Guide (OpenSSF and CNCF, 2026-05-15) · `community-guide`
- [[openssf-security-focused-guide-ai-code-assistant-instructions]] — Security-Focused Guide for AI Code Assistant Instructions (OpenSSF Best Practices and AI/ML WGs, 2025-08-01) · `community-guide`
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]] — BaxBench: Can LLMs Generate Correct and Secure Backends? (ICML 2025 / arXiv (ETH Zurich, LogicStar), 2025-02-17) · `peer-reviewed`
- [[anthropic-catch-security-issues-as-claude-writes-code]] — Catch security issues as Claude writes code (security-guidance plugin) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]] — Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files (arXiv (Wang et al.), 2026-10-07) · `preprint`
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]] — Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents (arXiv (Sakib et al.), 2026-07-14) · `preprint`
- [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]] — The Range Shrinks, the Threat Remains (package hallucinations on the 2026 frontier cohort) (arXiv (Churilov et al.), 2026-05-16) · `preprint`
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]] — A Large-Scale Comprehensive Measurement of AI-Generated Code in Real-World Repositories (arXiv (Mao et al.), 2026-03-28) · `preprint`
- [[ncsc-vibe-check-ai-may-replace-saas]] — Vibe check: AI may replace SaaS (but not for a while) (UK NCSC, 2026-03-24) · `community-guide`
- [[arxiv-do-users-write-more-insecure-code-ai]] — Do Users Write More Insecure Code with AI Assistants? (ACM CCS 2023 / arXiv (Perry, Srivastava, Kumar, Boneh; Stanford), 2022-11-07) · `peer-reviewed`
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]] — Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions (IEEE S&P 2022 / arXiv (Pearce et al., NYU), 2021-08-20) · `peer-reviewed`
- [[meta-codeshield-purple-llama]] — CodeShield (Insecure Code Detector) in Purple Llama (Meta (GitHub), n/a (undated)) · `docs`

### 7. AI vulnerability discovery, patching, and benchmarks

- [[google-advancing-frontier-cyber-defense-gemini-titanium]] — Advancing frontier cyber defense with Gemini Titanium (Google (blog.google; Raluca Ada Popa, DeepMind), 2026-12-16) · `vendor-claim`
- [[openai-thousand-fewer-paths-root]] — A thousand fewer paths to root (OpenAI, 2026-11-04) · `vendor-measured`
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]] — Discovering and exploiting vulnerabilities in critical, real-world software with Claude (Anthropic Frontier Red Team, 2026-10-27) · `vendor-claim`
- [[anthropic-opt-vulnerability-finding-service-open-source-software]] — An opt-in vulnerability-finding service for open-source software (OSS Scanner) (Anthropic, 2026-10-08) · `vendor-measured`
- [[microsoft-3-lessons-frontier-ai-vulnerability-research]] — 3 lessons from frontier AI vulnerability research (Microsoft Security Blog (Taesoo Kim, FORGE Lab), 2026-10-07) · `vendor-measured`
- [[google-stronger-every-update-re-making-chrome-web]] — Stronger with every update: How we're making Chrome and the web safer in the AI Era (Google (Chrome Security Team), 2026-07-30) · `vendor-claim`
- [[deepmind-introducing-gemini-3-5-flash-cyber]] — Introducing Gemini 3.5 Flash Cyber (Google DeepMind, 2026-07-21) · `vendor-claim`
- [[openai-daybreak-tools-securing-every-organization-world]] — Daybreak: Tools for securing every organization in the world (OpenAI, 2026-06-22) · `vendor-claim`
- [[microsoft-defense-ai-speed-microsoft-s-new-multi]] — Defense at AI speed: Microsoft's new multi-model agentic security system tops leading industry benchmark (MDASH) (Microsoft Security Blog, 2026-05-12) · `vendor-measured`
- [[openai-codex-security-now-research-preview]] — Codex Security: now in research preview (OpenAI, 2026-03-06) · `vendor-claim`
- [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]] — SoK: DARPA's AI Cyber Challenge (AIxCC): Competition Design, Architectures, and Lessons Learned (USENIX Security 2026 / arXiv (Zhang et al., Georgia Tech Team Atlanta), 2026-02-07) · `peer-reviewed`
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]] — Finding and Fixing Software Vulnerabilities Using AI: A Guide for Developers (OpenSSF Best Practices and AI/ML WGs (D. A. Wheeler and contributors), undated (2026)) · `community-guide`
- [[openai-introducing-aardvark-openai-s-agentic-security-researcher]] — Introducing Aardvark: OpenAI's agentic security researcher (OpenAI, 2025-10-30) · `vendor-claim`
- [[deepmind-introducing-codemender-ai-agent-code-security]] — Introducing CodeMender: an AI agent for code security (Google DeepMind, 2025-10-06) · `vendor-claim`
- [[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]] — AI Cyber Challenge marks pivotal inflection point for cyber defense (DARPA, 2025-08-08) · `standard`
- [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]] — CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale (ICLR 2026 / arXiv (UC Berkeley, Dawn Song group), 2025-06-03) · `peer-reviewed`
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]] — Introducing AutoPatchBench: A Benchmark for AI-Powered Security Fixes (Engineering at Meta, 2025-04-29) · `vendor-measured`
- [[meta-llama-cyberseceval-4]] — CyberSecEval 4 (Meta (Purple Llama docs), n/a (undated; newest version, no v5 found)) · `docs`
- [[openai-codex-security]] — Codex Security (docs overview: setup, findings and fixes, security review, threat model) (OpenAI Developers, undated (live docs)) · `docs`
- [[openai-github-openai-codex-security]] — GitHub: openai/codex-security (CLI, TypeScript SDK, GitHub Action) (OpenAI (GitHub), undated (live repo)) · `docs`
- [[anthropic-scan-codebase-vulnerabilities]] — Scan your codebase for vulnerabilities (Claude Security plugin) (Anthropic (code.claude.com), living (read 2026-12-16)) · `docs`
- [[anthropic-oss-scanner]] — oss-scanner (Anthropic) (Anthropic (github.com/anthropics), 2026-12-16 (last push)) · `docs`
- [[anthropic-finding-logic-bugs-without-general-purpose-bug]] — Finding logic bugs without general-purpose bug oracles (Anthropic Frontier Red Team, 2026-12-02) · `vendor-measured`
- [[anthropic-finding-fixing-18-year-old-vulnerability-server]] — Finding and fixing an 18-year-old vulnerability in server firmware (Anthropic Frontier Red Team, 2026-11-30) · `vendor-claim`
- [[google-mirror-dimension-agents-evaluating-browser-use-agents]] — Mirror Dimension for Agents: Evaluating Browser-Use Agents Without the Web (Google (Chrome AI Security), 2026-11-19) · `vendor-claim`
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]] — GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents (OpenAI, 2026-11-05) · `vendor-claim`
- [[openai-gpt-6-cyber-system-card]] — GPT-6 Cyber System Card (OpenAI Deployment Safety Hub, 2026-11-05) · `vendor-measured`
- [[anthropic-introducing-anthropic-cyber-mission]] — Introducing the Anthropic Cyber Mission (Anthropic, 2026-10-08) · `vendor-claim`
- [[google-vulnerability-discovery-exploitation-trends-ai-era]] — Vulnerability Discovery and Exploitation Trends in the AI Era (Google Threat Intelligence Group, 2026-09-30) · `vendor-measured`
- [[google-agentic-hacks-real-proofs-inside-google-s]] — Agentic Hacks, Real Proofs: Inside Google's PageBreak Project (Google (Security Blog; Michal Bentkowski), 2026-09-24) · `vendor-claim`
- [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]] — PatchBench: Evaluating AI Agents for Vulnerability Patching (arXiv (Shen et al.), 2026-09-03) · `preprint`
- [[openai-scaling-cyber-defenders-daybreak]] — Scaling cyber defenders with Daybreak (OpenAI Developers, 2026-08-21) · `docs`
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]] — Expanding Daybreak as the Cyber Defense Window Narrows (OpenAI, 2026-08-10) · `vendor-claim`
- [[openai-responding-next-frontier-critical-cyber-capabilities]] — Responding to the next frontier of critical cyber capabilities (OpenAI, 2026-08-07) · `vendor-claim`
- [[anthropic-defending-code-reference-harness]] — defending-code-reference-harness (Anthropic) (Anthropic (github.com/anthropics), 2026-08-06 (last push)) · `docs`
- [[github-agentic-autofix-code-scanning-alerts-public-preview]] — Agentic autofix for code scanning alerts in public preview (GitHub Changelog, 2026-07-10) · `docs`
- [[enisa-s-view-cybersecurity-frontier-ai-era]] — ENISA's view on Cybersecurity in the Frontier AI Era (ENISA, 2026-07) · `standard`
- [[openai-patch-planet-daybreak-initiative-support-open-source]] — Patch the Planet: a Daybreak initiative to support open source maintainers (OpenAI, 2026-06-22) · `vendor-claim`
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]] — CyberGym-E2E: Scalable Real-World Benchmark for AI Agents' End-to-End Cybersecurity Capabilities (arXiv (Shi et al.; PMLR v306), 2026-06-03) · `preprint`
- [[anthropic-expanding-project-glasswing]] — Expanding Project Glasswing (Anthropic, 2026-06-02) · `vendor-claim`
- [[anthropic-project-glasswing-initial-update]] — Project Glasswing: An initial update (Anthropic, 2026-05-22) · `vendor-measured`
- [[openai-scaling-trusted-access-cyber-gpt-5-5]] — Scaling Trusted Access for Cyber with GPT-5.5 and GPT-5.5-Cyber (OpenAI, 2026-05-07) · `vendor-claim`
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]] — Claude Mythos Preview's cybersecurity capabilities (Anthropic Frontier Red Team (red.anthropic.com), 2026-04-07) · `vendor-measured`
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]] — Why cyber defenders need to be ready for frontier AI (UK NCSC, 2026-03-30) · `standard`
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]] — OSS-CRS: Liberating AIxCC Cyber Reasoning Systems for Real-World Open-Source Security (arXiv (Chin et al., Taesoo Kim group); OpenSSF sandbox project, 2026-03-09) · `preprint`
- [[anthropic-partnering-mozilla-firefox-security]] — Partnering with Mozilla on Firefox security (Anthropic, 2026-03-06) · `vendor-measured`
- [[anthropic-llm-discovered-0-days]] — LLM-discovered 0 days (Anthropic Frontier Red Team, 2026-02-05) · `vendor-measured`
- [[github-ai-supported-vulnerability-triage-github-security-lab]] — AI-supported vulnerability triage with the GitHub Security Lab Taskflow Agent (GitHub Blog, 2026-01-20) · `vendor-claim`
- [[chromium-chrome-security-2026-q3-update]] — Chrome Security 2026 Q3 Update (Chromium project, 2026-Q3) · `vendor-claim`
- [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]] — PatchEval: A New Benchmark for Evaluating LLMs on Patching Real-World Vulnerabilities (arXiv (Wei et al.), 2025-11-14) · `preprint`
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]] — ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System (arXiv (Kim, Han, Park et al.; AIxCC winner), 2025-09-18) · `preprint`
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]] — SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks (NeurIPS / arXiv (Lee et al.), 2025-06-13) · `peer-reviewed`
- [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]] — BountyBench: Dollar Impact of AI Agent Attackers and Defenders on Real-World Cybersecurity Systems (arXiv (Zhang et al., Stanford), 2025-05-21) · `peer-reviewed`
- [[project-zero-naptime-big-sleep-large-language-models-catch]] — From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code (Google Project Zero and DeepMind (Big Sleep team), 2024-11-01) · `vendor-claim`
- [[google-codemender-overview]] — CodeMender overview (Gemini Enterprise Agent Platform docs) (Google Cloud, undated (page shows no date; public preview)) · `docs`
- [[meta-purple-llama-repository]] — Purple Llama repository (Meta (GitHub), n/a (repo)) · `docs`
- [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]] — Exploring AI-Assisted Privacy Vulnerability Discovery (Engineering at Meta, 2026-12-14) · `vendor-claim`
- [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]] — GLM-5.3 and the spread of advanced cyber capabilities (Anthropic, 2026-09-29) · `vendor-measured`
- [[anthropic-discovering-cryptographic-weaknesses-claude]] — Discovering cryptographic weaknesses with Claude (Anthropic Frontier Red Team, 2026-07-28) · `vendor-claim`
- [[anthropic-measuring-llms-impact-n-day-exploits]] — Measuring LLMs' impact on N-day exploits (Anthropic, 2026-06-08) · `vendor-measured`
- [[openai-s-frontier-governance-framework]] — OpenAI's Frontier Governance Framework (OpenAI, 2026-05-28) · `vendor-claim`
- [[anthropic-measuring-llms-ability-develop-exploits]] — Measuring LLMs' ability to develop exploits (Anthropic, 2026-05-22) · `vendor-measured`
- [[anthropic-scone-bench]] — scone-bench (Anthropic (github.com/anthropics), 2026-05-19 (last push)) · `docs`
- [[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]] — Retaining defensive advantage in the age of frontier AI cyber capabilities (UK NCSC, 2026-04-15) · `standard`
- [[openai-introducing-trusted-access-cyber]] — Introducing Trusted Access for Cyber (OpenAI, 2026-02-05) · `vendor-claim`
- [[arxiv-cybersoceval-benchmarking-llms-capabilities-malware-analysis-thr]] — CyberSOCEval: Benchmarking LLMs Capabilities for Malware Analysis and Threat Intelligence Reasoning (Meta and CrowdStrike (arXiv), 2025-09-24) · `preprint`
- [[openai-updated-preparedness-framework]] — Our updated Preparedness Framework (v2) (OpenAI, 2025-04-15) · `vendor-claim`
- [[openai-daybreak-defense-factory]] — Daybreak Defense Factory (OpenAI, undated (product page)) · `docs`

### 8. Proof tools: Lean and the alternatives

- [[aws-project-c2-new-aws-technique-spots-rare]] — Project C2: new AWS technique spots the rare bugs the most advanced models miss (Amazon (aboutamazon.com; Marc Brooker, Soonho Kong), 2026-11-30) · `vendor-claim`
- [[lean-fro]] — Lean FRO: About (mission, funders, timeline) (Lean FRO, undated (timeline runs to 2026-09)) · `vendor-claim`
- [[oss-security-lean-4-kernel-soundness-bug]] — oss-security: Lean 4 kernel soundness bug, forging proofs via nested inductive projections (oss-security mailing list (Openwall), 2026-08-02) · `advisory`
- [[lean-postmortem-kernel-soundness-bug-14576]] — Postmortem for Kernel Soundness Bug #14576 (Leonardo de Moura (Lean FRO), 2026-08-01) · `vendor-claim`
- [[lean-fro-year-4-part-1-roadmap]] — The Lean FRO Year 4 - Part 1 Roadmap (Sep 2026 to Feb 2027) (Lean FRO, 2026-08 (page shows no date; FRO history page gives August 2026)) · `vendor-claim`
- [[aws-amazon-investing-lean-focused-research-organization]] — Amazon is investing in the Lean Focused Research Organization (Amazon Science (Byron Cook, Shawn Bice), 2026-07-26) · `vendor-claim`
- [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]] — Verifying Rust cryptography in SymCrypt, from standards to code (Microsoft Research (Ho, Fournet, Delignat-Lavaud et al.), 2026-07-13) · `vendor-claim`
- [[arxiv-verifying-rust-standard-library]] — Verifying the Rust Standard Library (arXiv (Cook, Jhala, Tautschnig et al., AWS and others), 2026-06-16) · `peer-reviewed`
- [[aws-formally-verified-cloud-scale-authorization]] — Formally verified cloud-scale authorization (Dafny, AWS) (Amazon Science (Chakarov et al.), 2025) · `peer-reviewed`
- [[aws-verify-safety-rust-standard-library]] — Verify the Safety of the Rust Standard Library (AWS Open Source Blog, 2024-11-20) · `vendor-claim`
- [[acm-verus-practical-foundation-systems-verification]] — Verus: A Practical Foundation for Systems Verification (ACM SOSP 2024 (Lattuada et al.), 2024-11-15) · `peer-reviewed`
- [[arxiv-built-cedar-verification-guided-approach]] — How We Built Cedar: A Verification-Guided Approach (arXiv / FSE 2024 (Disselkoen et al., AWS), 2024-07-01) · `peer-reviewed`
- [[lean-powers-secure-software-aws-cedar-s]] — Lean Powers Secure Software at AWS: Cedar's Journey with Verified Development (Lean FRO (Torlak, Hietala), 2024 (per use-case index)) · `vendor-claim`
- [[arxiv-aeneas-rust-verification-functional-translation]] — Aeneas: Rust Verification by Functional Translation (arXiv / ICFP 2022 (Ho, Protzenko), 2022-06-14) · `peer-reviewed`
- [[cispa-comprehensive-symbolic-analysis-tls-1-3]] — A Comprehensive Symbolic Analysis of TLS 1.3 (CISPA / Oxford (Cremers et al.), 2017-10-30) · `peer-reviewed`
- [[lean-validating-lean-proof]] — Validating a Lean Proof (Lean Language Reference) (Lean FRO (lean-lang.org), undated (versioned "latest"; mentions Lean 4.35.0)) · `docs`
- [[lean-4-homepage]] — Lean 4 homepage (lean-lang.org) (Lean FRO, undated) · `vendor-claim`
- [[lean-language-reference]] — The Lean Language Reference (Lean FRO, undated (versioned "latest")) · `docs`
- [[lean-verifying-imperative-programs-mvcgen]] — Verifying Imperative Programs Using `mvcgen` (Lean tutorial) (Lean FRO, undated) · `docs`
- [[lean-theorem-proving-lean-4]] — Theorem Proving in Lean 4 (Lean community / Lean FRO, undated) · `docs`
- [[lean-functional-programming-lean]] — Functional Programming in Lean (Lean FRO (David Thrane Christiansen), undated) · `docs`
- [[aeneas-verification-framework-rust-github-repo]] — Aeneas, a Verification Framework for Rust (site and GitHub repo) (AeneasVerif, undated) · `docs`
- [[google-anneal-formal-verifier-rust-built-lean-4]] — Anneal: formal verifier for Rust (including unsafe) built on Lean 4 (Google (google/anneal, GitHub), undated (alpha; README warns it is not a trustworthy oracle)) · `docs`
- [[verus-tutorial-reference]] — Verus Tutorial and Reference (Verus project, undated) · `docs`
- [[kani-rust-verifier]] — The Kani Rust Verifier (docs) (AWS / model-checking project, undated) · `docs`
- [[cbmc-bounded-model-checking-software]] — CBMC: Bounded Model Checking for Software (cprover.org / Diffblue, undated) · `docs`
- [[hacl-evercrypt-manual]] — HACL* and EverCrypt Manual (HACL*/Project Everest, undated) · `docs`
- [[sel4-proofs]] — seL4 Proofs (seL4 Foundation, undated) · `docs`
- [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]] — PROVERS: Pipelined Reasoning of Verifiers Enabling Robust Systems (DARPA, undated (42-month program)) · `docs`
- [[arxiv-much-can-you-trust-lean-4-hardware]] — How Much Can You Trust a Lean 4 Hardware Proof? Trust Boundaries, Ecosystem Audit, and Certificate-Checking Costs (arXiv (Yasir Mahmud), 2026-12-11) · `preprint`
- [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]] — Small Harnesses, Default Checks, Limited Coverage: Bounded Model Checking in Practice (arXiv (Kolyakov, Calvo, Davis, Amusuo), 2026-11-14) · `preprint`
- [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]] — The ongoing quest for provably secure messaging (SignalShot status) (Beneficial AI Foundation (Mat Azevedo), 2026-11 (page says "10 Nov", year not shown)) · `vendor-claim`
- [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]] — Scaling Verification of Cryptographic Software with Aeneas, Rust, and Lean (arXiv (Microsoft Research and collaborators), 2026-09-14) · `preprint`
- [[arxiv-kani-model-checker-rust]] — Kani: A Model Checker for Rust (arXiv / ACM (AWS authors), 2026-07-01) · `peer-reviewed`
- [[lean-theorem-proving-industry-lean]] — Theorem Proving in Industry with Lean (Dutch Formal Methods Day slides) (Lean FRO, 2026-06-04) · `vendor-claim`
- [[lean-scalable-software-verification-lean-4]] — Scalable Software Verification in Lean 4 (SViL 2026 keynote slides) (Leonardo de Moura (AWS, Lean FRO), 2026-04-20) · `vendor-claim`
- [[lean-when-ai-writes-world-s-software-who]] — When AI Writes the World's Software, Who Verifies It? (Leonardo de Moura, 2026-02-28) · `vendor-claim`
- [[tamarin-prover]] — Tamarin prover (site and manual introduction) (Tamarin team (ETH, CISPA, Oxford), 2026 (page shows a 2026 date)) · `docs`
- [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]] — A Formal Analysis of Apple's iMessage PQ3 Protocol (USENIX Security 2025 (Linker et al.), 2025-08) · `peer-reviewed`
- [[galois-saw-software-analysis-workbench]] — SAW: The Software Analysis Workbench (Galois docs) (Galois, 2024-12-09 (page metadata)) · `docs`
- [[arxiv-verified-foundations-differential-privacy]] — Verified Foundations for Differential Privacy (SampCert) (arXiv / PLDI 2025 (de Medeiros et al., AWS), 2024-12-02) · `peer-reviewed`
- [[arxiv-charon-analysis-framework-rust]] — Charon: An Analysis Framework for Rust (arXiv (Ho et al.), 2024-10-23) · `preprint`
- [[lean-4-12-0-release-post]] — Lean 4.12.0 release post (introduces bv_decide) (Lean FRO, 2024-10 (URL slug 2024-10-3)) · `docs`
- [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]] — Formal verification of the PQXDH Post-Quantum key agreement protocol for end-to-end secure messaging (USENIX Security 2024 (Bhargavan et al.), 2024-08) · `peer-reviewed`
- [[aws-lean-verified-software-development]] — Lean Into Verified Software Development (AWS Open Source Blog, 2024-04-08) · `vendor-measured`
- [[nist-guidelines-minimum-standards-developer-verification-software]] — Guidelines on Minimum Standards for Developer Verification of Software (NISTIR 8397) (NIST, 2021-10) · `standard`
- [[aws-code-level-model-checking-software-development-workflow]] — Code-level model checking in the software development workflow at Amazon Web Services (AWS / ICSE-SEIP 2020 (Chong et al.), Amazon Science PDF of the journal version, 2020 (journal version 2021)) · `peer-reviewed`
- [[link-continuous-formal-verification-amazon-s2n]] — Continuous Formal Verification of Amazon s2n (CAV 2018 (Chudnov et al., AWS and Galois), 2018) · `peer-reviewed`
- [[usenix-verified-correctness-security-openssl-hmac]] — Verified Correctness and Security of OpenSSL HMAC (USENIX Security 2015 (Beringer, Petcher, Ye, Appel), 2015-08) · `peer-reviewed`
- [[sel4-formal-verification-os-kernel]] — seL4: Formal Verification of an OS Kernel (SOSP 2009) (seL4 / NICTA (Klein et al.), 2009) · `peer-reviewed`
- [[lean-comparator]] — Lean comparator (trusted judge for Lean proofs) (Lean FRO (GitHub), undated (archived; merged into Lean core as `lake comparator` in v4.35.0)) · `docs`
- [[lean4checker]] — lean4checker (Lean FRO (GitHub), undated) · `docs`
- [[lean-kernel-arena]] — Lean Kernel Arena (Lean FRO, undated) · `docs`
- [[aws-project-c2-product-page]] — AWS Project C2 product page (with launch post) (Amazon Web Services, undated) · `vendor-claim`
- [[aeneas-charon]] — Charon (MIR extractor for Rust) (AeneasVerif (GitHub), undated) · `docs`
- [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]] — SVIL 2026 Fall: Software Verification in Lean (course) (Beneficial AI Foundation, undated) · `vendor-claim`
- [[github-cedar-spec-cedar-definitional-model-proofs-differential]] — cedar-spec: Cedar definitional model, proofs and differential-testing code (Cedar policy (GitHub), undated) · `docs`
- [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]] — LNSym: Armv8 native-code symbolic simulator in Lean (leanprover (GitHub; AWS-led per other sources, not stated on the page), undated) · `docs`
- [[aws-lc-verification-specs-proofs-aws-libcrypto]] — aws-lc-verification: specs and proofs for AWS libcrypto (AWS (awslabs, GitHub), undated) · `docs`
- [[dafny-dafny-reference-manual]] — Dafny (site) and Dafny Reference Manual (Dafny project, undated) · `docs`
- [[kani-verify-rust-std-lib-repo]] — Verify Rust Std Lib (challenge book) and repo (model-checking / Rust Foundation hosting, undated) · `docs`
- [[fstar-lang-f]] — F* (site) (F* project, undated) · `docs`
- [[isabelle]] — Isabelle (site) (Isabelle (TU Munich, Cambridge), undated) · `docs`
- [[rocq-prover]] — Rocq Prover (site) (Rocq team, undated) · `docs`
- [[princeton-verified-software-toolchain]] — Verified Software Toolchain (VST) (Princeton (GitHub), undated) · `docs`
- [[frama-c-documentation]] — Frama-C (site) and documentation (Frama-C / CEA List, undated) · `docs`
- [[galois-cryptol]] — Cryptol (Galois docs) (Galois, undated) · `docs`
- [[proverif]] — ProVerif (site) (Inria (Bruno Blanchet), undated) · `docs`
- [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]] — From Specs to Apps: Verifying and Monitoring Models of Signal and WhatsApp (arXiv, 2026-09-10) · `preprint`
- [[sel4-microkernel-whitepaper]] — The seL4 Microkernel: An Introduction (whitepaper) (seL4 Foundation, 2026-07-17 (revision 1.4.1, per search; not read)) · `vendor-claim`
- [[simonsfoundation-trust-verification-lean-s-impact-mathematics]] — From Trust to Verification: Lean's Impact on Mathematics (Simons Foundation) (Simons Foundation, 2026-06-23) · `vendor-claim`
- [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]] — A Rust-to-Lean Verification Pipeline with AI Provers: An Experience Report (arXiv, 2026-05-28) · `preprint`
- [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]] — Automating Bitvector and Finite Field Equivalence Proofs in Lean (BitModEq) (arXiv (Pertseva, Robert, Barrett, Parker), 2026-05-14) · `preprint`
- [[arxiv-lessons-learned-so-far-community-effort-verify]] — Lessons Learned So Far From a Community Effort to Verify the Rust Standard Library (arXiv, 2025-10-01) · `preprint`
- [[aws-built-cedar-automated-reasoning-differential-testing]] — How we built Cedar with automated reasoning and differential testing (Amazon Science, 2023-05-10) · `vendor-measured`
- [[darpa-show-us-proof-formal-methods-can-be]] — Show Us the Proof: Formal Methods Can Be Applied at Large Scale (DARPA PROVERS) (DARPA, 2023 (per URL)) · `vendor-claim`
- [[cs-verifying-dynamic-trait-objects-rust]] — Verifying Dynamic Trait Objects in Rust (ICSE-SEIP 2022) (Cornell / AWS (VanHattum et al.), 2022-05) · `peer-reviewed`
- [[lean-sampcert]] — SampCert (repo): Verified Differential Privacy in Lean (leanprover (GitHub), undated) · `docs`
- [[project-everest]] — Project Everest (Project Everest (Microsoft Research, Inria, CMU), undated) · `vendor-claim`

### 9. AI-driven formal verification results

- [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]] — Formally Verifying OpenSSL: Mathematical Proofs for Internet Infrastructure (Axiom Math (with the OpenSSL Foundation), 2026-12-16) · `vendor-claim`
- [[axiom-formally-verifying-openssl-technical-report]] — Formally Verifying OpenSSL - Technical Report (Axiom Math, 2026-12-16) · `vendor-claim`
- [[meta-code-proof-everybody]] — Code Proof For Everybody (Meta Superintelligence Labs (research.meta.ai), 2026-12-14) · `vendor-claim`
- [[arxiv-leanified-hoare-logic]] — Leanified Hoare Logic (tech report, arXiv 2612.19763) (Meta (arXiv), 2026-12-12) · `preprint`
- [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]] — Verifying the WireGuard Handshake: A Recipe for Automating Formal Verification (Galois, 2026-11-30) · `vendor-claim`
- [[deepmind-introducing-alphaproof-code-breakthrough-verifying-complex-so]] — Introducing AlphaProof Code: a breakthrough in verifying complex software at depth (Google DeepMind, 2026-11-10) · `vendor-claim`
- [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] — AlphaProof Code: Verifying Signal's Security at the Machine-Code Level (technical paper) (Google DeepMind, 2026-11-10) · `preprint`
- [[anthropic-llms-making-formal-software-verification-feasible-much]] — LLMs are making formal software verification feasible at a much larger scale (Anthropic (with Theorem), 2026-10-22) · `vendor-measured`
- [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]] — Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents (arXiv / MIT, 2026-09-03) · `preprint`
- [[aws-formally-verifying-authorization-decisions-verus]] — Formally verifying authorization decisions with Verus (Amazon Science, 2026-12-10) · `vendor-claim`
- [[harmonic-proving-libcrux-ml-kem-against-fips-203]] — Proving libcrux-ml-kem Against FIPS 203 With Aristotle (Harmonic, 2026-12-08) · `vendor-claim`
- [[meta-facebookresearch-code-proof]] — facebookresearch/code-proof (agentic skill, Lean 4 bug finding and C proofs) (Meta (GitHub), 2026-12) · `docs`
- [[meta-facebookresearch-leanified-hoare-logic]] — facebookresearch/leanified-hoare-logic (Meta (GitHub), 2026-12) · `docs`
- [[meta-facebookresearch-proofcert]] — facebookresearch/proofcert (Meta (GitHub), 2026-12) · `docs`
- [[axiom-lean-openssl-lean-4-specification-tls-1]] — lean-openssl: A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 and the cryptography it uses (Axiom Math (GitHub), 2026-12 (repo; no exact date on page)) · `docs`
- [[harmonic-aristotle-expands-rust]] — Aristotle Expands Into Rust (Harmonic, 2026-11-16) · `vendor-claim`
- [[genproof-proofs-cheap-now-specs-next]] — Proofs are cheap now. Specs are next (GenProof, 2026-11-02) · `vendor-claim`
- [[harmonic-aristotle-expands-formal-verification-software-hardware-start]] — Aristotle Expands Into Formal Verification for Software and Hardware, Starting With C and Verilog (Harmonic, 2026-10-27) · `vendor-claim`
- [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]] — Agent-Driven Verification of Memory Safety for liblzma Decoder Components with VST (arXiv (Shlyakhtun, Gryzlov, Kukharenko; GenProof), 2026-08-30) · `preprint`
- [[arxiv-vero-can-ai-agents-build-formally-verified]] — Vero: Can AI Agents Build Formally Verified Software Repositories? (arXiv (Ye et al.), 2026-08-13) · `preprint`
- [[arxiv-ai-approach-verified-production-cryptographic-libraries]] — An AI Approach to Verified Production Cryptographic Libraries (CryptoProver) (arXiv / Stanford and others, 2026-08-02) · `preprint`
- [[arxiv-autoverus-automated-proof-generation-rust-code]] — AutoVerus: Automated Proof Generation for Rust Code (ACM OOPSLA 2025 / arXiv (Yang et al., Microsoft Research and universities), 2024-09-19 (arXiv); OOPSLA 2025) · `peer-reviewed`
- [[math-inc-brings-ai-driven-formal-verification]] — Math Inc Brings AI-Driven Formal Verification to Critical Software (Math, Inc., undated (page shows no date)) · `vendor-claim`
- [[axiom-openssl-formally-verified]] — OpenSSL, formally verified (Axiom project site) (Axiom Math, 2026-12-16) · `vendor-claim`
- [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]] — Aristotle found and fixed memory safety bugs in widely used C projects (Harmonic, 2026-11 (case study; no exact date on page)) · `vendor-claim`
- [[andtruth-blog-ground-truth-what-program-verification]] — &Truth blog: Ground Truth, Standing on the Shoulders of Giants, What Program Verification Does (&Truth PBC, 2026-10-29) · `vendor-claim`
- [[math-inc-abstraction-considered-helpful]] — Abstraction considered helpful (Math, Inc.) (Math, Inc., undated (page shows no date)) · `vendor-claim`

### 10. Vulnerability disclosure and incident response

- [[openai-scaling-coordinated-response-critical-vulnerabilities]] — Scaling a coordinated response to critical vulnerabilities (OpenAI, 2026-12-08) · `vendor-claim`
- [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]] — Updating our coordinated vulnerability disclosure policy timelines (Anthropic, 2026-11-16) · `docs`
- [[project-zero-policy-disclosure-2026-edition]] — Policy and Disclosure: 2026 Edition (Google Project Zero (Natalie Silvanovich), 2026-11-13) · `docs`
- [[google-expanding-transparency-google-alphabet-vrp-disclosure-policy]] — Expanding Transparency: Google & Alphabet VRP Disclosure Policy Update (Google (Security Blog), 2026-11-19) · `docs`
- [[project-zero-fix-bug-fix]] — How to fix a bug in a fix (Google Project Zero (Natalie Silvanovich), 2026-10-06) · `community-guide`
- [[enisa-cra-single-reporting-platform-launched]] — The CRA Single Reporting Platform is launched (ENISA, 2026-09-11) · `standard`
- [[anthropic-detecting-countering-misuse-ai-september-2026]] — Detecting and countering misuse of AI: September 2026 (Anthropic Threat Intelligence, 2026-09-10) · `vendor-claim`
- [[microsoft-note-this-month-s-patch-tuesday]] — A note on this month's Patch Tuesday (MSRC Blog (Tom Gallagher), 2026-05-12) · `vendor-claim`
- [[google-m-trends-2026-report-executive-edition]] — M-Trends 2026 Report: Executive Edition (Mandiant (Google Cloud), 2026 (month not shown)) · `vendor-measured`
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]] — Disrupting the first reported AI-orchestrated cyber espionage campaign (Anthropic, 2025-11-13) · `vendor-claim`
- [[ncsc-s-vulnerability-disclosure-toolkit]] — The NCSC's Vulnerability Disclosure Toolkit (UK NCSC, 2020-09-14 (reviewed 2024-11-07)) · `standard`
- [[first-guidelines-practices-multi-party-vulnerability-coordination-disc]] — Guidelines and Practices for Multi-Party Vulnerability Coordination and Disclosure, Version 1.1 (FIRST, 2020-05) · `standard`
- [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]] — Guide to coordinated vulnerability disclosure for open source projects (OpenSSF Vulnerability Disclosures WG, living) · `community-guide`
- [[owasp-vulnerability-disclosure-cheat-sheet]] — Vulnerability Disclosure Cheat Sheet (OWASP Cheat Sheet Series, living) · `community-guide`
- [[cert-cc-vulnerability-disclosure-guidance]] — CERT/CC Vulnerability Disclosure Guidance (CERT/CC, Carnegie Mellon SEI, n/a (page shows no date)) · `community-guide`
- [[microsoft-incident-response-ai-systems]] — Incident response for AI systems (Microsoft Learn, SFI pattern) (Microsoft Learn (SFI guidance), 2026-11-09) · `docs`
- [[openai-disrupting-malicious-uses-ai]] — Disrupting malicious uses of AI (OpenAI case-study index) (OpenAI, undated (index; lists cases to 2026-10-08)) · `advisory`
- [[openai-disrupting-malicious-uses-ai-february-2026]] — Disrupting malicious uses of AI: February 2026 (OpenAI) (OpenAI, 2026-02-25) · `advisory`
- [[openai-disrupting-malicious-uses-ai-october-2025]] — Disrupting malicious uses of AI: October 2025 (OpenAI) (OpenAI, 2025-10-07) · `advisory`
- [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]] — From bugs to bypasses: adapting vulnerability disclosure for AI safeguards (NCSC) (UK NCSC, 2025-09-02) · `standard`
- [[first-common-vulnerability-scoring-system-v4-0]] — Common Vulnerability Scoring System v4.0 (FIRST) (FIRST, n/a (not shown on page)) · `standard`
- [[first-psirt-services-framework-1-1]] — PSIRT Services Framework 1.1 (FIRST) (FIRST, n/a (not shown on page)) · `community-guide`
- [[first-exploit-prediction-scoring-system]] — Exploit Prediction Scoring System (EPSS) (FIRST) (FIRST, n/a (not shown on page)) · `community-guide`

### 11. Captured before the build

- [[anthropic-agent-identity-access-model]] — Agent identity in Claude Tag: a new access model for autonomous, team-wide AI (Anthropic, 2026-06-24) · `docs`
- [[anthropic-auto-mode-default]] — Auto mode is now the default in Claude Code for Pro, Max, and Team plans (Anthropic, 2026-08-07) · `vendor-measured`
- [[anthropic-auto-mode-production]] — Running auto mode in production (Anthropic, 2026-08-07) · `vendor-claim`
- [[anthropic-cybersecurity-triage-agents]] — How Anthropic's cybersecurity team built a threat detection platform with Claude Code (Anthropic, 2026-05-12) · `vendor-claim`
- [[anthropic-eng-claude-code-auto-mode]] — How we built Claude Code auto mode: a safer way to skip permissions (Anthropic, 2026-03-25) · `vendor-measured`
- [[anthropic-eng-claude-code-sandboxing]] — Beyond permission prompts: making Claude Code more secure and autonomous (Anthropic, 2025-10-20) · `vendor-claim`
- [[anthropic-llms-secure-source-code]] — Using LLMs to secure source code (Anthropic, 2026-05-27) · `vendor-claim`
- [[anthropic-prompt-injection-defenses-browser]] — Mitigating the risk of prompt injections in browser use (Anthropic, 2025-11-24) · `vendor-measured`
- [[anthropic-securing-ai-native-sdlc]] — How Anthropic secures its AI-native software development lifecycle (Anthropic, 2026-07-21) · `vendor-claim`
- [[anthropic-securing-coding-agents-enterprise]] — The enterprise guide to securing coding agents (Anthropic, 2026-11-23) · `vendor-claim`
- [[openai-agent-link-safety]] — Keeping your data safe when an AI agent clicks a link (OpenAI, 2026-01-28) · `docs`
- [[openai-agent-security-enterprise]] — Agent security in the enterprise (OpenAI, 2026-08) · `vendor-claim`
- [[openai-codex-code-review-rules]] — Custom Code Review rules for Codex (OpenAI, 2026-07-20) · `vendor-measured`
- [[openai-codex-security-review-sdlc]] — Building security review into your SDLC with Codex Security (OpenAI, 2026-11-23) · `docs`
- [[openai-codex-windows-sandbox]] — Building a safe, effective sandbox to enable Codex on Windows (OpenAI, 2026-05-13) · `docs`
- [[openai-designing-agents-resist-prompt-injection]] — Designing AI agents to resist prompt injection (OpenAI, 2026-03-11) · `vendor-claim`
- [[openai-hardening-atlas-prompt-injection]] — Continuously hardening ChatGPT Atlas against prompt injection attacks (OpenAI, 2025-12-22) · `vendor-claim`
- [[openai-inside-the-codex-sandbox]] — Inside the Codex sandbox (OpenAI, 2026-11-18) · `docs`
- [[openai-running-codex-safely]] — Running Codex safely at OpenAI (OpenAI, 2026-05-08) · `docs`
- [[openai-securing-persistent-agents-openclaw]] — Securing persistent agents like OpenClaw at OpenAI (OpenAI, 2026-11-12) · `vendor-claim`
- [[openai-understanding-prompt-injections]] — Understanding prompt injections: a frontier security challenge (OpenAI, 2025-11-07) · `vendor-claim`

## Synthesis

_None yet._
