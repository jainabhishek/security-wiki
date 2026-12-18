# Secure Supply Chain Consumption Framework (S2C2F) — OpenSSF / Microsoft (raw capture)

> Source: https://github.com/ossf/s2c2f
> Pages read: https://github.com/ossf/s2c2f (repository landing page); https://raw.githubusercontent.com/ossf/s2c2f/main/README.md; https://raw.githubusercontent.com/ossf/s2c2f/main/specification/framework.md (the full specification, 550 lines: threats, 8 practices, maturity levels, requirements; tooling list and the mapping appendices skimmed)
> Publisher: OpenSSF Supply Chain Integrity WG (S2C2F project, led by Microsoft staff) · Date: living repo; specification change record shows v1.0 on 2022-08-01 and v1.1 on 2022-10-19
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).

## Project

- The S2C2F group works inside the OpenSSF Supply Chain Integrity WG. The framework tells organizations how to consume open source dependencies securely. Two parts: solution-agnostic practices (for CISOs and managers) and a maturity-based implementation guide (for developers and security staff).
- The specification states it was built from known adversary techniques against OSS packages. Licensed under Community Specification License 1.0. Repo stats on the capture date: 162 commits, 248 stars, 37 forks. Project leads and maintainers are mostly from Microsoft, plus one from Bloomberg.
- Objectives: practices; detailed requirements; real threats with mitigating requirements; a maturity implementation guide with tool links; an assessment process; a mapping to six other specifications (the appendix maps to CIS Supply Chain Security Guide, OWASP SCVS, NIST SP 800-218 SSDF, and others).

## Threats table (real examples and the requirement that mitigates each)

- Accidental vulnerabilities inherited (SaltStack): UPD-2, UPD-3, L2.
- Intentional backdoor in OSS (colors v1.4.1): SCA-5, L3.
- Compromised distribution mirror (phpMyAdmin): AUD-3, L2.
- Compromised known-good component (ESLint incident): ING-3, ENF-2, SCA-4, L3.
- Typosquatting: ENF-2, SCA-4, L3.
- Compromised compiler (CCleaner): REB-1, L4.
- Dependency confusion: ENF-1, ENF-2, L3.
- New malicious dependency added (event-stream): SCA-4, ENF-2, L3.
- Tampered after build, before use (Electron app tampering): AUD-3, AUD-4, L4.
- Upstream removed (left-pad): ING-2, ING-4, L3.
- End-of-life components (log4net): SCA-3, L2.
- Upstream does not fix in time (Lodash prototype pollution): FIX-1, L4.
- Package manager account compromise (ua-parser-js): ENF-2, SCA-4, L3.
- License change (node-ipc): SCA-2, L1.

## The eight practices

1. Ingest It: ship even if external OSS is down or compromised. Use artifact stores with upstream sources that proxy and save a copy of everything used; mirror source repositories internally (continuity, proactive scans, contribute fixes).
2. Scan It: scan all inputs for vulnerabilities, malware, anomalous behavior, extraneous code, end-of-life notices.
3. Inventory It: know where each artifact is deployed (log4j example).
4. Update It: deploy updates soon after release. The spec says organizations should aim to patch vulnerable OSS in under 72 hours, because SaltStack CVE-2020-11651 was exploited within 3 days of announcement.
5. Audit It: prove chain-of-custody and that everything came through the official supply chain.
6. Enforce It: consume only from approved sources through official channels.
7. Rebuild It: rebuild critical OSS from source on trusted build infrastructure.
8. Fix It + Upstream: privately patch, build, and deploy within 3 days of harm notice, and confidentially contribute the fix upstream. Use only in extreme cases as temporary mitigation; first contact the maintainer.

## Maturity levels

- Level 1: package caching, OSS inventory, scanning, updating. The most common set in industry.
- Level 2: shift left. Safer ingestion configuration, faster patching with automation, incident response.
- Level 3: proactive analysis of the most used OSS, malware scanning before download, internal source mirror.
- Level 4: aspirational. Rebuild OSS on trusted infrastructure; high cost. The spec says it is feasible for the most critical dependencies of the most critical projects.

## Requirements (ID, level)

- Ingest: ING-1 (L1) use trusted public package managers; ING-2 (L1) use a binary repository manager (cache); ING-3 (L3) deny list for known malicious OSS; ING-4 (L3) mirror all OSS source internally.
- Scan: SCA-1 (L1) vulnerabilities; SCA-2 (L1) licenses; SCA-3 (L2) end-of-life; SCA-4 (L3) malware; SCA-5 (L3) proactive security analysis.
- Inventory: INV-1 (L1) automated inventory (SBOMs can serve); INV-2 (L2) OSS incident response plan.
- Update: UPD-1 (L1) manual updates; UPD-2 (L2) automated updates; UPD-3 (L2) show vulnerabilities in pull requests (prerequisite: two-person PR review).
- Audit: AUD-1 (L3) verify provenance; AUD-2 (L2) audit use of the approved ingestion method; AUD-3 (L2) validate signature or hash of consumed OSS; AUD-4 (L4) validate SBOMs.
- Enforce: ENF-1 (L2) securely configure package source files (nuget.config, .npmrc, pip.conf, pom.xml; for example source mapping, a single upstream feed, version pinning, lock files); ENF-2 (L3) enforce a curated OSS feed.
- Rebuild: REB-1 (L4) rebuild in a trusted environment or verify reproducible builds; REB-2 sign rebuilt OSS; REB-3 generate SBOMs for rebuilt OSS; REB-4 sign those SBOMs.
- Fix: FIX-1 (L4) patch a zero-day, rebuild, deploy, and confidentially contribute upstream.
