---
title: "Secrets Management Cheat Sheet"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living (read 2026-12-16)
source_url: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
source_path: raw/owasp-secrets-management-cheat-sheet.md
source_id: S069
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living document as read on 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [secrets, rotation, vault, detection, incident-response, owasp]
---

# Secrets Management Cheat Sheet

> OWASP's guide to storing, delivering, rotating, detecting, and recovering from the leak of secrets such as API keys, database credentials, and certificates.

## Summary

The cheat sheet covers the whole secret lifecycle. It argues for one central store with path-based least-privilege access, automated delivery, dynamic short-lived secrets, and risk-based rotation. It gives two rotation patterns (dual-credential with overlap, and orchestrated multi-step for services with a single credential). It warns that a vault TTL ends only the lease in the vault: the backing service must also stop accepting the credential. Further sections cover containers, encryption, detection (pre-commit, multiple tools, a documented response), and an incident procedure of revoke, rotate, delete, and log. CI/CD and cloud guidance live in sister sheets. The content is guidance from an open working group and is not a formal standard, so the label is `community-guide`.

## Key points

- Keep the secrets platform's own admin credentials in an independent store, and keep break-glass credentials outside it.
- Dynamic secrets limit damage: use short leases and revoke explicitly; restarting a client does not revoke.
- Rotate by risk, not by calendar. Rotate at once on suspected compromise.
- Avoid environment variables for secrets where you can. Never use Docker `ENV` or `ARG` for secrets.
- For human passwords, follow NIST SP 800-63B-4: no forced periodic change, change on evidence of compromise. Minimum length 8 with MFA, 15 without.
- Detection: standard test secrets, pre-commit hooks, two or more scanners with de-duplication.
- Incident steps: revoke, rotate (automated), delete from exposed systems, preserve who/when/last-rotation logs. Rewriting git history has costs.
- Alert and assume compromise when CI/CD credentials read a secret from an unexpected IP.

## Practical takeaways

1. Pick one secrets manager and move production secrets into it. Record owner, purpose, and next rotation date for each.
2. Replace static database and cloud credentials with dynamic, short-lease credentials where the service supports them.
3. Add a secret scanner in a pre-commit hook and in CI. Use a second scanner on a schedule and compare results.
4. Write a one-page runbook: revoke, rotate, delete, review logs, name the contact. Practice it once a year.
5. Test backup restore and break-glass access for the secrets manager twice a year.
6. Alert when a pipeline credential reads a secret from an unexpected IP address.
7. Do not inject secrets as environment variables when a mounted in-memory volume or a sidecar is possible.

## Entities

[[owasp]] · [[nist]] · [[github]] · [[aws]]

## Concepts

[[secrets-management]] · [[ci-cd-security]] · [[incident-response]] · [[agent-identity-and-credentials]] · [[secure-development-lifecycle]]

## Notable claims & data

- Minimum human password length: 8 with MFA, 15 without (cited from the Authentication Cheat Sheet).
- `detect-secrets` has signatures for about 20 secret types (as the sheet states).
- The sheet recommends AES-256-GCM or ChaCha20-Poly1305 and tells readers to plan for post-quantum migration of wrapped keys.

## Connections

- Pipeline-specific secrets guidance: [[owasp-ci-cd-security-cheat-sheet]].
- Platform scanning: [[github-push-protection]].
- Real incidents where stolen secrets led to further compromise: [[github-trivy-ecosystem-supply-chain-temporarily-compromised]] and [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
