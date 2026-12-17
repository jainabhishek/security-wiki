---
title: "SP 800-204D, Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ramaswamy Chandramouli, Frederick Kautz, Santiago Torres-Arias
date: 2024-02-12
source_url: https://csrc.nist.gov/pubs/sp/800/204/d/final
source_path: raw/nist-sp-800-204d-strategies-integration-software-supply.md
source_id: S084
publisher: NIST
evidence: standard
edition: NIST SP 800-204D final (February 2024)
tags: [nist, ci-cd, attestation, ssdf, devsecops]
---

# SP 800-204D, Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines

> A NIST guide that turns SSDF supply chain practices into concrete tasks for CI and CD pipelines.

## Summary

SP 800-204D targets cloud-native applications built with DevSecOps pipelines. It defines a supply chain model, separates defects from attacks by intent, and lists risk factors. It then gives requirements for CI (secure build, pull and push on repositories, software update systems, secure commits) and CD (deployment checks, GitOps). It maps each task to SSDF practices in Appendix A. It leaves SBOM and attestation formats out of scope because they still change. The guide uses numbered requirement labels, such as PULL-PUSH-REQ-3 and DEPLOY-REQ-3.

## Key points

- Build attestation has four parts: environment, process (best effort), materials, and artifacts. A trusted component outside developer control signs the evidence. Storage must be tamper-proof.
- PULL-PUSH-REQ-3: run CI on outside-contributor pull requests either in a sandbox with no network, privileges, or secrets, or only after approval by a maintainer with write access ("Require approval for all outside collaborators").
- PULL-PUSH-REQ-4: use tools such as OpenSSF Scorecard to assess source management settings.
- Merge approvers cannot approve their own merges.
- COMMIT-REQ-1 and COMMIT-REQ-2: check code for secrets, and enable push protection on all repositories, with signed commits.
- Online signing keys should not be used for roles that clients ultimately trust; keep them in an HSM.
- DEPLOY-REQ-3: deploy only container images built by the secure build process. DEPLOY-REQ-4: require evidence of a recent vulnerability scan.
- The guide says SBOMs alone cannot do vulnerability management; they list components to focus on.
- Developer workstations should not be trusted as part of the build.

## Practical takeaways

- Set fork pull request workflows to require approval for all outside collaborators.
- Make CI sign build evidence from a component that developers cannot edit.
- Turn on push protection for every repository and require signed commits on protected branches.
- Make the deploy step admit only images that came from your build and have a recent scan attestation.
- Run OpenSSF Scorecard against your repositories.

## Entities

[[nist]], [[nist-ssdf]], [[openssf-scorecard]], [[slsa]].

## Concepts

[[ci-cd-security]], [[software-supply-chain-security]], [[signing-and-provenance]], [[secrets-management]], [[sbom]], [[secure-development-lifecycle]], [[repository-access-control]].

## Notable claims & data

- Evidence label `standard`: NIST special publication, not mandatory for non-federal organizations.
- The guide names SOLORIGATE (SolarWinds) and Log4Shell as its examples.

## Connections

Extends [[cncf-software-supply-chain-security-best-practices-v2]] with SSDF mapping. Related: [[owasp-top-10-ci-cd-security-risks]], [[github-artifact-attestations]].
