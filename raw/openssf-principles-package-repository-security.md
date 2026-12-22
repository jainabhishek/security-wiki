# Principles for Package Repository Security — OpenSSF Securing Software Repositories WG (raw capture)

> Source: https://repos.openssf.org/principles-for-package-repository-security
> Publisher: OpenSSF Securing Software Repositories Working Group · Date: 2024-02 ("Last updated: Feb 2024"; document is v0.1)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Authors: Jack Cable (CISA) and Zach Steindler. The page says feedback for v0.2 is tracked in a pull request on the WG repository. CISA's note: CISA does not endorse any commercial product named.

## Background

- The WG defines a taxonomy of package repositories (registries) and a roadmap of security capabilities. Registries can use it to find gaps, write fundable improvement lists, or write grant proposals.
- Taxonomy questions: does the repository have user accounts (PyPI yes; the Go index, proxy, and sum services no)? Does it accept built packages (npm), build on behalf of users (Homebrew), or host only source (Go)? Not every capability applies to every repository.

## Maturity levels

- Level 0: very little security maturity.
- Level 1: basic. Includes MFA and a way for researchers to report vulnerabilities. All ecosystems should reach at least this level.
- Level 2: moderate. Includes MFA for critical packages and warnings about known vulnerabilities.
- Level 3: advanced. Includes MFA for all maintainers and build provenance. Aspirational for small ecosystems.
- Four tracks: Authentication, Authorization, General Capabilities, CLI Tooling.

## Authentication (repositories with user accounts)

- Level 1: verify email; document account recovery policy; strong MFA, at minimum TOTP (SMS, email, or phone MFA alone does not count); email maintainers on critical account changes (password change, MFA disabled); brute-force prevention, including for 2FA attempts.
- Level 2: detect abandoned email domains to stop domain-resurrection takeover (for example WHOIS checks); phishing-resistant MFA such as WebAuthn; require MFA for critical packages (example: top 1 percent by downloads); check against leaked credential databases such as Have I Been Pwned at login and registration.
- Level 3: passwordless authentication such as passkeys; MFA required for all maintainers; phishing-resistant MFA required for critical packages, with security keys supplied if possible.

## Authorization (accounts and built packages)

- Level 1: API keys scoped to specific packages; tokens carry a registry-specific prefix.
- Level 2: role-based access control, separate roles for managing users and publishing.
- Level 3: short-lived API tokens through an OIDC token exchange (example: PyPI trusted publishers); tokens work with third-party secret scanning, with a reporting endpoint that automatically revokes leaked credentials; build provenance support.

## General capabilities (all repositories)

- Level 1: a vulnerability disclosure policy with legal safe harbor, aiming to fix reports within 90 days; steps against typosquatting (namespacing, similar-name detection).
- Level 2: unpublish policy so versions cannot be replaced and deleted name-and-version pairs cannot be reused; reporting of suspicious or malicious packages through UI, CLI, and API; malware detection (known snippets and hashes); warnings about vulnerable dependencies in the UI.
- Level 3: periodic security reviews of infrastructure; a public event transparency log (example: replicate.npmjs.com); malicious-package advisories in a machine-readable format such as the OSV schema (ossf/malicious-packages).

## CLI tooling

- Level 1: install pinned by hash or version.
- Level 2: warn about known vulnerable dependencies at install.
- Level 3: produce SBOMs; automatically upgrade vulnerable dependencies where possible; use reachability analysis to cut false positives (example: Go's vulncheck).

Resources listed: Python Packaging fundable improvements, the WG's 2022 survey results, npm threats and mitigations docs, a Microsoft Research paper on build systems.
