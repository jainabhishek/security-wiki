# NIST SP 800-204D, Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines (raw capture)

> Source: https://csrc.nist.gov/pubs/sp/800/204/d/final
> Pages read: https://csrc.nist.gov/pubs/sp/800/204/d/final (landing page); https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-204D.pdf (41 pages; executive summary, introduction, sections 2 to 5 read in full; the SSDF mapping appendices A and B skimmed)
> Publisher: NIST · Date: February 2024 (draft 2023-08-30; final 2024-02-12; approved 2024-01-31)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (landing page and PDF; condensed paraphrase).

Authors: Ramaswamy Chandramouli (NIST), Frederick Kautz (TestifySec), Santiago Torres-Arias (Purdue). DOI 10.6028/NIST.SP.800-204D. Part of the SP 800-204 series (800-204, -204A, -204B, -204C). The landing page lists keywords: actor, artifact, attestation, CI/CD pipeline, package, provenance, repository, SBOM, SDLC, SLSA, software supply chain.

## Executive summary and scope (pp.1-3)

- Targets cloud-native, microservice applications built through DevSecOps with CI/CD pipelines. Builds on Executive Order 14028 and NIST SSDF (SP 800-218). Appendix A maps its tasks to SSDF practices; Appendix B explains omitted SSDF practices (secure design and enterprise vulnerability management).
- SBOM and attestation specifications are explicitly out of scope because they are still evolving.
- Audience: site reliability engineers, software engineers, product managers, security architects.

## Section 2: supply chain definition and model

- A supply chain attack can subvert, remove, or add a step; steal build-system credentials to sign malicious software; or cause naming collisions.
- SBOMs enable component identification and provenance but do not alone address vulnerabilities or defects. They list what to focus on.
- Economics: attacks reach regulated environments through legitimate channels and spread fast. SOLORIGATE (SolarWinds) is the named example. A first defense is to remove implicit trust in these channels. Typo and combo-squatting attacks often carry crypto miners.
- Defects versus attacks: the line is the upstream actor's intent. Log4Shell is the named defect example.
- An attack has three stages: compromise of an artifact, step, or actor; propagation; exploitation.

## Section 3: risk factors and mitigations

- Developer workstations are a basic risk and should not be trusted as part of the build.
- Generic mitigations: patch management, dependency management, authentication and authorization, malware protection, secure SDLC, data protection, physical security, audit and monitoring, adherence to standards (OWASP Top Ten, SP 800-53, HIPAA, PCI DSS).
- Block known malicious content-serving domains by network policy; record dependencies (package name and version) in a central repository.
- Every developer system should meet a minimum baseline: patched OS and apps, unshared and protected accounts, access control when using source code management.

## Section 4: CI/CD background

- Two goals: actively defend the CI/CD pipeline and build processes; ensure the integrity of upstream sources and artifacts.
- Generate as much provenance data as possible and validate it.
- Trust requires: authentication and authorization of entities doing each activity; integrity of artifacts and repositories through signature verification; repeating that trust throughout the pipeline; verifying inputs and outputs of each build step. Table 1 lists artifacts and repositories to trust (first-party code in SCM, third-party code, artifact managers, build and package repositories).

## Section 5: integrating supply chain security into CI/CD

Prerequisites: harden the CI/CD execution environment; define roles; set granular authorizations; automate the whole pipeline (the build control plane runs at a higher trust level than build steps); define security requirements for application code, infrastructure as code, and policy and configuration code.

### 5.1 CI pipelines

- Secure build: set build policy (isolated platform, hardened build servers, approved tools, authentication and authorization), enforce it with an agent and policy engine, and generate attestation evidence at the same time. Evidence is signed by a trusted component outside developer control.
- Build attestation has four parts: environment, process (best effort), materials, artifacts. Attestations need cryptographic signing with a secure key and tamper-proof, access-controlled storage. A signed policy lists required keys and attestations.
- Pull-push on repositories: people with merge approval cannot approve their own merges. Requirements: PULL-PUSH-REQ-1 (automated checks on every change: tests, linters, integrity, security); REQ-2 (run CI only with tools whose source origin is trusted); REQ-3 (run CI in sandboxes with no network, no privilege, no secrets, or delay CI on outside-contributor PRs until a maintainer with write access approves, at the strictest setting such as "Require approval for all outside collaborators"); REQ-4 (if the SCM lacks protections, use external tools, for example OpenSSF Scorecard and OPA policies, to assess SCM settings).
- Software update systems (package managers, application updaters, library managers): signature generation can itself be attacked. The framework (TUF) should limit key-compromise impact with multiple keys and threshold trust; online keys should not be used for roles clients ultimately trust; keep online keys in an HSM and sign only if the build policy passes.
- Secure code commits: run SAST and DAST in CI/CD across all languages; enumerate and evaluate dependencies with SCA, including transitive ones to unlimited depth. COMMIT-REQ-1: evaluate code for secrets such as API tokens, show detections in dashboards, document remediation. COMMIT-REQ-2: enable push protection on all repositories; verify developer identity, enforce signed commits, and check file names.

### 5.2 CD pipelines

- DEPLOY-REQ-1: scan for secrets before deploy, even before a repository is filled with code.
- DEPLOY-REQ-2: dependency review of vulnerable versions before merging PRs.
- DEPLOY-REQ-3: only deploy container images produced by the established secure build process.
- DEPLOY-REQ-4: evidence that images were scanned and attested; newer scans give better assurance; allow or block deployment by policy.
- DEPLOY-REQ-5: periodically check release build scripts for malicious code; scan images as soon as they are built; integrate registry tools with CD.
- Case study: GitOps with Argo CD and Flux for infrastructure and application code.

## Section 6 and appendices

Summary and conclusions; Appendix A maps recommended tasks to SSDF; Appendix B justifies omitted SSDF measures.
