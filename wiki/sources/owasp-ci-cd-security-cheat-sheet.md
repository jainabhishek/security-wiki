---
title: "CI/CD Security Cheat Sheet"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living (read 2026-12-16)
source_url: https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html
source_path: raw/owasp-ci-cd-security-cheat-sheet.md
source_id: S068
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living document as read on 2026-12-16 (mentions TLS 1.3 with X25519MLKEM768)
models: []
as_of:
status:
superseded_by: []
tags: [ci-cd, owasp, secrets, least-privilege, oidc, cheat-sheet]
---

# CI/CD Security Cheat Sheet

> OWASP's practical checklist for securing a CI/CD pipeline: source control settings, pipeline hosts, secrets, identities, third-party code, integrity, and logging.

## Summary

The cheat sheet states that CI/CD steps often run with high-privilege identities, so an attack on the pipeline does large damage. It lists the OWASP Top 10 CI/CD risks (CICD-SEC-1 to CICD-SEC-10) and gives controls in seven areas: secure configuration, IAM (secrets, least privilege, identity lifecycle), third-party code, integrity, and monitoring. The secrets section is the most detailed. It ranks three ways to deliver a secret: stored in CI/CD tooling, fetched from a secrets manager with short-lived OIDC credentials, or kept out of CI/CD entirely (the recommended way). It is a living document; this page records what it said on 2026-12-16.

## Key points

- Source control: no auto-merge, required reviews that cannot be bypassed, protected branches, signed commits, MFA, limited forking, limited power to make a repository public.
- Pipeline: isolated build nodes, TLS 1.2 or higher (prefer TLS 1.3 with `X25519MLKEM768`), IP limits, CI config outside the built repository where possible, no Docker `--privileged`, manual approval before production.
- Secrets: never in code or CI config; scan with `gitleaks` or `git-secrets`; use short-lived credentials; prefer OIDC federation over static keys; separate "may exchange token" from "may read secret".
- Best option: the pipeline does not handle runtime secrets. The deployed service gets its own through a platform identity.
- Identity inventory fields: owner, identity provider, last used, last updated, granted permissions, permissions used.
- Dependencies: pin versions, check hashes through lock files, enforce the lock file, use one private feed and scoped names to block dependency confusion.
- Sealed Secrets ciphertext in Git history is long-lived; rotate the underlying secrets.

## Practical takeaways

1. Turn on branch protection with required reviews on every repository. Block bypass for admins where you can.
2. Replace long-lived cloud keys in CI with OIDC federation. Give the CI role only the rights the job needs.
3. Run `gitleaks` in a pre-commit hook and in CI.
4. Keep a table of CI/CD secrets with owner, purpose, and rotation date. Rotate on a schedule.
5. Build with isolated, short-lived runners. Do not use `--privileged` containers.
6. Enforce lock files (`npm ci`, `pip install --require-hashes`) in CI.
7. Limit who can install CI plug-ins. Review each one like a software purchase.
8. Send CI audit logs to a central store. Never log secrets.
9. Run Legitify against your GitHub or GitLab organization to find misconfiguration.

## Entities

[[owasp]] · [[nist]] · [[cisa]] · [[sigstore]] · [[github]]

## Concepts

[[ci-cd-security]] · [[secrets-management]] · [[repository-access-control]] · [[dependency-management]] · [[signing-and-provenance]] · [[software-supply-chain-security]] · [[secure-development-lifecycle]]

## Notable claims & data

- The risk IDs CICD-SEC-1 to CICD-SEC-10 come from the OWASP Top 10 CI/CD Security Risks project.
- TLS guidance names the hybrid key exchange `X25519MLKEM768`.
- The sheet does not give measurements. It is consensus guidance.

## Connections

- Secrets details match [[owasp-secrets-management-cheat-sheet]].
- GitHub-specific controls: [[github-secure-use-reference]].
- Workflow trigger risks: [[github-keeping-github-actions-workflows-secure-part-1]] and [[github-keeping-github-actions-workflows-secure-part-2]].
- Real incident of the poisoned-pipeline class: [[github-trivy-ecosystem-supply-chain-temporarily-compromised]].
