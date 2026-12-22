---
title: Signing and provenance
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [slsa, sigstore, provenance, attestations, signing]
---

# Signing and provenance

> Signed records that say who built an artifact, from which source, on which system, so a consumer can check the claim before it runs the artifact.

## Definition

**Signing** binds an artifact or a statement to a key or an identity. **Provenance** is verifiable information about where, when, and how something was produced, as the OWASP cheat sheet quotes from SLSA 1.0 ([[owasp-software-supply-chain-security-cheat-sheet]]). An **attestation** is a signed statement about an artifact. A provenance attestation is the most common kind. An SBOM can be another ([[github-artifact-attestations]]).

SLSA v1.2 (status Approved, released 2025-11-24, backwards compatible with v1.1) defines two tracks ([[slsa-specification-v1-2]], [[slsa-announcing-slsa-v1-2]]):

- **Build Track.** L0 none. L1 provenance exists. L2 a hosted platform signs the provenance. L3 a hardened platform isolates builds and keeps the signing key away from build steps ([[slsa-specification-v1-2]]).
- **Source Track** (new in v1.2). L1 version control. L2 preserved history and source provenance. L3 enforced technical controls. L4 two trusted persons agree to each change on a protected branch: the author plus one reviewer, or two reviewers ([[slsa-specification-v1-2]]).

A Build Environment Track and a Dependency Track are still in development ([[slsa-announcing-slsa-v1-2]]).

Sigstore provides the signing and the public transparency log that GitHub, npm, and others use ([[github-artifact-attestations]], [[npm-trusted-publishing-npm-packages]]).

## Why it matters

Signing and provenance answer two questions after a compromise: did this artifact come from the build I expect, and did someone change it later?

- **The Trivy incident showed both sides.** Aqua reports that mutable tags let one force-push change what every workflow ran. Releases under GitHub immutable releases (v0.69.3, `trivy-action` 0.35.0) were not affected. The advisory shows how to check older signed releases with `cosign verify-blob`, using the Sigstore bundle and the expected workflow identity and OIDC issuer ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **Attackers use gaps between source and artifact.** GitHub lists the gap between source and published artifacts as a trait of the Shai-Hulud campaign. GitHub tells maintainers to compare published artifacts with source, or to require build attestations ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- **Trusted publishing is not provenance.** PyPI says Trusted Publishing does not prove that code is safe. It does not cover changes before or after the build. Attestations address those ([[pypi-trusted-publishers-security-model-considerations]]).
- **SLSA maps threats to controls.** SLSA gives examples: SolarWinds is answered by higher Build levels. Codecov is answered by provenance that shows the artifact was not built from the claimed source. A change that skips review is answered by Source L4 two-party review ([[slsa-specification-v1-2]]).
- **Official lists cite it.** OWASP's CI/CD risk CICD-SEC-9, improper artifact integrity validation, tells teams to verify commit signatures, use in-toto, SLSA, and Sigstore, and verify hashes of third-party resources ([[owasp-top-10-ci-cd-security-risks]]). OWASP Top 10:2025 A08 asks for signatures on software and data ([[owasp-top-10-2025]]).

## What to do

