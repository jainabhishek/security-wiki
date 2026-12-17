# OWASP Top 10 CI/CD Security Risks (raw capture)

> Source: https://owasp.org/www-project-top-10-ci-cd-security-risks/
> Pages read: https://owasp.org/www-project-top-10-ci-cd-security-risks/ (project landing page); the ten risk pages at https://owasp.org/www-project-top-10-ci-cd-security-risks/CICD-SEC-01-Insufficient-Flow-Control-Mechanisms through CICD-SEC-10-Insufficient-Logging-And-Visibility (definitions and recommendations read; reference lists skimmed)
> Publisher: OWASP (Lab project; leaders Daniel Krivelevich, Omer Gil, Ory Segal; founders from Cider Security) · Date: living page; the list is the 2022 original; no date on the page
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).

The landing page says the list comes from research into CI/CD attack vectors and analysis of high-profile breaches, reviewed by industry experts. It says defenders are still early in managing CI/CD risk and that attackers now target CI/CD as a path to "crown jewels". OWASP labels it a Lab project (not a flagship). A PDF is linked.

## The ten risks

### CICD-SEC-1 Insufficient Flow Control Mechanisms
Definition: an attacker with permissions on one system in the pipeline (SCM, CI, artifact repository) can push malicious code or artifacts down the pipeline alone, because no extra approval or review is required.
Recommendations: branch protection on production branches, with few or no excluded accounts (accounts that can push unreviewed code must not trigger deploy pipelines); limit and review auto-merge rules; stop accounts from triggering production pipelines without approval; let only artifacts made by a pre-approved CI service account flow on; detect drift between production and its CI/CD origin.
Examples cited: a backdoor pushed to the PHP git repository; a Homebrew auto-merge bypass (2021); bypassing required reviews with GitHub Actions.

### CICD-SEC-2 Inadequate Identity and Access Management
Definition: many human and programmatic identities across systems, poorly managed, raise the chance and extent of compromise.
Recommendations: map all identities (provider, permissions granted versus used); remove unused permissions; disable stale accounts after a set inactivity period; use a central IdP, not local accounts; give external collaborators least privilege with expiry dates; ban personal email addresses; no self-registration; no broad base permissions; no shared accounts.
Examples cited: Stack Overflow TeamCity compromise (new accounts got admin rights); Mercedes-Benz source leak through a self-registration GitLab server.

### CICD-SEC-3 Dependency Chain Abuse
Definition: flaws in how workstations and build environments fetch dependencies lead to a malicious package being fetched and run.
Recommendations: pull packages through an internal proxy, not direct from the internet; use internal repositories with pre-vetted packages and enforce client configuration; checksum and signature verification; pin to pre-vetted versions, not latest; register private packages under the organization scope and force that scope to the internal registry; run install scripts in a context without secrets; keep package-manager config such as `.npmrc` in the repo; do not publish internal project names in public repositories. OWASP says full prevention is hard, so add detection and monitoring.

### CICD-SEC-4 Poisoned Pipeline Execution (PPE)
Definition: an attacker with source control access but no build access injects commands into pipeline configuration or code the pipeline runs.
Recommendations: run unreviewed code on isolated nodes without secrets; avoid running pipelines from forks, or require manual approval; for sensitive pipelines, match each triggering branch with a protection rule; review every CI config file before the pipeline runs, or keep it on a separate protected branch; remove unneeded SCM permissions; give each pipeline only the credentials it needs.
Examples cited: DEF CON 25 talk on CI exploitation; an AWS CodeBuild indirect PPE; GitHub Actions abused to mine cryptocurrency through pull requests; a Terraform provider that runs OS commands during `terraform plan`.

### CICD-SEC-5 Insufficient PBAC (Pipeline-Based Access Controls)
Definition: pipeline nodes can reach many resources; malicious pipeline code abuses that access to move laterally.
Recommendations: do not share nodes between pipelines of different sensitivity; scope secrets per pipeline and step; revert nodes to a clean state after each run; least-privilege OS user; limited permissions on the controller node; patch execution nodes; network segmentation, with no unlimited internet access for build nodes; separate context for install scripts.
Examples cited: Codecov compromise (stole build environment variables); dependency confusion against Amazon, Zillow, Lyft, Slack; Teleport CI flaw.

### CICD-SEC-6 Insufficient Credential Hygiene
Definition: attackers obtain secrets and tokens in the pipeline because of weak access control, insecure secret management, or overly permissive credentials.
Recommendations: map credentials from code to deployment, least privilege each; no credential sharing across contexts; prefer temporary credentials, rotate static ones, detect stale ones; limit use by source IP or identity; scan for secrets with an IDE plugin, on each push, and periodically over history; scope CI secrets per pipeline and step; stop secrets printing to build logs; remove secrets from artifacts such as container image layers, binaries, Helm charts.

### CICD-SEC-7 Insecure System Configuration
Definition: weak settings and hardening in SCM, CI, and artifact systems give attackers easy footholds.
Recommendations: inventory systems and versions with an owner each; patch, or remove or restrict unpatched systems; least-access network rules; periodic configuration review; least privilege on execution nodes. OWASP warns that debug access to an execution node can expose all secrets in memory and the node's identity.

### CICD-SEC-8 Ungoverned Usage of 3rd Party Services
Definition: third-party services get access to CI/CD assets very easily, which widens the attack surface.
Recommendations by lifecycle stage: approval (vet before access, least privilege); integration (track method, permissions granted, permissions used, for marketplace apps, plugins, OAuth apps, tokens); visibility (scope each service, remove unused permissions, run build-time third parties in a scoped context with ingress and egress filters); deprovisioning (periodic review and removal).

### CICD-SEC-9 Improper Artifact Integrity Validation
Definition: weak validation lets an attacker with access to one pipeline system push seemingly benign malicious code or artifacts.
Recommendations: sign resources with an external signing infrastructure and verify before each use; commit signing so unsigned commits cannot flow; artifact signing and verification tools (in-toto, SLSA, Sigstore); configuration drift detection (cloud resources not created from a signed IaC template); verify the hash of third-party resources fetched in builds against the provider's published hash.

### CICD-SEC-10 Insufficient Logging and Visibility
Definition: attackers act in the CI/CD environment without detection, and later investigation cannot find their techniques.
Recommendations: inventory all systems (SCM, CI, artifact repositories, package managers, container registries, CD, orchestration; include self-managed Jenkins instances); enable the right audit and application logs (not on by default), covering human and programmatic access; ship logs to a central place such as a SIEM; alert on anomalies in each system and across the code-shipping process.
