# Software Supply Chain Security Best Practices v2 — CNCF TAG Security (raw capture)

> Source: https://tag-security.cncf.io/blog/software-supply-chain-security-best-practices-v2/
> Pages read: https://tag-security.cncf.io/blog/software-supply-chain-security-best-practices-v2/ (announcement post); https://raw.githubusercontent.com/cncf/tag-security/93450ff2a67d63562d56fdc9f336965bf1615863/community/working-groups/supply-chain-security/supply-chain-security-paper-v2/SSCBPv2.md (the v2 paper, about 1,250 lines; scope, introduction, persona guidance, concepts, and the headings and key sections of Source Code, Materials, Build Pipelines, and Artifacts read in full or in part; Deployments and Distribution sections skimmed by heading)
> Publisher: CNCF TAG Security · Date: 2024-11-08 (post by Marina Moore)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).

## Announcement post

- Cites Juniper Research: supply chain attacks cost over $45 billion in 2023, projected above $80 billion by 2026.
- TAG Security keeps a catalog of known supply chain compromises.
- v2 follows the first white paper (cited by NIST SSDF). Changes: personas (which readers should read which parts), updated recommendations, more mature attestation and SBOM tooling, VEX discussion, audit data handling, cryptographic proof that steps (such as tests) ran, and less build-system detail (moved to a Software Factory white paper).

## Paper: scope and introduction

- Out of scope: supply chain threat modeling, hardware supply chain, deciding policy, application security, root-of-trust management, monitoring, governance, zero trust, incident response, compliance.
- Introduction cites Verizon DBIR 2024: supply chain attacks grew 68 percent year over year; some vendors claim growth up to 200 percent. Examples named: Log4j, NotPetya, SolarWinds.
- Non-goals: no tool-specific configuration, no risk-assessment procedure, not a complete fix.

## Persona guidance (Part 1)

- Developer, where to start: keep dependencies current (accept automated PRs, run `npm audit` or equivalent, update base images and workstations).
- Developer, then: choose libraries and base images (minimize dependencies and publishers, check update and patch cadence, signed attestations, follow S2C2F, watch for dependency confusion, typosquatting, recursive dependencies); protect source (sign commits and pushes, 2FA, access-log review, workstation hygiene); protect the build (audit, scanning in CI/CD, automated tests, shared secure workflows with minimal permissions, container isolation, minimal build environments, SLSA, reproducible builds); support downstream (VEX, EPSS, signed attestations, SBOMs, provenance).
- Other personas: producer security team, CISO, ops and platform teams (observability, policy enforcement), consumer security team (verify integrity and authenticity), end user.

## Concepts (Part 2)

Metadata (SBOM, VEX, attestations), policy, testing, zero trust, root of trust. SBOM formats named: SPDX and CycloneDX.

## Best practices reference (Part 3), by stage

### Source code

- Declare protected repository namespaces; authenticate and monitor repository activity.
- Enforce independent two-party review: the author cannot approve; at least two independent people, one with write access to the branch; reviewers need equal or greater expertise.
- Record source-policy verification as attestations so CI can check them before a build (SLSA source track work ongoing).
- Prevent committing secrets: use tools such as git-secrets or trufflehog in pre-commit, pre-receive or update hooks, or CI.
- Automate security scanning and testing; contribution policies; roles by function.
- Enforce MFA on repositories; use SSH keys; use short-lived credentials for machine and service access.

### Materials (dependencies)

- Second and third-party risk management; verify third-party artifacts and libraries; require SBOMs and VEX from suppliers; track dependencies between open source components; build libraries from source where possible.
- Trusted package managers and repositories: if you host your own, restrict build machines to pull only from them; for external repositories check signatures and use an allowlist. Highly regulated environments should minimize public ingestion and rely on reproducibility.
- Generate an immutable SBOM when rebuilding; scan for vulnerabilities; manage licenses; run software composition analysis on ingested software.

### Build pipelines

- Enforce policy as supply-chain policy, with metadata checked cryptographically. in-toto defines a layout and signed link files; SLSA uses in-toto attestations with levels; Open Policy Agent evaluates metadata.
- Validate environments and dependencies before use (checksums, signatures, pinned Git commit hashes, digests), and again on the build worker.
- Validate build-worker runtime security with seccomp, AppArmor, SELinux; restrict debugger, device, and network capabilities; send findings to a SIEM.
- Reproducible builds: lock and verify external requirements, remove non-determinism, record the build environment, automate environment creation, build on different infrastructure and compare signatures.
- Automation: pipeline defined as code; standardized pipelines; secured orchestration platform; single-use build workers.
- Controlled environments: minimal network connectivity for the pipeline; separate duties per build worker; pass in environment and commands; write output to separate secured storage.
- Access: change pipelines only through pipeline-as-code; define roles; offline root of trust; short-lived workload certificates; monitor for malicious behavior; sign every step.

### Artifacts

- Validate signatures from each step; extra artifact checks and policy.
- Use TUF to manage artifact signing, a store for in-toto metadata, and distribute in-toto metadata with TUF.
- Limit which artifacts each party may certify; rotate and revoke private keys; use an OCI-compliant container registry.

### Deployments and distribution

- Clients must verify artifacts and metadata and the freshness of files (air-gapped deployment; admission controller or deployment gate).
- Use The Update Framework (TUF); run continuous vulnerability scanning.
- The paper ends with an example secure supply chain.