1. **Sign and attest every release artifact in CI.** Add attestation generation to the release workflow. GitHub says attestations alone give SLSA v1.0 Build Level 2 ([[github-artifact-attestations]]). Sign releases, binaries, packages, and manifests that carry hashes. Do not sign frequent test builds ([[github-artifact-attestations]]).
2. **Verify at the point of use.** Add `gh attestation verify` to deploy steps and install scripts, and fail on a bad result. Attestations without verification give no benefit ([[github-artifact-attestations]]). Check the signing identity and OIDC issuer, not only the signature ([[owasp-npm-security-cheat-sheet]]).
3. **Write down what a good attestation must say.** Name the expected repository, workflow, and builder ID. SLSA advises a map of trusted builder IDs to the maximum Build level. Check the `subject` digest and `predicateType` ([[slsa-specification-v1-2]]).
4. **Aim for Build L2 first, then L3.** For L3 on GitHub, build in one shared reusable workflow that the platform team owns ([[github-artifact-attestations]]). Ask your CI vendor for proof of isolation (ephemeral builds, signing key outside build steps) before you claim L3 ([[slsa-specification-v1-2]]).
5. **Turn on immutable releases.** A published release locks its tag and assets, and GitHub makes a release attestation. Create a draft, attach all assets, then publish. Fix problems by publishing a new version ([[github-immutable-releases]]).
6. **Publish packages with provenance.** npm trusted publishing from GitHub Actions or GitLab CI/CD creates provenance automatically for a public repository and a public package. It is not created for CircleCI ([[npm-trusted-publishing-npm-packages]]). On PyPI, add build attestations because Trusted Publishing alone does not show the package matches its source ([[pypi-trusted-publishers-security-model-considerations]]). See [[package-registry-security]].
7. **Store provenance next to the artifact and in a log.** SLSA says to bind attestations to artifacts, publish them in at least one place (such as the release, a registry sidecar, or Rekor), and keep them immutable ([[slsa-specification-v1-2]]). Private GitHub repositories get no public transparency log ([[github-artifact-attestations]]).
8. **Protect `main` and release branches for Source L4.** Block force pushes, tag moves, and tag deletes. Require two trusted persons for each change (the author plus one reviewer, or two reviewers), remove "docs only" exceptions, and deny bot accounts the right to review ([[slsa-specification-v1-2]], [[github-rulesets]]). Require signed commits on release branches ([[github-rulesets]]). See [[repository-access-control]].
9. **Have the CI platform, not a laptop, produce provenance.** Use ephemeral, isolated builds and limit user-controlled build parameters ([[owasp-software-supply-chain-security-cheat-sheet]]). NIST SP 800-204D asks for a trusted component outside developer control to sign build evidence, and for tamper-proof storage ([[nist-sp-800-204d-strategies-integration-software-supply]]).
10. **Admit only your own signed images at deploy time.** NIST SP 800-204D DEPLOY-REQ-3 says to deploy only container images built by the secure build process ([[nist-sp-800-204d-strategies-integration-software-supply]]). The OpenSSF guide for AI assistants suggests pinning images by SHA256 digest and verifying them with `cosign` or `notation` ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).
11. **Keep signing keys offline or in an HSM.** NIST SP 800-204D says online signing keys should not serve roles that clients ultimately trust ([[nist-sp-800-204d-strategies-integration-software-supply]]).
12. **Plan for key and algorithm change.** Keep trusted keys and allowed algorithms updatable. Test verification before you switch signers. Re-sign older artifacts or allowlist their digests until a set expiry ([[owasp-software-supply-chain-security-cheat-sheet]]).
13. **Check third-party packages against a rebuild.** Try `oss-rebuild get npm <package> <version>` for packages you depend on. Treat a package with no result as unverified ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]).
14. **Remember what a signature does not prove.** A valid signature shows origin and integrity. It does not show safety, as OWASP LLM04 says about model signatures ([[owasp-top-10-llm-applications-2026]]). GitHub's docs say an attestation does not prove an artifact is secure ([[github-artifact-attestations]]).

## Evidence

- `standard`: SLSA v1.2 and NIST SP 800-204D state the levels and the requirements ([[slsa-specification-v1-2]], [[nist-sp-800-204d-strategies-integration-software-supply]]). SLSA's backward compatibility with v1.1 is the SLSA community's own statement ([[slsa-announcing-slsa-v1-2]]).
- `docs`: GitHub, npm, and PyPI pages say how their attestation and provenance features behave ([[github-artifact-attestations]], [[github-immutable-releases]], [[npm-trusted-publishing-npm-packages]]). GitHub's page describes SLSA v1.0 ([[github-artifact-attestations]]).
- `vendor-claim`: Google claims OSS Rebuild gives Build L3 provenance for thousands of packages, with no coverage numbers ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]).
- `advisory`: the Trivy signing timeline comes from Aqua's audit logs ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- No source here measures how many attacks provenance has stopped. In the Trivy case the protection came from immutable releases and SHA pins, with signatures as a way to check older releases ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).

## Tools and standards

