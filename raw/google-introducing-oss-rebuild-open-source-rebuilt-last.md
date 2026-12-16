# Introducing OSS Rebuild: Open Source, Rebuilt to Last — Google Open Source Security Blog (raw capture)

> Source: https://blog.google/security/introducing-oss-rebuild-open-source/
> Publisher: Google (Open Source Security Team, GOSST) · Date: 2025-07-21
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; the manifest listed WebFetch, but curl returned the whole post; condensed paraphrase).

Author: Matthew Suozzo.

## What OSS Rebuild is

A project to strengthen trust in package ecosystems by reproducing upstream artifacts. Parts:
- Automation that derives declarative build definitions for existing PyPI (Python), npm (JS/TS), and Crates.io (Rust) packages.
- SLSA Provenance for thousands of packages, meeting SLSA Build Level 3 with no publisher action (Google's claim).
- Build observability and verification tools for vulnerability management workflows.
- Infrastructure definitions so an organization can run its own instance to rebuild, generate, sign, and distribute provenance.

## Challenges (as Google frames them)

- Open source components make up 77% of modern applications (citing the 2024 Open Source Security and Risk Analysis report) and are valued above $12 trillion (citing a Harvard Business School study).
- Attacks on widely used packages erode trust. Existing efforts (OpenSSF Scorecard, PyPI Trusted Publishers, npm provenance) each cover one part of the problem and often shift work to maintainers.

## Aim and method

- Make package consumption as transparent as using a source repository. The platform uses a declarative build process, build instrumentation, and network monitoring, inside the SLSA Build framework.
- It follows the hosted-infrastructure model of OSS-Fuzz.
- Method: automation and heuristics find a candidate build definition and rebuild the package. The rebuild is compared "semantically" with the upstream artifact. Both are normalized to remove noise that breaks bit-for-bit comparison (for example archive compression). If the package reproduces, OSS Rebuild publishes the build definition and result as SLSA Provenance.
- If automation fails, a manual build specification can be contributed.
- Google reports early experiments in which language models read natural-language build documentation to reproduce packages, with limited human help, even on complex builds.

## What it helps detect

- Unsubmitted source code: published packages with code that is not in the public repository do not get an attestation. Example cited: solana/webjs (2024).
- Build environment compromise: standard minimal build environments with monitoring. Example cited: tj-actions/changed-files (2025).
- Stealthy backdoors: unusual behavior during builds. Example cited: xz-utils (2024).

## Uses

- Enterprises: enrich metadata without a custom registry; add build observability to SBOMs; speed up vulnerability response by vendoring, patching, and re-hosting upstream packages from verifiable build definitions.
- Maintainers: independent verification of build integrity; attestations for historical releases; less need to treat CI as security-critical, since the rebuild is separate.

## Commands shown

- Install the CLI: `go install github.com/google/oss-rebuild/cmd/oss-rebuild@latest`
- Fetch provenance: `oss-rebuild get cratesio syn 2.0.39`
- List rebuilt versions: `oss-rebuild list pypi absl-py`
- Rebuild locally: `oss-rebuild get npm lodash 4.17.20 --output=dockerfile | docker run $(docker buildx build -q -)`
- Code: github.com/google/oss-rebuild.
