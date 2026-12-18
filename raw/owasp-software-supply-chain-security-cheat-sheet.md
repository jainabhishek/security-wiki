# Software Supply Chain Security — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living page (no byline date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed paraphrase).

## Introduction

- Software always sits inside a software supply chain (SSC). The page quotes NIST SP 800-204D: a collection of steps that create, transform, and assess software artifacts.
- Components named: IDEs and editors, internal source code, third-party libraries, version control systems (VCS), build tools (Maven, Rake, make, Grunt), CI/CD software (Jenkins, CircleCI, TeamCity), configuration management (Ansible, Puppet, Chef), package managers (pip, npm, Composer).
- One flaw in one component, such as a vulnerable dependency or a misconfigured VCS, can put the whole chain at risk.

## Overview of Threat Landscape

- Threats named: dependency confusion, compromise of an upstream provider, theft of code-signing certificates, CI/CD exploits.
- Four categories, taken from Google's supply-chain threat categories:
  - Source code threats: VCS exploits, malicious or vulnerable code entering the codebase, building from an unauthorized branch.
  - Build environment threats: build cache poisoning, a compromised privileged build account, publishing from an untrusted source.
  - Dependency related threats: vulnerable or compromised direct and transitive dependencies.
  - Deployment and runtime threats: a compromised privileged CI/CD account, misconfiguration, deployment of compromised binaries.
- Attackers need not be sophisticated if the target has weak practices. Threats spread across the consumer-supplier chain. Examples cited: SolarWinds (2020) and Codecov (2021).

## Mitigations and Security Best Practices

### General

- Implement strong access control: least privilege, separation of duties, MFA, credential rotation.
- Logging and monitoring: log authentication attempts and configuration changes in VCS, build tools, delivery, artifact repositories, and runtime. Logs must be monitored; a central SIEM or log aggregator is preferred.
- Leverage security automation: SAST, DAST, SCA, container image scanners. Automation does not replace manual review.

### Mitigating Source Code Threats

- Peer reviews before merge, by reviewers who know the technology and secure coding. Look for accidental flaws and for deliberately malicious code.
- Secure config of version control: use protected branches and merge policies; apply access control and logging.
- Secure development platform: endpoint security on developer systems, threat assessments, only trusted and vetted tools and plugins.

### Mitigating Dependency Threats

- Assess suppliers before adoption. For open source, the page lists OpenSSF component-evaluation questions: Is the project maintained, popular, mature? Is this a release version, not alpha or beta? Enough maintainers? Does it keep its own dependencies updated? Test coverage including security rules? Documentation on secure use? A documented vulnerability reporting process, with timely fixes? License fit?
- Understand and monitor dependencies: use SBOMs, produced and consumed automatically in CI/CD. Monitor for known vulnerabilities with OWASP Dependency-Check or retire.js, and watch NVD, OSV, and the CISA KEV catalog.
- SAST can also run on open-source components. Results need manual verification (false positives and negatives).
- Lockfile and version pinning: pin dependencies to versions already verified, for example with `package-lock.json`.

### Build Threats

- Inventory build tools, versions, and plugins automatically; monitor them for vulnerabilities.
- Harden build tools: segregated networks, DLP against exfiltration, remove unused services, keep pipeline configuration in version control.
- Enforce code signing: consumers accept only signed components and check signatures. Signers must harden the signing infrastructure. New text on post-quantum migration: keep trusted keys and allowed algorithms updatable; deploy and test verification before switching signers; require the new policy for new releases; for older artifacts, re-sign a known-good copy or allow its digest until a set expiry. Migration covers the whole verification chain (certificate issuance, transparency logs, timestamping, trust-root distribution). References: NIST CSWP 39 section 5.3, Sigstore client spec, TUF key management.
- Use a private artifact repository. Review artifacts before they enter it, and make sure it cannot be bypassed.
- Keep build scripts and CI/CD config in source control, so reviews and merge rules apply.
- Verify provenance: SLSA 1.0 defines provenance as verifiable information about where, when, and how an artifact was produced. The build platform, not a developer machine, should generate it. It must be hard to forge and link the artifact to the builder.
- Ephemeral, isolated builds in VMs or containers, destroyed after the build, to stop cache poisoning.
- Limit user-controllable build parameters.

### Deployment and Runtime Threats

- Scan the final build binary (binary composition analysis) for exposed secrets, unauthorized components, and integrity. Suppliers and consumers should both do it.
- Monitor deployed software for new vulnerabilities across code dependencies, container images, web servers, and OS components.

## References

NIST SP 800-204D; NSA/ESF "Securing the Software Supply Chain: Recommended Practices Guide for Developers"; SLSA 1.0 requirements; Google supply-chain threat and safeguard docs.
