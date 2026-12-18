# Secrets Management Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living document (no date on page; read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## 1 Introduction

Secrets include API keys, database credentials, IAM permissions, SSH keys, and certificates. Many organizations hard-code them in plain text. The sheet calls for centralized storage, provisioning, auditing, and rotation. Shared secrets across services make the source of a leak hard to find.

## 2 General secrets management

- 2.1 High availability: the secrets system sits on the critical path for startup and recovery. Use redundancy or failover sized to RTO and RPO.
- 2.2 Centralize and standardize: one store where possible. With several stores, standardize naming, authentication, and access. Document owner and purpose. Keep the secrets platform's own admin and root credentials in an independent secondary store.
- 2.3 Access control: least privilege with fine-grained path-based policies. Separate admin roles from consumer roles. Audit direct human access to production secrets; prefer automated delivery.
- 2.4 Automate: automated delivery in pipelines; dynamic secrets (ephemeral per session, short leases, explicit revocation; restarting a client does not revoke credentials); risk-based rotation (frequency by privilege, exposure, lease policy; rotate at once on suspected compromise).
  - 2.4.1 Patterns: dual-credential phased rotation (add new, migrate during bounded overlap, revoke old; for keys, keep retired keys only to decrypt or verify, and re-encrypt then destroy a compromised key); orchestrated multi-step rotation for services with one active credential (stage pending credential, update service, test, then promote; if the test fails, recover through break-glass). Sidecars and agents (Vault Agent) deliver and refresh, they do not rotate; running apps may need a reload to use new credentials.
- 2.5 Memory: reduces exposure, does not stop root, kernel, hypervisor, or side-channel attackers. C/C++: `memset_s()`, `explicit_bzero()`, `SecureZeroMemory()`. Java, .NET, Go: avoid immutable strings, use mutable byte arrays; zeroization is best effort. Use helper processes under restricted users. Disable core dumps (`RLIMIT_CORE` zero, `PR_SET_DUMPABLE`). Lock pages with `mlock()` or `VirtualLock()` (this does not stop core dumps).
- 2.6 Auditing: log access requests, approvals and rejections (identity, secret, role); creation, update, rotation, revocation; auth errors and abnormal access; admin actions and policy changes.
- 2.7 Lifecycle (NIST SP 800-57 Part 1): creation with a CSPRNG (`/dev/urandom`, `getrandom()`, `crypto.getRandomValues()`; NIST SP 800-90A Rev. 1 for DRBGs); distribution over TLS or in-memory mounts, avoid environment variables where feasible, never email or SMS; rotation (for human passwords follow NIST SP 800-63B-4 section 3.1.1.2: no periodic change, change on evidence of compromise; manage TOTP and WebAuthn by enrollment and revocation); revocation at once on compromise or decommission; expiration (a TTL in a secrets manager only ends the lease in the vault; the backing service must enforce validity or the manager must revoke).
- 2.8 TLS everywhere, mTLS for zero-trust client identity.
- 2.9 Downtime and break-glass: automated backups, restoration drills, encrypted backups, break-glass credentials in an independent store or offline, tested often.
- 2.10 Policies: approved algorithms and key lengths; for human passwords, minimum length 8 with MFA or 15 without, screen against compromised passwords, no arbitrary composition rules.
- 2.11 Metadata per secret: owner and contact, purpose and scope, type and algorithm, lifecycle timestamps (creation, last use, modification, archive, next rotation).
- 2.12 Passwordless and tokens: OIDC delegates user authentication to an IdP but does not require passwordless login or remove phishing risk. Use phishing-resistant authentication (WebAuthn). Protect issued tokens. OIDC does not replace database credentials or API keys.

## 3 CI/CD

Pointer to the CI/CD Security Cheat Sheet: keep runtime secrets out of the pipeline, authenticate pipelines with short-lived OIDC tokens, scope credentials to job and stage, alert on unusual access.

## 4 Cloud providers

Pointer to the Cloud Secrets Management Cheat Sheet: prefer a dedicated secrets manager, choose server-side or client-side encryption, scope IAM per secret, plan for API limits.

## 5 Containers and orchestrators

- Do not bake secrets in at build time.
- Injection: mounted volumes mounted by the orchestrator (never built in); fetch from the secret store into memory through a sidecar; environment variables (least preferred; never in Docker `ENV` or `ARG`; visible to all processes, logs, dumps).
- Short-lived sidecars (Vault Agent Sidecar Injector, Conjur Secrets Provider) fetch secrets to a shared volume, then exit.
- Expose secrets only to the container and its pod, never through shared volumes. Encrypt the orchestrator backend (Kubernetes Secrets).

## 6 Implementation

- Dynamic secrets: short-lived credentials for service links, session encryption keys, deployment-time credentials. Making them usually needs a long-term static secret. Static cases: storage encryption keys, TLS PKI keys, services with no temporary credentials.
- Guardrails: policies limiting readers and writers; if policies cannot limit access, split production and development secret stores.
- Monitoring: alert when CI/CD credentials read a secret from an unexpected IP and assume compromise; watch the consuming service for unexpected IP or user agent.
- Usability: documentation, SDKs, a CLI, IDE, CI, and IaC plug-ins (Terraform, Pulumi), self-service, GitOps declarations, automated approval for low-risk secrets, clear errors, support channel, sidecar integration.

## 7 Encryption

- Follow NIST SP 800-57 Part 1 and NSA CNSA 2.0 for strength and quantum resistance. Include data key wrapping, wrapped keys, and backups in the post-quantum migration plan. Prefer authenticated encryption: AES-256-GCM or ChaCha20-Poly1305.
- Convergent encryption detects reuse but allows guessing attacks; mitigate with costly encryption and long secrets.
- Do not store keys next to the secrets they protect unless encrypted (envelope encryption).
- Encryption as a service: provider handles keys and crypto.

## 8 Detection

- Yelp `detect-secrets` is mature, with signatures for about 20 secret types.
- Approaches: use standard test secrets across the organization; detect at the developer level (IDE, pre-commit); put secrets in the threat model; review tools and signatures often; run more than one tool and de-duplicate; balance entropy and detectability.
- Types: hard-to-rotate tokens, config files, connection strings, API keys, credentials, passwords, 2FA keys, private keys, session tokens, platform secrets (AWS, Google Cloud).
- Lifecycle rules: exist only as long as needed; automatic rotation; least privilege; revocable (log attempts to use a revoked secret); never logged.
- Documentation: who has access, how it rotates, dependencies that break on rotation, incident contact, impact of exposure.

## 9 Incident response

- Documentation: how to test, whom to alert, containment steps, what to log.
- Containment: revoke at once; rotate (automated); delete from exposed systems (rewriting git history to remove a secret breaks links and has costs); keep logs of who had access, when used, when last rotated.
- Logging: one location for IR; check logging fidelity in purple team exercises.

## 10 Related sheets and references

CI/CD Security, Cloud Secrets Management, Key Management, Logging, Password Storage, Cryptographic Storage; WrongSecrets project; NIST SP 800-57 Part 1 Rev. 5; AWS Secrets Manager, Azure Key Vault, Google Cloud Secret Manager, CyberArk Conjur, HashiCorp Vault docs.
