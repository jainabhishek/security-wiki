# CI/CD Security Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living document (no date on page; read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## Introduction and background

- Goal: practical guidance to cut risk in CI/CD pipelines. The sheet focuses on securing the pipeline itself.
- CI = build and test automation. Continuous delivery promotes built code to staging or higher with extra automated tests. Per NIST SP 800-204C, delivery needs a manual push to production; deployment automates that step.
- CI/CD enlarges the attack surface. Steps often run with high-privilege identities, so damage potential is high. Examples cited: the Codecov and SolarWinds breaches.
- Risk list: OWASP Top 10 CI/CD Security Risks: CICD-SEC-1 Insufficient Flow Control Mechanisms; -2 Inadequate Identity and Access Management; -3 Dependency Chain Abuse; -4 Poisoned Pipeline Execution (PPE); -5 Insufficient PBAC (Pipeline-Based Access Controls); -6 Insufficient Credential Hygiene; -7 Insecure System Configuration; -8 Ungoverned Usage of Third-Party Services; -9 Improper Artifact Integrity Validation; -10 Insufficient Logging and Visibility.

## Secure configuration

- Do not rely on vendor defaults. Do not change settings without understanding them. Use change management. Patch and inventory the operating systems, container images, and web servers under CI/CD tools. Harden with CIS Benchmarks or STIGs.

### Secure SCM configuration

- Avoid auto-merge rules (GitLab, GitHub, Bitbucket).
- Require reviews before merge, and make sure the review cannot be bypassed.
- Use protected branches. Require signed commits. Enable MFA.
- Weigh the risk of ephemeral contributors; limit external contributions and their permissions.
- Avoid default permissions for users and roles. Restrict forking of private or internal repositories. Limit the ability to make a repository public.
- Tool named: Legitify (open source, by Legit Security) scans GitHub and GitLab for these misconfigurations.

### Pipeline and execution environment

- Build in isolated nodes (Jenkins controller isolation example).
- SCM to CI/CD traffic: TLS 1.2 or higher; prefer TLS 1.3 with `X25519MLKEM768`.
- Restrict access by IP when possible.
- Store the CI config file outside the repository it builds, if feasible. If it lives with the code, review it before approving any merge request.
- Enable logging. Add SAST, DAST, and IaC scanning to the pipeline.
- Require manual approval before production deployment.
- Avoid the Docker `--privileged` flag in pipeline steps (cites an NCC Group write-up of 10 real CI/CD compromises).
- Keep pipeline configuration under version control. Enforce MFA.

## IAM

### Secrets management

- Never hard-code secrets in repositories or CI/CD config. Use `gitleaks` or `git-secrets` to detect them. Prevent commits first, then monitor. Remove secrets from Docker images and binaries. Encrypt at rest. Do not print secrets to the console, logs, or shell history (`~/.bash-history`). Secret stores named: HashiCorp Vault, AWS Secrets Manager, AKeyless, CyberArk.
- Reduce impact of theft: temporary credentials or one-time passwords, IP or other restrictions.
- Where a secret lives:
  - In CI/CD tooling (GitHub secrets, GitLab repository secrets, Azure DevOps variable groups, Jenkins credentials): the jobs and project maintainers can reach it. Limit blast radius (no high-value, long-term, or wide-scope credentials; never share across admins); review who can view or change secrets; make sure forks or copied job definitions do not copy secrets; rotate on a schedule; document each secret's purpose and owner.
  - In a secrets manager: avoid static bootstrap credentials. Authenticate runners with short-lived OIDC tokens through workload identity federation, and exchange them for short-lived credentials. Separate the right to exchange a token from the right to read specific secrets. Issue ephemeral credentials with short TTL leases. Stopping a runner does not revoke issued credentials; they expire by lease or must be revoked. Keep caller attribution (user, trigger, or commit) in token claims.
  - Not touched by CI/CD at all (the recommended approach): the pipeline deploys with a platform identity (Kubernetes service account or cloud IAM role), and the service fetches its own secrets at run time.
- Pipeline-created secrets: register them with a secrets manager, or commit asymmetrically encrypted secrets to Git (GitOps). Example: Sealed Secrets, where `kubeseal` encrypts a Kubernetes Secret into a `SealedSecret` with the cluster public key; use environment-specific keys. Sealed Secrets wraps an AES-256-GCM session key with RSA-OAEP. Treat ciphertext in Git history as long-lived: restrict read access and rotate the underlying secrets.
- Logging of secret access: alert on anomalous secret reads, unexpected outbound requests, and attempts to dump secrets to logs. Set audit-log retention by investigation and legal needs.

### Least privilege

- Apply to three areas: secrets used in steps; access one pipeline or step has to other resources (PBAC); the OS user that runs the pipeline.
- Deny by default. Give each identity the minimum rights (for AWS: only the needed operations on the needed resources). Do not share credentials across pipelines of different sensitivity. Do not run pipelines as root.

### Identity lifecycle management

- Joiner phase: central IdP, no local or shared accounts, no self-provisioning, only organization-controlled email domains.
- Keep an inventory of identities with owner, identity provider, last used, last updated, granted permissions, and permissions actually used. Remove forgotten identities.

## Managing third-party code

### Dependency management

- Dependency chain abuse: dependency confusion, typosquatting, maintainer account takeover.
- Mitigation: make dependency references immutable; pin versions; verify hashes through lock files (`package-lock.json`, `Pipfile.lock`); enforce the lock file. Prefer private repositories and a single private feed. Use scoped npm packages, NuGet ID prefixes, or similar. Commit control files such as `.npmrc`.

### Plug-in and integration management

- Treat plug-ins like software acquisition. Only a few users may install them. Vet: vendor reputation, security history, popularity, maintenance, config changes that weaken security (such as opening ports), your ability to run it. Keep plug-ins patched and remove unused ones.

## Integrity assurance

- Require signed commits in the SCM. Verify package hashes. Use code signing (Sigstore, Signserver), knowing that signing processes can be attacked (NIST, Security Considerations for Code Signing). The in-toto framework can add integrity checks.

## Visibility and monitoring

- Log in a parseable format (JSON or syslog). More logging is not always better: watch cost and never log passwords, tokens, or API keys. Send logs to a central system or SIEM, tune alerts, and expect false positives and false negatives.

## References

CISA, NSA, ODNI: Securing the Software Supply Chain, Recommended Practices for Developers; NIST: Security Considerations for Code Signing.
