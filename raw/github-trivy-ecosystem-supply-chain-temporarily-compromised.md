# Trivy ecosystem supply chain temporarily compromised (GHSA-69fq-xp46-6x23, CVE-2026-33634) — Aqua Security (raw capture)

> Source: https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23
> Publisher: Aqua Security (GitHub Security Advisory) · Date: 2026-03-21 (advisory page shows "Mar 21, 2026"; CVE-2026-33634, severity Critical, CWE-506 Embedded Malicious Code)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase; the long list of SHA-256 indicators is not copied).

## Affected packages

| Package | Affected | Patched |
|---|---|---|
| `aquasecurity/setup-trivy` (GitHub Action) | < 0.2.6 | 0.2.6 |
| `aquasecurity/trivy-action` (GitHub Action) | < 0.35.0 | 0.35.0 |
| `github.com/aquasecurity/trivy` (Go) | = 0.69.4 | 0.69.3 |

## Summary

- On 2026-03-19 an attacker used compromised credentials to publish a malicious Trivy v0.69.4 release, force-push 76 of 77 version tags in `trivy-action` to credential-stealing malware, and replace all 7 tags in `setup-trivy` with malicious commits.
- On 2026-03-22 an attacker published malicious `aquasec/trivy` v0.69.5 and v0.69.6 Docker Hub images.

## Exposure windows (UTC)

- `trivy` v0.69.4: 2026-03-19 18:22 to about 21:42 (about 3 hours). The malicious tag was pushed at about 17:43.
- `trivy-action`: 2026-03-19 about 17:43 to 2026-03-20 about 05:40 (about 12 hours).
- `setup-trivy`: 2026-03-19 about 17:43 to about 21:44 (about 4 hours).
- Docker Hub v0.69.5 and v0.69.6: 2026-03-22 15:43 to 2026-03-23 about 01:40 (about 10 hours).

## Who is affected

- Trivy binaries or images v0.69.4 (or "latest" during the window), from GitHub, Deb, RPM, GHCR, ECR public, Docker Hub; images v0.69.5 and v0.69.6 from Docker Hub.
- Not affected: v0.69.3 or earlier; images referenced by digest; binaries built from source; the official Homebrew formula (builds from source). A custom tap (`aquasecurity/homebrew-trivy`) was compromised but is not in the docs.
- v0.69.3 is protected by GitHub immutable releases (enabled 2026-03-03). v0.69.2 predates immutable releases but can be checked through Sigstore signatures.
- The malicious code was never committed to the Trivy main branch. It was fetched and built on the runner, and committed to a v0.70.0 branch with no tag or release.
- `trivy-action`: affected if you used any tag 0.0.1 to 0.34.2, `version: latest` explicitly during the window, or a SHA pin before 2025-04-09 (before PR 456 pinned `setup-go`; such a pin got a safe action but a malicious `setup-trivy`). Not affected: tag 0.35.0 (immutable release, enabled 2026-03-04) or a SHA pin to a safe commit after 2025-04-09.
- `setup-trivy`: affected if you used any version without pinning. Not affected if you pinned a safe SHA.

## Root cause

- Continuation of an attack that began in late February 2026. After the first disclosure on 2026-03-01 the team rotated credentials, but not atomically. The attacker may have used a valid token to take newly rotated secrets during the rotation window of a few days.

## Attack details

- v0.69.4: the attacker pushed commit `1885610c` that swapped the `actions/checkout` reference to an imposter commit `70379aad`. That commit held a composite action that downloaded malicious Go source from a typosquatted domain. The attacker also added `--skip=validate` to goreleaser, then tagged `v0.69.4`. The build shipped through GHCR, ECR Public, Docker Hub (`0.69.4` and `latest`), deb/rpm, and `get.trivy.dev`. A v0.70.0 release attempt was stopped.
- `trivy-action`: 76 of 77 tags force-pushed to commits that put an infostealer in `entrypoint.sh`. It runs before the real scan. It dumps `Runner.Worker` memory through `/proc/<pid>/mem`, sweeps 50+ file paths (SSH keys, AWS/GCP/Azure credentials, Kubernetes tokens, Docker configs, `.env` files, database credentials, crypto wallets), encrypts data with AES-256-CBC plus RSA-4096, and sends it out. If exfiltration fails and `INPUT_GITHUB_PAT` is set, it creates a public `tpcp-docs` repository in the victim account and uploads the data as a release asset.
- `setup-trivy`: all 7 tags (v0.2.0 to v0.2.6) force-pushed to malicious commits, with the same stealer in a "Setup environment" step. Removed within about 4 hours; v0.2.6 recreated safely; v0.2.0 to v0.2.5 not restored.
- v0.69.5 and v0.69.6: pushed straight to Docker Hub with separately stolen Docker Hub credentials, with no GitHub tags. Aqua removed them and reset `latest` to 0.69.3.

## Recommended actions

- Safe versions: Trivy v0.69.2 or v0.69.3; `trivy-action` v0.35.0; `setup-trivy` v0.2.6.
- Old `trivy-action` tags 0.0.1 to 0.34.2 were deleted. GitHub treated the attacker's force-push as immutable releases, so those names cannot be reused. New `v`-prefixed tags (`v0.0.1` to `v0.34.2`) point to the original commits. Three tags (`v0.0.10`, `v0.34.1`, `v0.34.2`) are not restored.
- Rotate every secret that a compromised version could reach. Audit Trivy versions pulled. Audit workflow references and run logs from 2026-03-19 to 2026-03-20. Search your GitHub organization for repositories named `tpcp-docs` (prefix `tpcp-docs-`; release tag `data-<timestamp>`). Pin Actions to full SHA hashes.

## How to verify

- Binary: download the archive and its `.sigstore.json` bundle, run `cosign verify-blob` with `--certificate-identity-regexp 'https://github\.com/aquasecurity/'` and `--certificate-oidc-issuer 'https://token.actions.githubusercontent.com'`, then check the signing time in the bundle (v0.69.2 was signed 2026-03-01, before the attack).
- Image: `cosign verify --new-bundle-format ghcr.io/aquasecurity/trivy:0.69.2`, then read Rekor `IntegratedTime` for the digest (all 2026-03-01).

## Indicators of compromise

- SHA-256 hashes for every v0.69.4 binary and package, and image digests for 0.69.4, 0.69.5, 0.69.6 (full lists on the advisory page).
- Network: C2 host `scan.aquasecurtiy.org` (typosquat) and IP `45.148.10.212`.
