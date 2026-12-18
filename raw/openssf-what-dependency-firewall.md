# What Is a Dependency Firewall? — OpenSSF blog (raw capture)

> Source: https://openssf.org/blog/2026/07/28/what-is-a-dependency-firewall/
> Publisher: OpenSSF (guest post by Nicholas Thomson, Aikido Security) · Date: 2026-07-28
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

The post is a guest blog by a content writer at Aikido Security, a vendor of such tools. It is a general explainer, not a measured study. The original is at aikido.dev.

## Definition

A dependency firewall checks open source packages before install. It can protect developer workstations, build environments, CI/CD, and AI coding agents by blocking packages that look malicious, suspicious, or against policy. It inspects packages and metadata at install time, not network traffic.

## Why it is needed

- Install scripts run at once. In npm, `preinstall`, `install`, and `postinstall` hooks run automatically and can steal credentials and tokens, download malware, open remote access, search local files and repos, exfiltrate environment variables, install miners, or change dev tools.
- AI agents, assistants, IDE extensions, and MCP servers now install packages, often with source code, cloud credentials, signing keys, and API tokens in reach. Models can suggest plausible non-existent names; attackers register them ("slopsquatting").
- Detection windows are short: a malicious package may be published and removed within hours, so nightly scans and advisories can be too late. The firewall asks whether a package should install at all.
- Trusted packages can turn bad: compromised maintainer accounts, stolen registry tokens, taken-over abandoned projects, malicious transitive dependencies. Evaluate every version.

## What it should check (direct and transitive dependencies)

- Known malware: compare names, versions, files, and indicators against current intelligence. Value depends on how fast the feed updates.
- Package age: a minimum-age wait of 24 to 72 hours lets maintainers, researchers, registries, and automated analysis catch bad releases. Age is risk reduction, not proof of safety. Keep an exception process for urgent patches and new internal packages.
- Typosquatting: transposed or missing characters, added hyphens, look-alike Unicode, alternate scopes, abbreviations.
- Dependency confusion: an internal name also on a public registry, picked because of a higher version. Mitigate with scoped private names, reserved names on public registries, separate public and private resolution, pinned registry sources, provenance checks, and blocking unexpected public versions of internal names.
- Unclaimed package names: docs, tutorials, configs, and READMEs may reference never-published names that attackers register later.
- Install-script behavior: static analysis for suspicious commands, obfuscation, encoded payloads, unexpected file access, network destinations; sandboxed execution. Warning signs: spawning shells, reading browser or cloud credential stores, accessing SSH keys, newly registered domains, downloading executables, disabling security tools, editing shell config, persistence, heavy obfuscation.
- Maintainer and account-takeover signals: unexpected maintainer change, release from an inactive project, a version with no matching source commit, new unfamiliar dependency, new install scripts, big size increase, unusual publish location, metadata changes without repo activity. No single signal proves compromise.
- Obfuscation: encoded strings, invisible Unicode, whitespace-hidden code, generated commands, payloads in images, minified install scripts, files that differ from their extension, multi-stage downloads. Inspect raw package contents.

## Where to enforce

Developer workstations (hard to bypass by accident, documented exceptions); CI/CD (check before install scripts run, fail the build); containers and build images (keep evidence of approved versions and sources); AI coding environments (same policy as humans, least privilege, logging, approval).

## Operations

Needed: support for your package managers and registries, direct and transitive coverage, central policy, clear block reasons, temporary and permanent exceptions, audit logs, CI/CD and endpoint integration, provenance checks, configurable minimum age, offline or private registry support, bypass monitoring. Decide per risk whether to block, warn, quarantine, or require approval.

## One layer among others

Not a replacement for SCA, lockfiles, SBOMs, code review, vulnerability management, endpoint protection, or secure builds. A wider program adds version pinning, reproducible builds, registry allowlists, package signing and provenance, protected maintainer accounts with MFA, short-lived publish tokens, dependency inventory, continuous monitoring, removing unused dependencies, build isolation, least-privilege credentials, and incident response.

## FAQ rollout advice

Start in monitoring mode to learn normal activity, move high-confidence detections to blocking, add an exception process, then extend to workstations, pipelines, containers, and AI environments. For agents: limited permissions, log every package request, validate existence and provenance, inspect transitive dependencies, require approval for suspicious or new packages.
