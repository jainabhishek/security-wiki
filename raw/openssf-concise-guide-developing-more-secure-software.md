# Concise Guide for Developing More Secure Software — OpenSSF Best Practices Working Group (raw capture)

> Source: https://best.openssf.org/Concise-Guide-for-Developing-More-Secure-Software
> Publisher: Open Source Security Foundation (OpenSSF), Best Practices Working Group · Date: 2023-06-14 (byline date; the page has been updated in place)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full. The page text mentions the "subverted polyfill.io revelation in 2024" and cooldown advice, so it was edited after the byline date. No edit date is shown.

A one-page list of practices for all developers ("secure software development, building, and distribution"). Tools named are only examples.

## The list (each bullet is one item on the page)

Accounts and learning
- Require multi-factor authentication (MFA) tokens for all privileged developers, including those with commit or accept rights.
- Learn secure development (OpenSSF course, Security Knowledge Framework course, SAFECode's Fundamental Practices).

Pipeline, tests, dependencies
- Use a combination of tools in the CI pipeline to detect vulnerabilities. Tools should not be the only mechanism, but they scale.
- Evaluate software before you select it as a direct dependency: add it only if needed, check its name against typosquatting, and make sure it comes from the correct repository.
- Use package managers (system, language, or container) to manage dependencies and allow fast updates.
- Write automated tests, including negative tests, thorough enough to "ship if it passes the tests".
- Monitor known vulnerabilities in direct and indirect dependencies (for example Dependabot or GitLab dependency scanning, or other software composition analysis tools). Update vulnerable dependencies fast.
- Keep dependencies up to date after a cooldown: a delay of typically about 3 days for components with no known vulnerability. The page says cooldowns counter "the vast majority" of malicious package releases and points to `cooldowns.dev` for configuration.
- Do not push secrets to a repository. Use tools to detect secret pushes.
- Require review before changes are accepted, enforced through protected branches or a GitHub ruleset.

Disclosure and releases
- Document how to report vulnerabilities, and prepare for reports. Use the OpenSSF guide to coordinated vulnerability disclosure. Create a security policy with contacts.
- Disclose security issues that affect vendored dependencies.
- Make updating easy: stable APIs, semantic versioning, a deprecation process.
- Sign important releases with standard tools and formats (for example `cosign` from Sigstore for containers and other artifacts).
- Publish security advisories with accurate detail (affected usage and versions, mitigations, fixed versions) and get a CVE ID. On GitHub, create the advisory and request a CVE.

Project health (mostly open source)
- Earn an OpenSSF Best Practices badge (at least "passing"; plan for silver and gold).
- Improve the OpenSSF Scorecard score; use the Allstar monitor.
- Raise your SLSA level to harden build and distribution integrity.
- Publish and consume a software bill of materials (SBOM), in SPDX or CycloneDX. See the SBOM-Everywhere catalog.
- Onboard to LFX Security if you run a Linux Foundation project. Apply the CNCF Security TAG Software Supply Chain Best Practices guide.
- Implement OWASP ASVS and follow relevant cheat sheets. Apply SAFECode's Fundamental Practices.
- Complete a third-party security code review or audit. The page says to expect USD 50,000 or more.
- Continuously improve. Manage succession: clear governance and more trustworthy maintainers.

Languages and builds
- Prefer memory-safe languages and keep memory safety enabled. Otherwise use compiler flags, extra tools, and peer review (see the Compiler Options Hardening Guide for C and C++).
- If you release a source package, include only content from version control. Do not ship a generated `configure` file. Recipients should rebuild generated files from source (for example with `autoreconf`). This removes a place to hide malware, as in the attack on xz utils.
- Make production websites load assets (JavaScript, CSS, media) only from domains you control, where practical. The page cites the 2024 polyfill.io subversion.
- Apply focused guides: Compiler Options Hardening Guide for C and C++, npm Best Practices Guide, Correctly Using Regular Expressions for Secure Input Validation.
