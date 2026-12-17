# Artifact attestations — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/actions/concepts/security/artifact-attestations
> Publisher: GitHub Docs · Date: living page (read 2026-12-16)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). Only this concepts page was read; the how-to pages it links to were not fetched.

## Overview

- Artifact attestations create provenance and integrity guarantees for the software you build. GitHub calls them "unfalsifiable". Consumers can verify where and how the software was built.
- An attestation is a cryptographically signed claim. It contains: a link to the workflow that made the artifact; the repository, organization, environment, commit SHA, and triggering event; and other data from the OIDC token used to establish provenance.
- You can also attach an SBOM, so consumers see the open source dependencies used in the build.

## SLSA levels

- Artifact attestations alone give SLSA v1.0 Build Level 2. This links the artifact to its build instructions.
- To reach SLSA v1.0 Build Level 3, run the build in a reusable workflow shared across the organization. Reusable workflows isolate the build process from the calling workflow. A separate GitHub page describes this.

## How GitHub generates them

- GitHub uses Sigstore.
- Public repositories use the Sigstore Public Good Instance. A copy of the Sigstore bundle is stored with GitHub and also written to a public, immutable transparency log.
- Private repositories use GitHub's own Sigstore instance. It runs the same code as the public instance, but has no transparency log and federates only with GitHub Actions.

## What to sign

- Sign: releases that people will verify with `gh attestation verify ...`; binaries people run; packages people download; manifests that hold hashes of detailed contents.
- Do not sign: frequent builds made only for automated tests; single files such as source code, documentation, or embedded images.
- Generating attestations gives no benefit unless someone verifies them.

## Verifying

- Consumers verify with the GitHub CLI and can enforce policies using the provenance data.
- Warning in the docs: an attestation is not a guarantee that an artifact is secure. It links to the source code and build instructions. You must define policy criteria, evaluate them, and decide on risk.