- Standards: [[slsa]], [[nist-ssdf]], [[owasp-top-10]]. The CycloneDX attestation predicate type is `https://cyclonedx.org/bom` ([[cyclonedx-specification]]).
- Tools: [[sigstore]] (`cosign`, Rekor), [[github]] artifact attestations and immutable releases, [[openssf-scorecard]] (Signed Releases check, rated High risk) ([[scorecard-openssf-scorecard]]).
- Orgs: [[openssf]], [[google]], [[nist]].

## Related concepts

- [[software-supply-chain-security]]: the parent page.
- [[sbom]]: an SBOM can ride in an attestation.
- [[package-registry-security]]: trusted publishing creates the provenance on npm.
- [[ci-cd-security]]: the build platform is the signer and the main target.
- [[repository-access-control]]: Source Track levels are branch and review rules.
- [[secrets-management]]: OIDC replaces stored signing and publishing secrets.
- [[proof-trust-base]]: a different kind of "what you must trust" for proofs of code.

## Contradictions / open questions

- **Build L3 claims.** Google claims L3 for OSS Rebuild ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]). GitHub says L3 needs a shared reusable workflow ([[github-artifact-attestations]]). SLSA says L3 does not cover compromise of the build platform itself, such as a malicious insider ([[slsa-specification-v1-2]]). No outside check of Google's claim is in this wiki.
- **"Unfalsifiable".** GitHub calls attestations unfalsifiable. That depends on signing and verification setup ([[github-artifact-attestations]]). PyPI says tokens and OIDC tokens can still be stolen ([[pypi-trusted-publishers-security-model-considerations]]).
- **Source VSA levels.** The spec page lists `SLSA_SOURCE_LEVEL_0` to `3` in `verifiedLevels`, while the Source Track defines L1 to L4. Unresolved in the pages read ([[slsa-specification-v1-2]]). The capture read the provenance schema and the threats page only in part ([[slsa-specification-v1-2]]).
- **Private repositories.** Private repositories use GitHub's own Sigstore instance with no transparency log ([[github-artifact-attestations]]). Public repositories write to the public log. Whether this changes your risk is not covered by any source.
- **Provider gaps.** npm provenance is automatic for GitHub Actions and GitLab, not CircleCI ([[npm-trusted-publishing-npm-packages]]). The CircleCI support dates from April 2026 ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).

## Appears in

[[cisa-2026-minimum-elements-software-bill-materials]] · [[cisa-secure-software-development-attestation-form]] · [[cncf-software-supply-chain-security-best-practices-v2]] · [[cyclonedx-specification]] · [[github-artifact-attestations]] · [[github-disrupting-supply-chain-attacks-npm-github-actions]] · [[github-immutable-releases]] · [[github-rulesets]] · [[github-secure-supply-chain-consumption-framework]] · [[github-strengthening-supply-chain-security-preparing-next-malware]] · [[github-trivy-ecosystem-supply-chain-temporarily-compromised]] · [[github-what-s-coming-github-actions-2026-security]] · [[github-workflow-dependency-lockfiles]] · [[google-introducing-oss-rebuild-open-source-rebuilt-last]] · [[nist-sp-800-204d-strategies-integration-software-supply]] · [[nist-sp-800-218a-secure-software-development-practices]] · [[npm-staged-publishing-npm-packages]] · [[npm-trusted-publishing-npm-packages]] · [[openssf-concise-guide-developing-more-secure-software]] · [[openssf-principles-package-repository-security]] · [[openssf-securing-open-source-age-ai-practical-guide]] · [[openssf-security-focused-guide-ai-code-assistant-instructions]] · [[owasp-ci-cd-security-cheat-sheet]] · [[owasp-npm-security-cheat-sheet]] · [[owasp-software-supply-chain-security-cheat-sheet]] · [[owasp-top-10-2025]] · [[owasp-top-10-ci-cd-security-risks]] · [[owasp-top-10-llm-applications-2026]] · [[project-zero-fix-bug-fix]] · [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]] · [[pypi-token-exfiltration-campaign-github-actions-workflows]] · [[pypi-trusted-publishers-security-model-considerations]] · [[scorecard-openssf-scorecard]] · [[slsa-announcing-slsa-v1-2]] · [[slsa-specification-v1-2]] · [[spdx-specification-v3-0-1]]
