# Vulnerable Dependency Management Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living page
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## Context
- Dependencies move part of the application's security posture to third parties. The sheet links this to OWASP Top 10:2025 A03:2025 (Software Supply Chain Failures) and ASVS 5.0 section V15.2 (Security Architecture and Dependencies).
- Start automated dependency analysis at the start of a project. Adding it late creates a large backlog. The sheet assumes the team has, or can ask for, application security skill. It is a starting approach, not a universal recipe.

## Detection remarks
- Responsible disclosure: researcher works with the provider and a CVE is issued. If the provider does not answer in 30 days, researchers often go to full disclosure.
- Full disclosure (for example mailing lists, Exploit-DB): a CVE may not exist, so tools that read only CVE data can miss it.
- Accepting a risk is a decision for the Chief Risk Officer (fallback CISO), based on the team's technical analysis.

## Prioritizing
- CVSS shows severity, not likelihood of exploitation. Use together: CISA Known Exploited Vulnerabilities catalog (handle first); EPSS (probability of exploitation in the next 30 days; low score means later, not never); reachability and exposure (document and revisit); VEX statements (verify a supplier's "not affected" claim).
- Signals change the order; every issue still needs handling or a recorded risk acceptance.
- For a transitive dependency, act on the direct dependency that pulls it in.

## Cases
- Case 1, patch released: update in a test environment, run tests. If tests fail from API changes, change code. If the fix cannot be adopted, use Case 5 with Case 2 as interim. If incompatible (for example needs newer runtime), tell the provider and use Case 2 meanwhile.
- Case 2, provider fix is months away: apply and validate a workaround; find reachable calls and exploit conditions; use a wrapper only if its checks block those conditions on every call path (example Java allowlist wrapper with regex `[a-zA-Z0-9]{1,50}` and a log line), else disable or isolate the feature. A WAF can help but the focus is the application level. Use any provider exploit as a regression test, and test alternate inputs. Add a README note naming the CVE. Scope any ignore entry to that CVE only.
- Case 3, no patch will come: last resort. Look for a better-maintained component; escalate commercial providers through the CRO or CISO. For open source, write a patch and send a pull request. Use the CVE text, upstream advisory, issue, and fix to learn the real change. Example: Jackson CVE-2016-3720 (XXE in jackson-dataformat-xml XmlMapper); the upstream fix disables `XMLInputFactory.IS_SUPPORTING_EXTERNAL_ENTITIES`, a parser setting, not input pre-validation. Bar for an in-house patch: a reproduction test that fails before and passes after; the dependency's own tests pass; suppress the alert per CVE only after both hold. Scanners keep flagging patched versions because version strings do not show backported fixes.
- Case 4, provider unaware (full disclosure post or penetration test): tell the provider, then Case 2 if they cooperate, else Case 3.
- Case 5, fix exists but cannot be adopted (breaking major version, transitive pin, unmaintained version line): backport. Steps: (1) confirm the upgrade is really blocked and record the blocker; (2) isolate the security change from bundled refactors, keep the patch minimal; (3) verify with a fail-before pass-after test plus dependency and application tests; (4) distribute through the internal registry or proxy with a version traceable to upstream, and record provenance (source commit, CVE, author); (5) treat as a standing commitment, re-patch every upstream release, compare with buying maintained backports, and drop the backport once the fixed version is adoptable.

## Tools
- Selection criteria: several reliable input sources, and false-positive flagging.
- Free: OWASP Dependency-Check (full: Java, .NET; experimental: Python, Ruby, PHP, Node.js, C, C++); npm audit (Node.js; `npm-audit-html` for reports); OWASP Dependency-Track; Trivy (OS, Java, Node.js, Ruby, Python, Go, .NET, Rust, PHP, Dart, Swift; Kubernetes, Docker, filesystem, Git, cloud images); Grype (SBOM-driven; images, filesystems, SBOMs from Syft); Renovate (update and security-update pull requests with GitHub alerts or `osvVulnerabilityAlerts`).
- Commercial: Snyk (free tier exists), JFrog Xray.
- Remediation and maintained backports: tools detect but do not fix. Debian and Red Hat backport fixes into stable versions. Use the distribution's patched build for OS packages. For language packages, choose between in-house patching and paid maintained backports. Judge a provider on ecosystem coverage with published response time, published patches with provenance, delivery through the registry or proxy you already use, and a documented exit.
- References: OpenSSF Concise Guide for Evaluating Open Source Software; Debian security FAQ; Red Hat backporting page.
