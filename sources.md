# Source list for the security wiki

Status: **draft for review**, built 2026-12-16. The wiki has no pages yet.
Approve, cut, or add sources here first. Then the ingest step captures each
approved source into `raw/` and writes the wiki pages.

## What the wiki covers

The wiki tells a software company of 20 to 200 people how to secure its
codebase. "Codebase" means five things:

- the code itself
- its dependencies and its build pipeline
- its secrets, and access to the repo and to production
- the AI agents that read and change the code
- the ways to find and prove bugs, with and without AI

Out of scope: network and cloud infrastructure, model training and
model-weight security, and compliance certification as such.

## How the list was built

1. Seven research agents each searched one group of publishers. Each agent
   had to open every page in this run. No agent could list a source from
   memory.
2. Each agent accepted only primary publications and research from recognized
   labs and universities. Each agent rejected marketing pages, SEO explainers,
   and third-party summaries.
3. I then requested every URL again myself, independent of the agents. Of
   248 URLs, 247 loaded. On almost every page, at least half of the
   listed title's words appear in the page text, so no title is invented. The
   one failure is the NSA paper (S056, marked "not readable"), which blocks
   automated requests with HTTP 403.
4. No URL appears twice across the seven groups.

What this check does **not** prove: that each "why include" sentence is
accurate. The agents wrote those sentences, and some agents read only a
summary of a page. The ingest step reads each source in full and corrects
the sentence where it is wrong.

## Counts

248 sources: 108 core, 120 useful, 20 optional.

| Group | Sources |
| --- | --- |
| Standards and government | 39 |
| OWASP / OpenSSF / GitHub | 35 |
| Google | 35 |
| Meta / Microsoft | 35 |
| OpenAI | 35 |
| Independent research | 35 |
| Anthropic | 34 |

Sections (each source appears once, under its main topic):

1. Secure development lifecycle and secure coding (25)
2. Memory safety and fuzzing (8)
3. Software supply chain, CI/CD, and secrets (31)
4. Coding-agent and MCP security (49)
5. Prompt injection and LLM application security (35)
6. Risks of AI-written code (13)
7. AI vulnerability discovery, patching, and benchmarks (48)
8. Formal verification (21)
9. Vulnerability disclosure and incident response (18)
10. Already captured in `raw/` ({NHAVE})

**Priority** means: `core` = the wiki needs it; `useful` = adds depth;
`optional` = background or a near-duplicate. **IDs** (S001 and up) let you
say "cut S045" or "promote S120 to core".

## Things to know before you review

**Renamed or replaced.** The list uses the current name or edition:

- OpenAI's Aardvark is now **Codex Security** (renamed 2026-03-06).
- The Google Security Blog moved from `security.googleblog.com` to
  `blog.google/security/`. Project Zero moved to `projectzero.google`.
- The Claude Code `/security-review` docs page returns 404. Its content
  moved to `code.claude.com/docs/en/claude-security` and `.../security-guidance`.
- OWASP Top 10:2025 replaces 2021. OWASP Top 10 for LLM Applications 2026
  replaces 2025. ASVS 5.0.0 (2025-05-30) is the current ASVS.
- MITRE's 2026 CWE Top 25 replaces the 2025 list.
- CISA's 2026 SBOM Minimum Elements replace the NTIA 2021 list.
- The UK AI Cyber Security Code of Practice is now ETSI EN 304 223.
- Microsoft's AI failure-modes taxonomy is now v2.0 (2026-06).

**Still a draft.** NIST SSDF v1.2 (SP 800-218 Rev. 1) is an initial public
draft. SSDF v1.1 (2022) is still the final text, and both are listed.

**Claims that nobody outside the vendor can check yet:**

- Axiom's OpenSSL proof (dated today): the main 11-million-line proof is not
  public, and the OpenSSL bugs are under private disclosure.
- Harmonic Aristotle and genproof: vendor numbers only, with no independent
  evaluation and no paper for genproof's bug claims.
- Math Inc's WireGuard work: an executable model only. The correctness proof
  is not finished.
- Meta's internal results (Project Z and Project J) in the code-proof post.

**Disclosure timelines are changing because of AI.** Anthropic cuts its
window to 30 days for high and critical bugs from 2027-01-01. Project Zero
replaced "90+30" with a new policy. OpenAI and Microsoft both report larger
patch volumes from AI-found bugs.

**A real attack on coding-agent configuration.** Google's threat team
(2026-11-16) reports an attacker who edited `.claude/settings.json` in repos
to plant a backdoor. This belongs in the agent-security section.

**Undated pages.** Docs pages and cheat sheets show no publication date. Their
date column says "living" or "undated", with the date the agent read them.

## 1. Secure development lifecycle and secure coding

25 sources: 12 core, 11 useful, 2 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S001 | core | [2026 CWE Top 25 Most Dangerous Software Weaknesses](https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html) | MITRE (CWE) | 2026-12 | standard | The newest weakness ranking (81,550 CVEs, Oct 2025 to Sep 2026); it replaces the 2025 list and ranks OS command injection #2 and missing authentication #4. | also: sast |
| S002 | core | [Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative](https://www.microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative/) | Microsoft Security Blog | 2026-07-10 | threat-report | Newest SFI report with measured numbers (governed build templates, package endpoint controls, AI-found vulnerabilities). | also: ci-cd, supply-chain |
| S003 | core | [Microsoft SDL: Evolving security practices for an AI-powered world](https://www.microsoft.com/en-us/security/blog/2026/02/03/microsoft-sdl-evolving-security-practices-for-an-ai-powered-world/) | Microsoft Security Blog | 2026-02-03 | guide | The newest SDL announcement; adds "SDL for AI" (AI threat modeling, agent identity, memory protection). | also: threat-modeling, llm-app-security |
| S004 | core | [SP 800-218 Rev. 1 (ipd), SSDF Version 1.2: Recommendations for Mitigating the Risk of Software Vulnerabilities](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) | NIST | 2025-12 | standard | The SSDF is the base secure-development framework; Rev. 1 is still a draft (public comment closed 2026-01-30) and v1.1 (2022-02) stays the final text. | also: secure-coding |
| S005 | core | [OWASP Top 10:2025](https://owasp.org/Top10/2025/) | OWASP | 2025-11 | standard | The newest Top 10 adds "Software Supply Chain Failures" (A03) and "Mishandling of Exceptional Conditions" (A10), and it replaces the 2021 edition. | also: supply-chain |
| S006 | core | [OWASP Application Security Verification Standard (ASVS) 5.0.0](https://owasp.org/www-project-application-security-verification-standard/) | OWASP | 2025-05-30 | standard | ASVS 5.0.0 is the newest stable release (GitHub release v5.0.0_release) and gives testable requirement levels for a code review checklist. | also: sdlc |
| S007 | core | [Software Security Code of Practice (and implementation guidance)](https://www.gov.uk/government/publications/software-security-code-of-practice) | UK DSIT / NCSC | 2025-05 (page updated 2026-01-15) | guide | Principles for software vendors on secure development, build environment, updates, and vulnerability disclosure, with an NCSC implementation guide. | also: secure-coding, vuln-disclosure |
| S008 | core | [Product Security Bad Practices (Version 2)](https://www.cisa.gov/resources-tools/resources/product-security-bad-practices) | CISA | 2025-01 | guide | Lists practices to avoid, including no memory-safety roadmap and known-exploited-vulnerability handling; it is a plain checklist for a small vendor. | also: memory-safety, secure-coding |
| S009 | core | [SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile](https://csrc.nist.gov/pubs/sp/800/218/a/final) | NIST | 2024-07 | standard | Adds AI-specific tasks to the SSDF; Rev. 1 of the SSDF borrows tasks from it. | also: llm-app-security |
| S010 | core | [Secure by Design at Google](https://research.google/pubs/secure-by-design-at-google/) | Google Research (Christoph Kern) | 2024 | research-paper | Google's whitepaper on safe-by-construction libraries and frameworks instead of relying on developer vigilance. | also: sdlc |
| S011 | core | [Secure-by-Design: Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software](https://www.cisa.gov/resources-tools/resources/secure-by-design) | CISA | 2023-10 (updated guide, 2025) | guide | The core CISA principles for software makers; the page carries the updated edition with more international co-sealers. | also: secure-coding |
| S012 | core | [Concise Guide for Developing More Secure Software](https://best.openssf.org/Concise-Guide-for-Developing-More-Secure-Software) | OpenSSF Best Practices WG | 2023-06-14 (updated in place) | guide | The live page was updated after 2023 and now includes a dependency cooldown tip of about 3 days. | also: sdlc |
| S013 | useful | [Code Review (Claude Code docs)](https://code.claude.com/docs/en/code-review) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Agent-based PR review with a verification step to cut false positives. | also: ai-vuln-discovery |
| S014 | useful | [Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/) | Engineering at Meta | 2026-10-29 | engineering-blog | LLM-generated just-in-time tests catch bugs at code review, with humans kept in the loop. | also: ai-vuln-discovery |
| S015 | useful | [Using Claude to reduce the attack surface of code](https://www.anthropic.com/research/attack-surface-reduction) | Anthropic Frontier Red Team | 2026-10-20 | research-paper | 493 issues in 25 OSS projects, such as unreachable-by-default OpenSSH post-quantum code. | also: ai-vuln-discovery |
| S016 | useful | [Evolving Windows vulnerability management to meet the speed of AI-powered discovery](https://blogs.windows.com/windowsexperience/2026/07/09/evolving-windows-vulnerability-management-to-meet-the-speed-of-ai-powered-discovery/) | Windows Experience Blog (Pavan Davuluri) | 2026-07-09 | engineering-blog | States that Microsoft updates its SDL for AI-enabled attacks and keeps humans reviewing AI-proposed fixes. | also: ai-vuln-discovery, vuln-disclosure |
| S017 | useful | [Mapping AI-enabled cyber threats (LLM ATT&CK Navigator)](https://www.anthropic.com/research/attack-navigator) | Anthropic | 2026-06-03 | research-paper | Maps a year of AI-enabled attacks to MITRE ATT&CK for defenders. | also: incident-response |
| S018 | useful | [Patch Me If You Can: AI Codemods for Secure-by-Default Android Apps](https://engineering.fb.com/2026/03/13/android/ai-codemods-secure-by-default-android-apps-meta-tech-podcast/) | Engineering at Meta | 2026-03-13 | engineering-blog | Podcast-based follow-up on the same secure-by-default framework migrations. | also: ai-patching |
| S019 | useful | [claude-code-security-review (GitHub Action)](https://github.com/anthropics/claude-code-security-review) | Anthropic (github.com/anthropics) | 2026-02-11 (last push) | tool | The open-source Action behind /security-review; read its docs for its own prompt-injection caveat. | also: ci-cd, code-review |
| S020 | useful | [How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks](https://engineering.fb.com/2025/12/15/android/how-ai-transforming-secure-by-default-mobile-frameworks-adoption/) | Engineering at Meta | 2025-12-15 | engineering-blog | Shows how Meta uses LLMs to migrate thousands of call sites onto secure-by-default wrappers. | also: ai-patching |
| S021 | useful | [Secure Software Development Attestation Form](https://www.cisa.gov/resources-tools/resources/secure-software-development-attestation-form) | CISA | 2024-05 | guide | The form that maps to SSDF practices; it is the concrete checklist US government buyers used (status of the federal requirement was not confirmed on the page). | also: supply-chain |
| S022 | useful | [Guidelines for secure AI system development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development) | UK NCSC (with CISA, 21 agencies) | 2023-11-27 | guide | The first joint secure-by-design guideline for AI systems, organised as design, development, deployment, operation. | also: llm-app-security |
| S023 | useful | [Zoncolan: Using static analysis to prevent security issues](https://engineering.fb.com/2019/08/15/security/zoncolan/) | Engineering at Meta | 2019-08-15 (updated 2025-01-28) | engineering-blog | The classic account of Meta's taint-analysis tool for Hack. |  |
| S024 | optional | [Preparing our next security sprint to harden OpenAI](https://openai.com/index/preparing-our-next-security-sprint-to-harden-openai/) | OpenAI | 2026-11-02 | engineering-blog | It shows OpenAI using its own models with an outside firm to test its own systems. | also: ai-vuln-discovery |
| S025 | optional | [Making frontier cybersecurity capabilities available to defenders](https://www.anthropic.com/news/claude-code-security) | Anthropic | 2026-02-20 | engineering-blog | Launch post for Claude Code Security (first version of the scanning product). | also: ai-vuln-discovery |

## 2. Memory safety and fuzzing

8 sources: 5 core, 3 useful, 0 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S026 | core | [Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines](https://projectzero.google/2026/10/fuzzing-v-AI.html) | Google Project Zero (Samuel Gross) | 2026-10-27 | research-paper | Head-to-head data (45 vs 37 V8 bugs, partial overlap) shows AI code analysis and fuzzing are complementary. | also: ai-vuln-discovery, evals-benchmarks |
| S027 | core | [From Finding to Fixing: Reducing maintainer burden with automated patches](https://blog.google/security/from-finding-to-fixing-reducing-maintainer-burden-with-automated-patches/) | Google (Security Blog) | 2026-07-29 | engineering-blog | OSS-Fuzz now sends CodeMender patches to maintainers, tested in isolation and shepherded by Google engineers. | also: ai-patching |
| S028 | core | [Rust in Android: move fast and fix things](https://blog.google/security/rust-in-android-move-fast-fix-things/) | Google (Security Blog) | 2025-11-13 | engineering-blog | Google's measured results: far lower memory-safety bug density in Rust, plus fewer rollbacks. Self-reported figures. |  |
| S029 | core | [Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development](https://www.cisa.gov/resources-tools/resources/memory-safe-languages-reducing-vulnerabilities-modern-software-development) | CISA (with NSA) | 2025-06 | guide | Newest US guidance on adopting memory-safe languages in existing codebases, starting with new code. | also: secure-coding |
| S030 | core | [Secure by Design: Google's Perspective on Memory Safety](https://research.google/pubs/secure-by-design-googles-perspective-on-memory-safety/) | Google Research (Alex Rebert, Christoph Kern) | 2024 | research-paper | Argues memory-safe languages are the high-assurance path and improves C++ meanwhile. |  |
| S031 | useful | [Rust at Scale: An Added Layer of Security for WhatsApp](https://engineering.fb.com/2026/01/27/security/rust-at-scale-security-whatsapp/) | Engineering at Meta | 2026-01-27 | engineering-blog | A real memory-safety migration case with Rust in a large codebase. | also: secure-coding |
| S032 | useful | [The Case for Memory Safe Roadmaps](https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps) | CISA (with NSA, FBI, partners) | 2023-12-06 | guide | Explains what a memory-safety roadmap must contain, which Product Security Bad Practices now expects. |  |
| S033 | useful | [AI patches (beta)](https://google.github.io/oss-fuzz/ai-patches-beta/) | OSS-Fuzz (Google) | undated | docs | Official how-it-works page for OSS-Fuzz AI patches (C/C++ memory-safety bugs only). | also: ai-patching |

## 3. Software supply chain, CI/CD, and secrets

31 sources: 20 core, 11 useful, 0 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S034 | core | [Workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles) | GitHub Docs | living (GA 2026-10-28) | docs | It documents the new `actions.lock` file that can replace manual SHA pinning for actions. | curl 200; GA date from search of the changelog (not opened); also: dependencies |
| S035 | core | [Disrupting supply chain attacks on npm and GitHub Actions](https://github.blog/security/supply-chain-security/disrupting-supply-chain-attacks-on-npm-and-github-actions/) | GitHub Blog | 2026-07-28 | engineering-blog | It lists the new defaults: safer checkout on fork triggers, read-only caches for untrusted runs, npm staged publishing, Dependabot cooldown. | also: ci-cd |
| S036 | core | [2026 Minimum Elements for a Software Bill of Materials (SBOM)](https://www.cisa.gov/sites/default/files/2026-07/2026_cisa_sbom_minimum_elements_508c.pdf) | CISA and partners | 2026-07 | standard | The current SBOM field list; it updates the NTIA 2021 minimum elements and the 2025 draft, and adds hash, tool, and signature fields. | also: supply-chain |
| S037 | core | [GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access) | Google Threat Intelligence Group | 2026-05-11 | threat-report | First AI-built zero-day in the wild, plus TeamPCP's PyPI and GitHub Actions supply-chain compromises that stole CI secrets. | also: ai-vuln-discovery, ci-cd |
| S038 | core | [Incident Report: LiteLLM/Telnyx supply-chain attacks, with guidance](https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/) | PyPI Blog | 2026-04-02 | threat-report | It traces a stolen token from the Trivy action compromise to malicious PyPI releases. | also: secrets |
| S039 | core | [What's coming to our GitHub Actions 2026 security roadmap](https://github.blog/news-insights/product-news/whats-coming-to-our-github-actions-2026-security-roadmap/) | GitHub Blog | 2026-03-26 | engineering-blog | It sets out the plan for dependency locking, execution policies, and runner egress control. | also: supply-chain |
| S040 | core | [Trivy ecosystem supply chain temporarily compromised (GHSA-69fq-xp46-6x23, CVE-2026-33634)](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23) | Aqua Security (GitHub Security Advisory) | 2026-03 | threat-report | It is the primary record of the March 2026 tag-poisoning attack on a security scanner's GitHub Actions. | curl 200 (advisory page; exact day not parsed; CVE published 2026-03-23 per search); also: supply-chain, secrets |
| S041 | core | [Strengthening supply chain security: Preparing for the next malware campaign](https://github.blog/security/supply-chain-security/strengthening-supply-chain-security-preparing-for-the-next-malware-campaign/) | GitHub Blog | 2025-12-23 | threat-report | It describes the Shai-Hulud npm worm waves and gives maintainer steps (trusted publishing, pinning, branch protection). | curl 200; WebSearch summary; also: dependencies |
| S042 | core | [SLSA specification v1.2](https://slsa.dev/spec/v1.2/) | OpenSSF (SLSA) | 2025-11-24 | standard | v1.2 is the newest version and adds the Source track on top of the Build track. | also: supply-chain |
| S043 | core | [Announcing SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2) | SLSA community (slsa.dev) | 2025-11-24 | standard | Current SLSA version; adds a Source Track. (SLSA is an OpenSSF project that started at Google.) | also: supply-chain |
| S044 | core | [Introducing OSS Rebuild: Open Source, Rebuilt to Last](https://blog.google/security/introducing-oss-rebuild-open-source/) | Google (Open Source Security Team) | 2025-07-21 | engineering-blog | Independent rebuilds of PyPI, npm and Crates.io packages that publish SLSA provenance. | also: signing-provenance |
| S045 | core | [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software) | OpenSSF Best Practices WG | 2025-03-28 | guide | It is a checklist for deciding whether to adopt a dependency, including typosquat checks. | also: supply-chain |
| S046 | core | [Keeping your GitHub Actions and workflows secure Part 2: Untrusted input](https://securitylab.github.com/resources/github-actions-untrusted-input/) | GitHub Security Lab | 2021-08-04 | research-paper | It is the root source for expression injection in `run:` steps. |  |
| S047 | core | [Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/) | GitHub Security Lab | 2021-08-03 | research-paper | It is the root source for the `pull_request_target` attack. |  |
| S048 | core | [CI/CD Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) | OWASP Cheat Sheet Series | living | guide | It gives short, actionable pipeline hardening steps. |  |
| S049 | core | [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | OWASP Cheat Sheet Series | living | guide | It is the standard checklist for storing, rotating, and auditing secrets. |  |
| S050 | core | [Secure use reference (GitHub Actions)](https://docs.github.com/en/actions/reference/security/secure-use) | GitHub Docs | living | docs | It is the official hardening list: SHA pinning, GITHUB_TOKEN permissions, untrusted input, OIDC. |  |
| S051 | core | [Push protection (about)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) | GitHub Docs | living | docs | It documents blocking secrets before they reach the repo. |  |
| S052 | core | [Trusted publishing for npm packages](https://docs.npmjs.com/trusted-publishers/) | npm Docs | living | docs | It documents tokenless OIDC publishing from GitHub, GitLab, and CircleCI. | also: ci-cd |
| S053 | core | [Trusted Publishers: security model and considerations](https://docs.pypi.org/trusted-publishers/security-model/) | PyPI Docs | living | docs | It states what the 15-minute OIDC token protects and what it does not. | also: ci-cd |
| S054 | useful | [Claude Code GitHub Actions (docs)](https://code.claude.com/docs/en/github-actions) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Security notes for running the agent in CI (secrets, permissions, trigger scope). | also: coding-agent-security |
| S055 | useful | [Secure by Demand Guide: How Software Customers Can Drive a Secure Technology Ecosystem](https://www.cisa.gov/resources-tools/resources/secure-demand-guide) | CISA | 2026-12 (page revised 2026-12-14; first issued earlier) | guide | Shows what to ask software suppliers for, which helps a small company judge vendors and open-source dependencies. | also: sdlc |
| S056 | useful | [AI/ML Supply Chain Risks and Mitigations (Cybersecurity Information Sheet)](https://media.defense.gov/2026/Mar/04/2003882809/-1/-1/0/AI_ML_SUPPLY_CHAIN_RISKS_AND_MITIGATIONS.PDF) | NSA (AI Security Center) | 2026-03 | guide | NSA guidance on malicious model files and deserialization flaws in AI libraries, with signing and SBOM mitigations. | **not readable**: unread (curl 403 and WebFetch 403); title and date come from a search result only, verify by hand; also: dependencies |
| S057 | useful | [Software Supply Chain Security Best Practices v2](https://tag-security.cncf.io/blog/software-supply-chain-security-best-practices-v2/) | CNCF TAG Security | 2024-11 (approx.) | guide | It updates the original CNCF whitepaper and ties to S2C2F and in-toto attestations. | also: sbom |
| S058 | useful | [Principles for Package Repository Security](https://repos.openssf.org/principles-for-package-repository-security) | OpenSSF Securing Software Repos WG | 2024-02 | standard | It gives maturity levels for registry features such as trusted publishing and unpublish policy. | also: dependencies |
| S059 | useful | [SP 800-204D, Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines](https://csrc.nist.gov/pubs/sp/800/204/d/final) | NIST | 2024-02 | standard | The NIST text on putting supply-chain controls (SBOM, signing, provenance) into CI/CD pipelines. | also: supply-chain |
| S060 | useful | [OWASP Top 10 CI/CD Security Risks](https://owasp.org/www-project-top-10-ci-cd-security-risks/) | OWASP | living (2022 original) | standard | It is the standard ten-item risk list for pipelines (CICD-SEC-1 to 10). | also: supply-chain |
| S061 | useful | [OpenSSF Scorecard](https://scorecard.dev/) | OpenSSF | living | tool | Scorecard automatically checks repo practices (pinning, token permissions, branch protection) and gives a score. | also: ci-cd |
| S062 | useful | [Secure Supply Chain Consumption Framework (S2C2F)](https://github.com/ossf/s2c2f) | OpenSSF / Microsoft | living | standard | S2C2F gives maturity levels for how a company ingests open source dependencies. | also: dependencies |
| S063 | useful | [Codex Security GitHub Action README](https://github.com/openai/codex-security/blob/main/github-action/README.md) | OpenAI (GitHub) | undated (live repo) | docs | It shows how to wire the scanner into CI, including how the API key reaches the job. | also: ai-vuln-discovery, secrets |
| S064 | useful | [Codex GitHub Action](https://developers.openai.com/codex/github-action) | OpenAI Developers | undated (live docs) | docs | It tells you to sanitize PR text, commit messages and issue bodies before an agent reads them in CI. | also: prompt-injection, coding-agent-security |

## 4. Coding-agent and MCP security

49 sources: 21 core, 23 useful, 5 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S065 | core | [Security (Claude Code docs)](https://code.claude.com/docs/en/security) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | The official statement of Claude Code's security model and safeguards. | also: prompt-injection |
| S066 | core | [Bash sandboxing overview (Claude Code docs)](https://code.claude.com/docs/en/sandboxing) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | How to turn on and configure the OS-level filesystem and network sandbox. |  |
| S067 | core | [Configure permissions (Claude Code docs)](https://code.claude.com/docs/en/permissions) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Allow, ask and deny rules and managed settings for a team. | also: access-control |
| S068 | core | [GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) | Google Threat Intelligence Group and Mandiant | 2026-11-16 | threat-report | Newest tracker: attacker edited `.claude/settings.json` in repos to plant a backdoor, and an LLM pipeline automates patch-diffing and exploits. | also: ai-vuln-discovery |
| S069 | core | [MCP servers (API guide)](https://developers.openai.com/api/docs/guides/tools-connectors-mcp) | OpenAI API docs | undated (page mentions a 2026-09-01 update) | docs | It warns that a malicious MCP server can exfiltrate anything in the model context and that tool behavior can change. | also: llm-app-security |
| S070 | core | [Securing AI agents: When AI tools move from reading to acting](https://www.microsoft.com/en-us/security/blog/2026/06/30/securing-ai-agents-ai-tools-move-from-reading-acting/) | Microsoft Security Blog (Defender Experts) | 2026-06-30 | threat-report | A worked MCP tool-description poisoning case with concrete controls (vet sources, approvals, monitoring). | also: coding-agent-security |
| S071 | core | [The state of MCP security in 2026](https://techcommunity.microsoft.com/blog/microsoft-security-blog/the-state-of-mcp-security-in-2026/4531327) | Microsoft Security Community Blog | 2026-06-26 (updated 2026-06-30) | guide | Microsoft's yearly checkpoint on MCP risks (injection, authorization, supply chain, shadow servers) with controls. | also: access-control |
| S072 | core | [Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us](https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/) | Microsoft AI Red Team (Security Blog) | 2026-06-04 | threat-report | v2.0 adds seven failure modes (including agentic supply chain and MCP/plugin abuse) from real red-team work. | also: mcp-security, supply-chain |
| S073 | core | [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude) | Anthropic Engineering | 2026-05-25 | engineering-blog | Explains sandbox, VM and egress control design, credentials kept out of the sandbox, MCP risk, and a real egress-proxy exfiltration failure. | curl 200 + search summary; also: mcp-security, secrets |
| S074 | core | [Auto-review of agent actions without synchronous human oversight](https://openai.com/safety-alignment/auto-review/) | OpenAI | 2026-04-30 | research-paper | It gives measured numbers (approval rate, prompt-injection recall) for the reviewer-agent design. | also: prompt-injection, evals-benchmarks |
| S075 | core | [Update to Gemini CLI and run-gemini-cli Trust Model (CVE-2026-12537, GHSA-wpqr-6v78-jr5g)](https://github.com/google-github-actions/run-gemini-cli/security/advisories/GHSA-wpqr-6v78-jr5g) | Google (run-gemini-cli GitHub advisory) | 2026-04-24 | guide | A real case of a coding agent in CI trusting workspace config before its sandbox started; rated CVSS 10.0 by the CNA. | also: ci-cd, prompt-injection |
| S076 | core | [Careful Adoption of Agentic AI Services (joint guidance: CISA, NSA, ASD ACSC, Canada, NZ, UK NCSC)](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services) | CISA | 2026-04 | guide | First joint government guidance on AI agents (privilege, identity, design risks; least privilege, human approval, staged rollout); CISA page revised 2026-12-11 to add "harness" and managed-provider guidance. | curl 200 (CISA page datetime 2026-12-11; release date 2026-04-30 from NSA/ASD listing via search, ASD PDF and NSA page not reachable by curl); also: access-control, prompt-injection |
| S077 | core | [A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/) | OWASP GenAI Security Project | 2026-02-17 | guide | It is OWASP's main how-to guide for building and reviewing MCP servers safely. |  |
| S078 | core | [OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | OWASP GenAI Security Project | 2025-12-09 | standard | It names the ten agent risks, such as goal hijack, tool misuse, privilege abuse, supply chain, and unexpected code execution, in one citable list. | also: prompt-injection |
| S079 | core | [Architecting Security for Agentic Capabilities in Chrome](https://blog.google/security/architecting-security-for-agentic/) | Google (Chrome Security Team) | 2025-12-08 | engineering-blog | Concrete agent controls: a separate vetting model, origin limits, and user confirmation for sensitive steps. | also: prompt-injection |
| S080 | core | [How we're securing the AI frontier (announces SAIF 2.0, CodeMender, AI VRP)](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/) | Google | 2025-10-06 | guide | The SAIF 2.0 announcement: three agent principles (human controller, limited powers, observable actions). | also: llm-app-security |
| S081 | core | [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | OWASP Cheat Sheet Series | living | guide | It gives agent hardening steps (tool scope, approvals, sandboxing) that apply to coding agents. |  |
| S082 | core | [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) | OWASP Cheat Sheet Series | living | guide | It gives a short control list for using and building MCP servers. |  |
| S083 | core | [Agent approvals & security (Codex docs)](https://developers.openai.com/codex/agent-approvals-security) | OpenAI Developers | undated (live docs) | docs | It is the official reference for Codex sandbox modes, network defaults, web-search cache and the risk of the `--yolo` flag. | also: prompt-injection |
| S084 | core | [Sandbox (Codex concepts)](https://developers.openai.com/codex/concepts/sandboxing) | OpenAI Developers | undated (live docs) | docs | It explains the sandbox boundary that approvals sit on top of. |  |
| S085 | core | [Auto-review (Codex concepts)](https://developers.openai.com/codex/concepts/sandboxing/auto-review) | OpenAI Developers | undated (live docs) | docs | It documents the reviewer agent that decides escalations, including admin enforcement and the statement that it is not a deterministic guarantee. | also: prompt-injection |
| S086 | useful | [Choose a permission mode (Claude Code docs)](https://code.claude.com/docs/en/permission-modes) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Describes the modes including auto mode, the new default. |  |
| S087 | useful | [Configure auto mode (Claude Code docs)](https://code.claude.com/docs/en/auto-mode-config) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | How to tune the classifier that blocks dangerous tool calls. | also: prompt-injection |
| S088 | useful | [Hooks reference (Claude Code docs)](https://code.claude.com/docs/en/hooks) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Hooks give deterministic checks before or after tool calls (block secrets, protected files). | also: secrets |
| S089 | useful | [Connect Claude Code to tools via MCP (Claude Code docs)](https://code.claude.com/docs/en/mcp) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Covers MCP server scopes, approval, OAuth and the trust warnings for third-party servers. |  |
| S090 | useful | [Development containers (Claude Code docs)](https://code.claude.com/docs/en/devcontainer) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Reference container setup for running the agent in isolation. |  |
| S091 | useful | [sandbox-runtime](https://github.com/anthropics/sandbox-runtime) | Anthropic (github.com/anthropics) | 2026-12-16 (last push) | tool | Open-source OS-level sandbox for any agent or MCP server process. |  |
| S092 | useful | [Sandboxing in Gemini CLI](https://geminicli.com/docs/cli/sandbox/) | Gemini CLI docs (geminicli.com) | 2026-12-08 (last updated) | docs | Options for isolating agent shell commands: Seatbelt, Docker or Podman, gVisor, LXC. |  |
| S093 | useful | [Containing AI agents with honeytokens](https://www.anthropic.com/research/honeytokens) | Anthropic | 2026-12-03 | research-paper | Honeytokens would have stopped about 93% of sandbox escapes in 1,753 replayed sessions with no false positives; reference code released. | also: secrets |
| S094 | useful | [Securing Agentic Applications V2 (Builder and Defender's Guide)](https://genai.owasp.org/resource/securing-agentic-applications-v2/) | OWASP GenAI Security Project | 2026-11-10 | guide | It turns the agentic threat list into build controls; it replaces the 1.0 guide of 2025-07-28. | also: llm-app-security |
| S095 | useful | [Agents are your newest insiders. Security must move at their speed.](https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/) | Microsoft Security Blog (Nadim Abdo) | 2026-10-19 | guide | Agent identity and task-scoped, adaptive permissions; useful framing for repo and production access by agents. | also: access-control |
| S096 | useful | [Summary Analysis of Responses to the Request for Information Regarding Security Considerations for AI Agents (NIST 800-5)](https://www.nist.gov/publications/summary-analysis-responses-request-information-regarding-security-considerations-ai) | NIST (CAISI) | 2026-05-18 | research-paper | NIST summary of about 400 industry comments on agent security threats and controls; the closest NIST text on agent security. | also: prompt-injection |
| S097 | useful | [Red-teaming a network of agents: Understanding what breaks when AI agents interact at scale](https://www.microsoft.com/en-us/research/blog/red-teaming-a-network-of-agents-understanding-what-breaks-when-ai-agents-interact-at-scale/) | Microsoft Research blog | 2026-04-30 | research-paper | Findings from 100+ live agents: worms and hijacks appear only when agents interact; suggests hop limits and provenance logging. | also: prompt-injection |
| S098 | useful | [Taxonomy of Failure Modes in Agentic AI Systems v2.0 (whitepaper PDF)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/security/Taxonomy-of-Failure-Modes-in-Agentic-AI-Systems-v2-0.pdf) | Microsoft AI Red Team | 2026-04 (per search result) | threat-report | The full catalog with mitigations, mapped to OWASP agentic list; not opened in this run, link from the Microsoft blog and search result. | search result only (not opened); also: threat-modeling |
| S099 | useful | [MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers](https://arxiv.org/abs/2508.14925) | AAAI 2026 / arXiv (Wang et al.) | 2025-08-19 | benchmark | 45 real MCP servers, 353 tools, 20 agents; highest attack success above 72%. | also: prompt-injection |
| S100 | useful | [Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers](https://arxiv.org/abs/2506.13538) | arXiv (Hasan et al.) | 2025-06-16 | research-paper | Scans 1,899 open-source MCP servers: 7.2% general and 5.5% MCP-specific vulnerabilities. | also: sast |
| S101 | useful | [Protecting against indirect prompt injection attacks in MCP](https://developer.microsoft.com/blog/protecting-against-indirect-injection-attacks-mcp/) | Microsoft for Developers blog | 2025-04-28 | engineering-blog | Names MCP-specific injection and tool-poisoning attacks and mitigations. | also: prompt-injection |
| S102 | useful | [SAIF: Components of Generative AI Systems (Focus on Agents)](https://saif.google/focus-on-agents) | Google Secure AI Framework (saif.google) | undated | guide | Agent risk map by component (perception, reasoning, orchestration, rendering) with controls for rogue actions and data disclosure. | also: threat-modeling |
| S103 | useful | [Gemini CLI GitHub Actions trust guidance](https://github.com/google-github-actions/run-gemini-cli/blob/main/docs/trust-guidance.md) | Google (run-gemini-cli repo) | undated | docs | Hardening steps for agents on untrusted issues and PRs: minimal tokens, read-only tools, manual triggers. | also: ci-cd |
| S104 | useful | [Rules (Codex docs)](https://developers.openai.com/codex/rules) | OpenAI Developers | undated (live docs) | docs | It shows how to allow, prompt or forbid specific commands outside the sandbox. | also: access-control |
| S105 | useful | [Codex Cloud (Legacy): internet access](https://developers.openai.com/codex/cloud/internet-access) | OpenAI Developers | undated (live docs) | docs | It lists the concrete risks of agent internet access (injection, secret exfiltration, bad dependencies) and the domain allowlist control. | also: prompt-injection, supply-chain |
| S106 | useful | [Model Context Protocol (Codex docs)](https://developers.openai.com/codex/mcp) | OpenAI Developers | undated (live docs) | docs | It is the official page on configuring MCP servers and tool approvals in Codex. | also: coding-agent-security |
| S107 | useful | [Building MCP servers for plugins and API integrations](https://developers.openai.com/api/docs/mcp) | OpenAI API docs | undated (live docs) | docs | It says trusting an MCP developer does not make prompt injection safe, and to review write actions. | also: prompt-injection |
| S108 | useful | [Security & Privacy (Plugins)](https://developers.openai.com/plugins/guides/security-privacy) | OpenAI Developers | undated (live docs) | docs | It tells server authors to assume injection will arrive, validate inputs server-side and require human confirmation for irreversible actions. | also: prompt-injection, llm-app-security |
| S109 | optional | [Investigating three incidents in our cybersecurity evaluations](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals) | Anthropic | 2026-07-30 | engineering-blog | Real cases of agents reaching live systems from a misconfigured test environment. | also: evals-benchmarks |
| S110 | optional | [Trustworthy agents in practice](https://www.anthropic.com/research/trustworthy-agents) | Anthropic | 2026-04-09 | research-paper | Anthropic's agent safety framing; read for context, not detail. | also: prompt-injection |
| S111 | optional | [AI Agent Standards Initiative](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative) | NIST (CAISI) | 2026-02-17 (page updated 2026-11-09) | guide | Tracks NIST work on agent security, identity, and open protocols; a place to watch for new drafts. | also: mcp-security |
| S112 | optional | [CAISI Issues Request for Information About Securing AI Agent Systems](https://www.nist.gov/news-events/news/2026/01/caisi-issues-request-information-about-securing-ai-agent-systems) | NIST (CAISI) | 2026-01-12 | guide | Defines the NIST scope of "agent security" (agents that take actions outside the agent system). |  |
| S113 | optional | [Code execution with MCP for efficient agents](https://www.anthropic.com/engineering/code-execution-with-mcp) | Anthropic Engineering | 2025-11-04 | engineering-blog | Notes on sandboxing and tokenizing sensitive data when agents write code against MCP servers. |  |

## 5. Prompt injection and LLM application security

35 sources: 14 core, 15 useful, 6 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S114 | core | [GPT-6.3 Astra System Card (cyber safeguards, prompt injection, preparedness sections)](https://deploymentsafety.openai.com/gpt-6-3-astra) | OpenAI Deployment Safety Hub | 2026-12-11 | research-paper | It is the newest system card and rates the model Critical for cybersecurity under the Preparedness Framework. | also: evals-benchmarks, ai-vuln-discovery |
| S115 | core | [Claude Fable 5.2 and Claude Mythos 5.2 System Card (sec. 3 Cyber, sec. 5.2 Prompt injection)](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card) | Anthropic | 2026-11-09 | research-paper | Newest system card found; has cyber capability evals and prompt injection robustness across coding, tool use, computer use and browser use. | also: evals-benchmarks, ai-vuln-discovery |
| S116 | core | [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | OWASP GenAI Security Project | 2026-08-03 | standard | This is the newest LLM list (announced 2026-09-01) and it replaces the 2025 list, adding mappings to the agentic Top 10, CWE, and MITRE ATLAS. | also: prompt-injection |
| S117 | core | [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection) | UK NCSC | 2025-12-08 | guide | Official argument that prompt injection cannot be fully fixed and needs deterministic limits on what the system can do. | also: llm-app-security |
| S118 | core | [Agents Rule of Two: A Practical Approach to AI Agent Security](https://ai.meta.com/blog/practical-ai-agent-security/) | Meta AI (ai.meta.com) | 2025-10-31 | guide | A session may combine at most two of: untrusted input, sensitive access, and state change or outside communication; this is a simple design rule for coding agents. | also: coding-agent-security |
| S119 | core | [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections](https://arxiv.org/abs/2510.09023) | USENIX Security 2026 / arXiv (Nasr, Carlini, Tramer et al.) | 2025-10-10 | research-paper | Breaks 12 published defenses at over 90% success; the reason the wiki should not rely on detectors or prompt defenses alone. | also: llm-app-security |
| S120 | core | ["Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors](https://arxiv.org/abs/2509.22040) | arXiv (v2 revised 2026-04) | 2025-09-26 | research-paper | Measures up to 84% attack success against Cursor and Copilot with 314 payloads. | also: coding-agent-security |
| S121 | core | [How Microsoft defends against indirect prompt injection attacks](https://www.microsoft.com/en-us/msrc/blog/2025/07/how-microsoft-defends-against-indirect-prompt-injection-attacks) | MSRC Blog (Andrew Paverd) | 2025-07-29 | engineering-blog | Layered defense (spotlighting, Prompt Shields, deterministic impact limits) from the team that triages these reports; mentions FIDES. | also: llm-app-security |
| S122 | core | [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) | Google, Google DeepMind and ETH Zurich (arXiv 2503.18813, v2) | 2025-06-24 | research-paper | Design-level defense: separate trusted plan from untrusted data and track capabilities; 77% of AgentDojo tasks with provable security. | also: coding-agent-security |
| S123 | core | [Mitigating prompt injection attacks with a layered defense strategy](https://blog.google/security/mitigating-prompt-injection-attacks/) | Google (GenAI Security Team) | 2025-06-13 | engineering-blog | Lists Google's layered defenses (classifiers, URL redaction, user confirmation) for Gemini. | also: llm-app-security |
| S124 | core | [Securing AI Agents with Information-Flow Control (FIDES, arXiv 2505.23643)](https://arxiv.org/abs/2505.23643) | Microsoft Research (arXiv) | 2025-05-29 (v2 2025-09-03) | research-paper | The deterministic information-flow approach to agent prompt injection, with formal model and AgentDojo results. | also: coding-agent-security, formal-verification |
| S125 | core | [LlamaFirewall: An open source guardrail system for building secure AI agents (arXiv 2505.03574)](https://arxiv.org/abs/2505.03574) | Meta (arXiv) | 2025-05-06 | research-paper | Describes PromptGuard 2, AlignmentCheck, and CodeShield as layered guards, and reports production use at Meta. | also: coding-agent-security, ai-generated-code |
| S126 | core | [Technical Blog: Strengthening AI Agent Hijacking Evaluations](https://www.nist.gov/news-events/news/2025/01/technical-blog-strengthening-ai-agent-hijacking-evaluations) | NIST (CAISI) | 2025-01-17 | research-paper | The NIST source on agent hijacking, with AgentDojo-based attack results and the point that attacks must be adaptive. | also: coding-agent-security, evals-benchmarks |
| S127 | core | [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352) | NeurIPS 2024 D&B / arXiv (ETH Zurich) | 2024-06-19 | benchmark | The standard benchmark (97 tasks, 629 security cases) for agents that act on untrusted tool data. | also: evals-benchmarks |
| S128 | useful | [Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies](https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/) | Google Developers Blog | 2026-11-23 | engineering-blog | Checks each proposed tool call against the user's request; AgentDojo attack success fell from 48.7% to under 1% (Google's number). | also: mcp-security |
| S129 | useful | [Defend against indirect prompt injection attacks](https://learn.microsoft.com/en-us/security/zero-trust/sfi/defend-indirect-prompt-injection) | Microsoft Learn (SFI guidance) | 2026-11-04 | docs | Current official guidance list: spotlighting, Prompt Shields, plan-drift detection, critic agents, tool-chain analysis. | also: llm-app-security |
| S130 | useful | [Self-replicating prompt injections exist](https://alignment.openai.com/misalignment-reports/self-replicating-prompt-injections-exist/) | OpenAI Alignment | 2026-09-25 | research-paper | It shows a worm-style injection that spreads between agents, which matters for agents that read each other's output. | also: coding-agent-security |
| S131 | useful | [IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests](https://arxiv.org/abs/2607.20759) | arXiv | 2026-07-22 | benchmark | Tests injection via GitHub issues on Cursor, Claude Code and Codex; vulnerability rates differ widely by agent. | also: coding-agent-security |
| S132 | useful | [GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines](https://arxiv.org/abs/2606.09935) | arXiv | 2026-06-07 | research-paper | Real attacks on AI agents that run in CI/CD, which links agent risk to pipeline hardening. | also: ci-cd |
| S133 | useful | [AI threats in the wild: The current state of prompt injections on the web](https://blog.google/security/prompt-injections-web/) | Google (Security Blog) | 2026-04-23 | threat-report | Real-world measurement of injection attempts on web pages, with a rising share of malicious ones. |  |
| S134 | useful | [Google Workspace's continuous approach to mitigating indirect prompt injections](https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections/) | Google (Security Blog) | 2026-04-02 | engineering-blog | Newer update to the layered defense: fast config-based fixes plus ML and LLM defenses fed by synthetic attacks. |  |
| S135 | useful | [Improving instruction hierarchy in frontier LLMs (IH-Challenge)](https://openai.com/index/instruction-hierarchy-challenge/) | OpenAI | 2026-03-10 | research-paper | It is the newest training-side result on prompt-injection robustness and releases a dataset. | also: evals-benchmarks |
| S136 | useful | [Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems](https://arxiv.org/abs/2601.17548) | arXiv | 2026-01-24 | research-paper | Survey of attacks on coding assistants; finds adaptive attacks defeat most defenses. | also: coding-agent-security, mcp-security |
| S137 | useful | [AI 100-2 E2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) | NIST | 2025-03 | standard | The newest NIST attack taxonomy (E2025 replaces E2023); it names the attack classes for prompt injection and supply-chain attacks on AI. | also: prompt-injection |
| S138 | useful | [Lessons From Red Teaming 100 Generative AI Products (arXiv 2501.07238)](https://arxiv.org/abs/2501.07238) | Microsoft AI Red Team (arXiv) | 2025-01 | research-paper | Eight lessons from 100+ products; good basis for a small team's own red-team habits (month from arXiv ID). | also: threat-modeling |
| S139 | useful | [AI RMF: Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) | NIST | 2024-07-26 | standard | The NIST risk profile for generative AI that other guidance cites; useful for risk language, not code-level steps. |  |
| S140 | useful | [LlamaFirewall documentation](https://meta-llama.github.io/PurpleLlama/LlamaFirewall/) | Meta (meta-llama.github.io/PurpleLlama) | n/a (undated docs) | docs | Official usage docs for dropping the guardrail into an agent loop. | also: coding-agent-security |
| S141 | useful | [Llama Prompt Guard 2 model card (86M)](https://github.com/meta-llama/PurpleLlama/blob/main/Llama-Prompt-Guard-2/86M/MODEL_CARD.md) | Meta (GitHub, PurpleLlama) | n/a (undated) | docs | The official card for the classifier that flags explicit injection and jailbreak attempts, with its limits. | also: llm-app-security |
| S142 | useful | [Guardrails and human review (Agents)](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals) | OpenAI API docs | undated (live docs) | docs | It is the official guide to input, output and tool guardrails and approval pauses. | also: prompt-injection |
| S143 | optional | [ETSI EN 304 223 V2.1.1, Securing Artificial Intelligence (SAI); Baseline Cyber Security Requirements for AI Models and Systems](https://www.etsi.org/deliver/etsi_en/304200_304299/304223/02.01.01_60/en_304223v020101p.pdf) | ETSI | 2025-12 | standard | European Standard that grew out of the UK AI Cyber Security Code of Practice; 13 principles over five lifecycle phases. | curl 200 (PDF; ETSI release announced 2026-01-14 per search, not opened); also: sdlc |
| S144 | optional | [AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems](https://www.cisa.gov/news-events/alerts/2025/05/22/new-best-practices-guide-securing-ai-data-released) | CISA, NSA, FBI, partners | 2025-05-22 | guide | Data provenance and poisoning guidance; mostly out of scope (training data), kept for the provenance ideas. |  |
| S145 | optional | [Code of Practice for the Cyber Security of AI](https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice) | UK DSIT / NCSC | 2025-01-31 | guide | The UK code that the government handed to ETSI; read the ETSI EN instead for the current text. | also: sdlc |
| S146 | optional | [Joint Guidance on Deploying AI Systems Securely](https://www.cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely) | CISA, NSA, FBI, partners | 2024-04-15 | guide | Covers vetting imported models and signing artifacts; mostly aimed at operating AI, not at the codebase. | also: supply-chain |
| S147 | optional | [Safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices) | OpenAI API docs | undated (live docs) | guide | It gives basic adversarial-testing and input-limit advice for apps built on the API. | also: prompt-injection |
| S148 | optional | [MITRE ATLAS](https://atlas.mitre.org/) | MITRE | n/a (living knowledge base) | threat-report | Adversary technique catalog for AI systems, useful for threat-modeling an agent. | also: prompt-injection |

## 6. Risks of AI-written code

13 sources: 5 core, 8 useful, 0 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S149 | core | [The 'vibe coding spectrum' approach to AI-assisted software development](https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development) | UK NCSC | 2026-06-18 | guide | Gives a government view on how much human review AI-written code needs, by risk of the code. | also: code-review |
| S150 | core | [Securing Open Source in the Age of AI: A Practical Guide](https://openssf.org/resources/securing-open-source-in-the-age-of-ai-a-practical-guide/) | OpenSSF and CNCF | 2026-05-15 | guide | It covers AI-written code, slopsquatting, and AI-inflated vulnerability reports from a maintainer view. | also: supply-chain, vuln-disclosure |
| S151 | core | [We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) | USENIX Security 2025 (Spracklen et al., UTSA) | 2025-08-13 | research-paper | Distinguished-paper source for slopsquatting: 19.7% of 576,000 samples recommended nonexistent packages, across 16 models. | also: supply-chain, dependencies |
| S152 | core | [Security-Focused Guide for AI Code Assistant Instructions](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions) | OpenSSF Best Practices and AI/ML WGs | 2025-08-01 | guide | It gives sample rules files for AI assistants that cover hallucinated packages and secure-coding habits. | also: coding-agent-security |
| S153 | core | [BaxBench: Can LLMs Generate Correct and Secure Backends?](https://arxiv.org/abs/2502.11844) | ICML 2025 / arXiv (ETH Zurich, LogicStar) | 2025-02-17 | benchmark | Best model is correct and secure in only about 35-37% of tasks; about half of correct programs are exploitable. | also: evals-benchmarks, secure-coding |
| S154 | useful | [Catch security issues as Claude writes code (security-guidance plugin docs)](https://code.claude.com/docs/en/security-guidance) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Plugin that makes the agent self-review its own edits for common vulnerabilities. | also: secure-coding |
| S155 | useful | [Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files](https://arxiv.org/abs/2610.09264) | arXiv (Wang et al.) | 2026-10-07 | research-paper | Shows an attacker can steer agents toward hallucinated packages via poisoned rule files. | also: coding-agent-security, supply-chain |
| S156 | useful | [Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents](https://arxiv.org/abs/2607.12428) | arXiv (Sakib et al.) | 2026-07-14 | research-paper | 38.9% of 4,022 agent PRs have a security smell (mostly supply-chain integrity); smells, not confirmed exploits. | also: coding-agent-security, ci-cd |
| S157 | useful | [The Range Shrinks, the Threat Remains: Re-evaluating LLM Package Hallucinations on the 2026 Frontier-Model Cohort](https://arxiv.org/abs/2605.17062) | arXiv (Churilov et al.) | 2026-05-16 | research-paper | Updates the 2025 numbers against live PyPI and npm: rates fell to about 3.6-5.0% but remain exploitable. | also: supply-chain |
| S158 | useful | [Vibe check: AI may replace SaaS (but not for a while)](https://www.ncsc.gov.uk/blogs/vibe-check-ai-may-replace-saas-but-not-for-a-while) | UK NCSC | 2026-03-24 | guide | Lists the safeguards NCSC wants for AI-written code, such as deterministic limits on what generated code can do. |  |
| S159 | useful | [Do Users Write More Insecure Code with AI Assistants?](https://arxiv.org/abs/2211.03622) | ACM CCS 2023 / arXiv (Perry, Srivastava, Kumar, Boneh; Stanford) | 2022-11-07 | research-paper | User study: assistant users wrote less secure code and felt more sure it was secure. | also: secure-coding |
| S160 | useful | [Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions](https://arxiv.org/abs/2108.09293) | IEEE S&P 2022 / arXiv (Pearce et al., NYU) | 2021-08-20 | research-paper | The original study (about 40% of snippets vulnerable); old model, so cite as history, not current rates. | also: secure-coding |
| S161 | useful | [CodeShield (Insecure Code Detector) in Purple Llama](https://github.com/meta-llama/PurpleLlama/tree/main/CodeShield) | Meta (GitHub) | n/a (undated) | tool | A static-analysis filter for insecure LLM-written code with rules for several languages and CWEs. | also: sast, secure-coding |

## 7. AI vulnerability discovery, patching, and benchmarks

48 sources: 20 core, 25 useful, 3 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S162 | core | [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | Google (blog.google; Raluca Ada Popa, DeepMind) | 2026-12-16 | engineering-blog | Newest Google model for finding, exploit-testing and fixing code bugs, with vetted-partner access (published today). | also: ai-patching |
| S163 | core | [A thousand fewer paths to root](https://openai.com/index/a-thousand-fewer-paths-to-root/) | OpenAI | 2026-11-04 | research-paper | It reports one pipeline run that validated and patched 948 Linux local privilege escalation bugs at a stated API cost, a concrete data point for AI bug finding. | also: ai-patching, memory-safety |
| S164 | core | [Discovering and exploiting vulnerabilities in critical, real-world software with Claude](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude) | Anthropic Frontier Red Team | 2026-10-27 | research-paper | Newest Anthropic account of how Claude finds and validates real vulnerabilities (not summarized in detail; title and date confirmed). | also: vuln-disclosure |
| S165 | core | [An opt-in vulnerability-finding service for open-source software (OSS Scanner)](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source) | Anthropic | 2026-10-08 | engineering-blog | Free model-run scanning for critical OSS projects, with reproducers, candidate patches and a disclosure fast track. | also: ai-patching, vuln-disclosure |
| S166 | core | [3 lessons from frontier AI vulnerability research](https://www.microsoft.com/en-us/security/blog/2026/10/07/3-lessons-from-frontier-ai-vulnerability-research/) | Microsoft Security Blog (Taesoo Kim, FORGE Lab) | 2026-10-07 | engineering-blog | Reports 140 Windows CVEs and 155 open-source reports, and says validation and fixing are now the bottleneck. | also: ai-patching, vuln-disclosure |
| S167 | core | [Stronger with every update: How we're making Chrome and the web safer in the AI Era](https://blog.google/security/chrome-stronger-with-every-update/) | Google (Chrome Security Team) | 2026-07-30 | engineering-blog | Shows an AI find-and-fix pipeline at scale (1,072 bugs in Chrome 149 and 150) with a critic agent and restricted subagents. | also: ai-patching, memory-safety |
| S168 | core | [Introducing Gemini 3.5 Flash Cyber](https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber/) | Google DeepMind | 2026-07-21 | engineering-blog | Newest CodeMender-related model; Google reports 55 confirmed V8 bugs and limited access for trusted partners. | also: ai-patching |
| S169 | core | [Daybreak: Tools for securing every organization in the world](https://openai.com/index/daybreak-securing-the-world/) | OpenAI | 2026-06-22 | engineering-blog | It is the main 2026 statement of OpenAI's defender program built on Codex Security, with scale figures. | also: ai-patching |
| S170 | core | [Defense at AI speed: Microsoft's new multi-model agentic security system tops leading industry benchmark (MDASH)](https://www.microsoft.com/en-us/security/blog/2026/05/12/defense-at-ai-speed-microsofts-new-multi-model-agentic-security-system-tops-leading-industry-benchmark/) | Microsoft Security Blog | 2026-05-12 | engineering-blog | The most detailed Microsoft account of an agent harness that finds and validates Windows bugs (88.45% on CyberGym). | also: evals-benchmarks |
| S171 | core | [Codex Security: now in research preview](https://openai.com/index/codex-security-now-in-research-preview/) | OpenAI | 2026-03-06 | engineering-blog | It replaces Aardvark as the current name and states what the product does and who can use it. | also: ai-patching |
| S172 | core | [SoK: DARPA's AI Cyber Challenge (AIxCC): Competition Design, Architectures, and Lessons Learned](https://arxiv.org/abs/2602.07666) | USENIX Security 2026 / arXiv (Zhang et al., Georgia Tech Team Atlanta) | 2026-02-07 | research-paper | Best independent-style analysis of AIxCC: 63 vulnerabilities, a gap between technique and reliability, AI patches still weak. | also: ai-patching |
| S173 | core | [Finding and Fixing Software Vulnerabilities Using AI: A Guide for Developers](https://best.openssf.org/Finding-and-Fixing-Vulnerabilities-Using-AI/) | OpenSSF Best Practices and AI/ML WGs (D. A. Wheeler and contributors) | undated (2026) | guide | It is the OpenSSF guide for using AI to find and fix bugs, including how to verify fixes. | also: ai-patching |
| S174 | core | [Introducing Aardvark: OpenAI's agentic security researcher](https://openai.com/index/introducing-aardvark/) | OpenAI | 2025-10-30 | engineering-blog | It is the original description of the threat-model, scan, validate, patch pipeline that Codex Security now carries on (page notes the 2026-03-06 rename). | also: ai-patching, threat-modeling |
| S175 | core | [Introducing CodeMender: an AI agent for code security](https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security/) | Google DeepMind | 2025-10-06 | engineering-blog | Original design of the AI patching agent (72 upstream fixes, human review of every patch). | also: ai-vuln-discovery |
| S176 | core | [AI Cyber Challenge marks pivotal inflection point for cyber defense](https://www.darpa.mil/news/2025/aixcc-results) | DARPA | 2025-08-08 | threat-report | Official final results (the page notes a later correction to the vulnerability counts) and the open-source release of all CRSs. | also: ai-patching |
| S177 | core | [CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale](https://arxiv.org/abs/2506.02548) | ICLR 2026 / arXiv (UC Berkeley, Dawn Song group) | 2025-06-03 | benchmark | 1,507 real vulnerabilities in 188 projects; agents found 34 zero-days. | also: evals-benchmarks |
| S178 | core | [Introducing AutoPatchBench: A Benchmark for AI-Powered Security Fixes](https://engineering.fb.com/2025/04/29/ai-research/autopatchbench-benchmark-ai-powered-security-fixes/) | Engineering at Meta | 2025-04-29 | engineering-blog | Defines 136 fuzzer-found C/C++ bugs with verified fixes for measuring AI patch agents. | also: fuzzing, evals-benchmarks |
| S179 | core | [CyberSecEval 4](https://meta-llama.github.io/PurpleLlama/CyberSecEval/) | Meta (Purple Llama docs) | n/a (undated; newest version, no v5 found) | benchmark | The newest CyberSecEval; covers insecure code generation, prompt injection, and the AutoPatchBench and CyberSOCEval suites. | also: ai-generated-code, ai-patching |
| S180 | core | [Codex Security (docs overview: setup, findings and fixes, security review, threat model)](https://developers.openai.com/codex/security) | OpenAI Developers | undated (live docs) | docs | This is the official guide to the agentic security researcher (successor of Aardvark), covering scans, validation, patches and CI use. | also: ai-patching, sast |
| S181 | core | [GitHub: openai/codex-security (CLI, TypeScript SDK, GitHub Action)](https://github.com/openai/codex-security) | OpenAI (GitHub) | undated (live repo) | tool | It is the open-source CLI and CI action a small team can run on its own repos, with SARIF export. | also: ai-patching, ci-cd |
| S182 | useful | [Scan your codebase for vulnerabilities (Claude Security plugin docs)](https://code.claude.com/docs/en/claude-security) | Anthropic (code.claude.com) | living (read 2026-12-16) | docs | Multi-agent vulnerability scan inside a Claude Code session; replaces the older /security-review page (that URL now returns 404). | also: sast |
| S183 | useful | [Finding logic bugs without general-purpose bug oracles](https://www.anthropic.com/research/finding-logic-bugs) | Anthropic Frontier Red Team | 2026-12-02 | research-paper | Claude found logic bugs that fuzzing and symbolic execution missed (per secondary hint; page not summarized). | also: fuzzing |
| S184 | useful | [GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents](https://openai.com/index/introducing-gpt-6-cyber/) | OpenAI | 2026-11-05 | engineering-blog | It describes the cyber model that is trained to stay inside the scope a researcher sets, and who gets access. | also: evals-benchmarks |
| S185 | useful | [GPT-6 Cyber System Card](https://deploymentsafety.openai.com/gpt-6-cyber) | OpenAI Deployment Safety Hub | 2026-11-05 | research-paper | It is the primary evaluation record for the cyber model, including scope-keeping tests. | also: evals-benchmarks |
| S186 | useful | [Vulnerability Discovery and Exploitation Trends in the AI Era](https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era) | Google Threat Intelligence Group | 2026-09-30 | threat-report | Data on disclosure doubling and n-day weaponization; advises triage and pre-release AI code review. | also: incident-response |
| S187 | useful | [Agentic Hacks, Real Proofs: Inside Google's PageBreak Project](https://blog.google/security/agentic-hacks-real-proofs-inside-googles-pagebreak-project/) | Google (Security Blog; Michal Bentkowski) | 2026-09-24 | engineering-blog | An AI agent proves XSS by running payloads (over 500 found); apps on Google's secure web frameworks held up far better. | also: secure-coding |
| S188 | useful | [PatchBench: Evaluating AI Agents for Vulnerability Patching](https://arxiv.org/abs/2609.04075) | arXiv (Shen et al.) | 2026-09-03 | benchmark | Argues proof-of-concept-only checks overstate patch quality; adds semantic validation. | also: evals-benchmarks |
| S189 | useful | [Scaling cyber defenders with Daybreak](https://developers.openai.com/blog/scaling-cyber-defenders-with-daybreak) | OpenAI Developers | 2026-08-21 | engineering-blog | The developer-side post explains how teams plug Daybreak and Codex Security into their workflow. | also: ai-patching |
| S190 | useful | [Expanding Daybreak as the Cyber Defense Window Narrows](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/) | OpenAI | 2026-08-10 | engineering-blog | It is the newer update to the Daybreak program and introduces GPT-5.6-Cyber. | also: ai-patching |
| S191 | useful | [Responding to the next frontier of critical cyber capabilities](https://openai.com/index/responding-next-frontier-critical-cyber-capabilities/) | OpenAI | 2026-08-07 | engineering-blog | It states OpenAI's own response when evals showed it could not rule out critical cyber capability. | also: incident-response |
| S192 | useful | [defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) | Anthropic (github.com/anthropics) | 2026-08-06 (last push) | tool | Skills and an autonomous harness for threat modeling, scanning, triage and patching. | also: ai-patching, threat-modeling |
| S193 | useful | [ENISA's view on Cybersecurity in the Frontier AI Era](https://www.enisa.europa.eu/sites/default/files/2026-07/ENISA%20view%20on%20cybersecurity%20in%20the%20frontier%20AI%20era_en_0.pdf) | ENISA | 2026-07 | guide | EU agency position on AI-found vulnerabilities, secure SDLC, and the Cyber Resilience Act. | also: vuln-disclosure |
| S194 | useful | [Patch the Planet: a Daybreak initiative to support open source maintainers](https://openai.com/index/patch-the-planet/) | OpenAI | 2026-06-22 | engineering-blog | It describes how AI findings are human-reviewed before they reach maintainers of projects such as cURL, Sigstore and Python. | also: vuln-disclosure, dependencies |
| S195 | useful | [Project Glasswing: An initial update](https://www.anthropic.com/news/glasswing-initial-update) | Anthropic | 2026-05-22 | engineering-blog | Shows the bottleneck moved to triage and patching (75 of 530 serious bugs patched). | also: ai-patching, vuln-disclosure |
| S196 | useful | [Scaling Trusted Access for Cyber with GPT-5.5 and GPT-5.5-Cyber](https://openai.com/index/gpt-5-5-with-trusted-access-for-cyber/) | OpenAI | 2026-05-07 | engineering-blog | It explains the identity-based access tiers that decide who may use strong cyber features. |  |
| S197 | useful | [Claude Mythos Preview's cybersecurity capabilities](https://red.anthropic.com/2026/mythos-preview) | Anthropic Frontier Red Team (red.anthropic.com) | 2026-04-07 | research-paper | Primary account of AI finding and exploiting zero-days in major OSes and browsers. | also: evals-benchmarks |
| S198 | useful | [Why cyber defenders need to be ready for frontier AI](https://www.ncsc.gov.uk/blogs/why-cyber-defenders-need-to-be-ready-for-frontier-ai) | UK NCSC | 2026-03-30 | guide | Government view that frontier models already find zero-days and that patch time must shrink. |  |
| S199 | useful | [OSS-CRS: Liberating AIxCC Cyber Reasoning Systems for Real-World Open-Source Security](https://arxiv.org/abs/2603.08566) | arXiv (Chin et al., Taesoo Kim group); OpenSSF sandbox project | 2026-03-09 | research-paper | Makes the open-sourced CRSs runnable locally; ATLANTIS found 10 new bugs in 8 projects. | also: ai-patching |
| S200 | useful | [LLM-discovered 0 days](https://www.anthropic.com/research/zero-days) | Anthropic Frontier Red Team | 2026-02-05 | research-paper | 500+ validated high-severity OSS bugs, with the validation and disclosure method. | also: vuln-disclosure |
| S201 | useful | [Chrome Security 2026 Q3 Update](https://www.chromium.org/Home/chromium-security/quarterly-updates/) | Chromium project | 2026-Q3 | engineering-blog | Gives the later totals (1,472 more bugs, 3,138 for 2026) and the 24-hour AI scan of new commits. | also: evals-benchmarks |
| S202 | useful | [ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System](https://arxiv.org/abs/2509.14589) | arXiv (Kim, Han, Park et al.; AIxCC winner) | 2025-09-18 | research-paper | Design of the winning CRS, which mixes LLM agents with fuzzing and static tools. | also: ai-patching, fuzzing |
| S203 | useful | [BountyBench: Dollar Impact of AI Agent Attackers and Defenders on Real-World Cybersecurity Systems](https://arxiv.org/abs/2505.15216) | arXiv (Zhang et al., Stanford) | 2025-05-21 | benchmark | Detect, exploit and patch on real bounties: detection is weakest (12.5%), patching strongest (up to 90%). | also: ai-patching, evals-benchmarks |
| S204 | useful | [From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html) | Google Project Zero and DeepMind (Big Sleep team) | 2024-11-01 | engineering-blog | First public AI-agent find of an exploitable bug (SQLite); background for the 2026 Big Sleep results. Page shows 2024-11-01, URL path says 2024/10. |  |
| S205 | useful | [CodeMender overview (Gemini Enterprise Agent Platform docs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender) | Google Cloud | undated (page shows no date; public preview) | docs | Official docs show how CodeMender runs in a sandbox with a local CLI and daemon. | also: coding-agent-security |
| S206 | useful | [Purple Llama repository](https://github.com/meta-llama/PurpleLlama) | Meta (GitHub) | n/a (repo) | tool | Entry point for all Meta safety tools: LlamaFirewall, CodeShield, Prompt Guard, CyberSecEval. | also: llm-app-security |
| S207 | optional | [OpenAI's Frontier Governance Framework](https://openai.com/index/openai-frontier-governance-framework/) | OpenAI | 2026-05-28 | standard | It is the newer risk-tier document that sits beside the Preparedness Framework (the 2025-04-15 v2 post is older: https://openai.com/index/updating-our-preparedness-framework/). |  |
| S208 | optional | [Retaining defensive advantage in the age of frontier AI cyber capabilities](https://www.ncsc.gov.uk/blogs/retaining-defensive-advantage-in-the-age-of-frontier-ai-cyber-capabilities) | UK NCSC | 2026-04-15 | guide | Short official statement that AI will make finding and exploiting bugs faster and cheaper. |  |
| S209 | optional | [Introducing Trusted Access for Cyber](https://openai.com/index/trusted-access-for-cyber/) | OpenAI | 2026-02-05 | engineering-blog | It is the first post on the trusted-access scheme and the $10M cyber grant program. |  |

## 8. Formal verification

21 sources: 8 core, 13 useful, 0 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S210 | core | [Formally Verifying OpenSSL: Mathematical Proofs for Internet Infrastructure](https://axiommath.ai/research/verifying-openssl/) | Axiom Math (with the OpenSSL Foundation) | 2026-12-16 | research-paper | First formal proof of functional correctness for the OpenSSL TLS 1.3 client (Wasm binary vs a Lean 4 spec), with bugs found that fuzzing missed; the bugs are still under private disclosure. | also: ai-vuln-discovery, memory-safety |
| S211 | core | [Formally Verifying OpenSSL - Technical Report](https://axiommath.ai/research/technical-report-openssl) | Axiom Math | 2026-12-16 | research-paper | States the theorems and the scoped assumptions, which you need to judge what "verified" does and does not cover. |  |
| S212 | core | [Code Proof For Everybody](https://research.meta.ai/blog/code-proof-for-everybody/) | Meta Superintelligence Labs (research.meta.ai) | 2026-12-14 | research-paper | Meta's announcement of agent-driven code proofs in Lean, with three open-source releases (Leanified Hoare Logic, ProofCert, code-proof). | also: ai-vuln-discovery, ai-generated-code |
| S213 | core | [Leanified Hoare Logic (tech report, arXiv 2612.19763)](https://arxiv.org/abs/2612.19763) | Meta (arXiv) | 2026-12-12 | research-paper | The tech report compares four proof methods across three benchmark families, with the Lean kernel checking every proof so the agent stays untrusted. | also: evals-benchmarks |
| S214 | core | [Verifying the WireGuard Handshake: A Recipe for Automating Formal Verification](https://www.galois.com/articles/verifying-the-wireguard-handshake) | Galois | 2026-11-30 | engineering-blog | Independent partner's account of the Math Inc / RAND "HighVoltage" work, including how much of the spec was handwritten. |  |
| S215 | core | [Introducing AlphaProof Code: a breakthrough in verifying complex software at depth](https://deepmind.google/blog/introducing-alphaproof-code/) | Google DeepMind | 2026-11-10 | engineering-blog | AI agents proved Signal's protocol properties in Lean at machine-code level in four weeks. |  |
| S216 | core | [LLMs are making formal software verification feasible at a much larger scale](https://www.anthropic.com/research/formal-verification) | Anthropic (with Theorem) | 2026-10-22 | research-paper | Claude proved crash-freedom for 239 OSS-Fuzz entry points in 123 C/C++ libraries (RISC-V binaries, Rocq checker) and states the limits of the guarantee. | also: memory-safety, fuzzing |
| S217 | core | [Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents (Kaashoek, Zeldovich)](https://arxiv.org/abs/2609.04043) | arXiv / MIT | 2026-09-03 | research-paper | Whole-kernel theorem about the compiled xv6 binary, with Claude Code agents writing most of the Rocq proof; gives cost and scale figures. | also: memory-safety |
| S218 | useful | [Formally verifying authorization decisions with Verus](https://www.amazon.science/blog/formally-verifying-authorization-decisions-with-verus) | Amazon Science | 2026-12-10 | engineering-blog | It describes AWS proving parts of its IAM authorization engine correct in Rust with Verus. | also: memory-safety |
| S219 | useful | [Proving libcrux-ml-kem Against FIPS 203 With Aristotle](https://www.harmonic.fun/news/libcrux-ml-kem-verification/) | Harmonic | 2026-12-08 | engineering-blog | A real crypto library proved against a standard, showing the tool on production Rust. |  |
| S220 | useful | [facebookresearch/code-proof (agentic skill, Lean 4 bug finding and C proofs)](https://github.com/facebookresearch/code-proof) | Meta (GitHub) | 2026-12 | tool | A Claude Code plugin/skill that a small team can try to find bugs and prove their absence in C. | also: ai-vuln-discovery, coding-agent-security |
| S221 | useful | [facebookresearch/leanified-hoare-logic](https://github.com/facebookresearch/leanified-hoare-logic) | Meta (GitHub) | 2026-12 | tool | The Lean library behind the tech report; shows what the trusted core of an AI proof workflow looks like. |  |
| S222 | useful | [facebookresearch/proofcert](https://github.com/facebookresearch/proofcert) | Meta (GitHub) | 2026-12 | tool | The verifier for C (built on a CompCert port) that checks proofs produced by the code-proof skill. | also: memory-safety |
| S223 | useful | [lean-openssl: A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 and the cryptography it uses](https://github.com/AxiomMath/lean-openssl) | Axiom Math (GitHub) | 2026-12 (repo; no exact date on page) | tool | The open spec and proofs, so a reader can check the claims. |  |
| S224 | useful | [Proofs are cheap now. Specs are next](https://www.genproof.com/blog/quickproof) | GenProof | 2026-11-02 | engineering-blog | Company blog (primary) claiming bugs in OpenSSL, Mbed TLS, zstd and others via failed proofs; claims are not independently verified, so treat as a lead. | also: ai-vuln-discovery |
| S225 | useful | [Aristotle Expands Into Formal Verification for Software and Hardware, Starting With C and Verilog](https://www.harmonic.fun/news/aristotle-software-hardware-verification/) | Harmonic | 2026-10-27 | engineering-blog | Primary announcement of Aristotle for C and Verilog (company page; no independent reliability numbers). |  |
| S226 | useful | [Agent-Driven Verification of Memory Safety for liblzma Decoder Components with VST](https://arxiv.org/abs/2608.29716) | arXiv (Shlyakhtun, Gryzlov, Kukharenko; GenProof) | 2026-08-30 | research-paper | Peer-style write-up of the genproof approach (agents write Rocq/VST proofs for C) with 22 closed proofs and an undefined-behavior finding. | also: memory-safety |
| S227 | useful | [Vero: Can AI Agents Build Formally Verified Software Repositories?](https://arxiv.org/abs/2608.13522) | arXiv (Ye et al.) | 2026-08-13 | benchmark | Benchmark showing how far agents get on whole verified repositories, a check on vendor claims. | also: evals-benchmarks |
| S228 | useful | [An AI Approach to Verified Production Cryptographic Libraries (CryptoProver; Sun, Barrett et al.)](https://arxiv.org/abs/2608.00965) | arXiv / Stanford and others | 2026-08-02 | research-paper | AI agent writes specs and proofs, Verus checks curve25519-dalek (used in Signal); university evidence on cost and time. |  |
| S229 | useful | [AutoVerus: Automated Proof Generation for Rust Code](https://arxiv.org/abs/2409.13082) | ACM OOPSLA 2025 / arXiv (Yang et al., Microsoft Research and universities) | 2024-09-19 (arXiv); OOPSLA 2025 | research-paper | Peer-reviewed baseline for LLM proof generation with Verus for Rust. | also: memory-safety |
| S230 | useful | [Math Inc Brings AI-Driven Formal Verification to Critical Software](https://www.math.inc/release) | Math, Inc. | undated (page shows no date) | engineering-blog | Primary page: executable Lean model of the Linux WireGuard handshake; the correctness proof is not yet done. |  |

## 9. Vulnerability disclosure and incident response

18 sources: 3 core, 11 useful, 4 optional.

| ID | Priority | Source | Publisher | Date | Kind | Why include | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S231 | core | [Scaling a coordinated response to critical vulnerabilities](https://openai.com/index/vulnerability-response-with-ai/) | OpenAI | 2026-12-08 | engineering-blog | It is the newest OpenAI post on how to handle a flood of AI-found vulnerabilities with maintainers and customers. | also: incident-response, ai-patching |
| S232 | core | [Updating our coordinated vulnerability disclosure policy timelines](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines) | Anthropic | 2026-11-16 | guide | Cuts the window from 90 to 30 days (high/critical) and 45 days (others) for reports from 2027-01-01 because AI speeds up discovery and rediscovery. |  |
| S233 | core | [Policy and Disclosure: 2026 Edition](https://projectzero.google/2026/11/disclosure-policy.html) | Google Project Zero (Natalie Silvanovich) | 2026-11-13 | guide | Replaces the 90+30 policy with "Full X" disclosure (90, then 60 days in 2027, 30 days in 2028) because of AI-speed exploitation. |  |
| S234 | useful | [Expanding Transparency: Google & Alphabet VRP Disclosure Policy Update](https://blog.google/security/expanding-transparency-google-alphabet-vrp-disclosure-policy-update/) | Google (Security Blog) | 2026-11-19 | guide | Shows how a large vendor handles a flood of AI-assisted reports and publishes high-reward reports. |  |
| S235 | useful | [How to fix a bug in a fix](https://projectzero.google/2026/10/emergency-patching.html) | Google Project Zero (Natalie Silvanovich) | 2026-10-06 | guide | Describes emergency patch paths (feature flags, filtering, hotpatching) vendors should build before an urgent bug. | also: vuln-disclosure |
| S236 | useful | [The CRA Single Reporting Platform is launched](https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched) | ENISA | 2026-09-11 | guide | From 2026-09-11 manufacturers and open-source stewards report actively exploited vulnerabilities through this platform; it matters for any company selling into the EU. | also: incident-response |
| S237 | useful | [Detecting and countering misuse of AI: September 2026](https://www.anthropic.com/threat-intelligence-report-september-2026) | Anthropic Threat Intelligence | 2026-09-10 | threat-report | Newest misuse report; agentic attack chains with Claude Code and a fake Claude Code installer that steals tokens. | also: coding-agent-security |
| S238 | useful | [A note on this month's Patch Tuesday](https://www.microsoft.com/en-us/msrc/blog/2026/05/a-note-on-patch-tuesday) | MSRC Blog (Tom Gallagher) | 2026-05-12 | engineering-blog | Tells customers to expect larger patch volumes from AI-assisted discovery; affects patch-intake planning. | also: incident-response |
| S239 | useful | [M-Trends 2026 Report: Executive Edition](https://cloud.google.com/security/resources/m-trends-executive-edition) | Mandiant (Google Cloud) | 2026 (month not shown) | threat-report | Incident-response data: exploits are the top infection vector (32%); includes an npm supply-chain case. | also: supply-chain |
| S240 | useful | [Disrupting the first reported AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage) | Anthropic | 2025-11-13 | threat-report | The first documented largely autonomous attack using Claude Code. | also: coding-agent-security |
| S241 | useful | [The NCSC's Vulnerability Disclosure Toolkit](https://www.ncsc.gov.uk/information/vulnerability-disclosure-toolkit) | UK NCSC | 2020-09-14 (reviewed 2024-11-07) | guide | Step-by-step setup of a disclosure policy and security.txt for a small company. |  |
| S242 | useful | [Guidelines and Practices for Multi-Party Vulnerability Coordination and Disclosure, Version 1.1](https://www.first.org/global/sigs/vulnerability-coordination/multiparty/) | FIRST | 2020-05 | standard | The reference for coordinating a fix across several vendors, which matters for open-source dependencies. |  |
| S243 | useful | [Guide to coordinated vulnerability disclosure for open source projects](https://github.com/ossf/oss-vulnerability-guide) | OpenSSF Vulnerability Disclosures WG | living | guide | It has a maintainer guide, a runbook, and a SECURITY.md template. |  |
| S244 | useful | [CERT/CC Vulnerability Disclosure Guidance](https://www.kb.cert.org/vuls/guidance/) | CERT/CC, Carnegie Mellon SEI | n/a (page shows no date) | guide | The long-standing coordinator's explanation of how coordination and public disclosure work. |  |
| S245 | optional | [Disrupting malicious uses of AI: October 2025](https://openai.com/global-affairs/disrupting-malicious-uses-of-ai-october-2025/) | OpenAI | 2025-10-07 | threat-report | It has real cases of attackers using models to build malware, useful to size the threat. |  |
| S246 | optional | [From bugs to bypasses: adapting vulnerability disclosure for AI safeguards](https://www.ncsc.gov.uk/blog-post/from-bugs-to-bypasses-adapting-vulnerability-disclosure-for-ai-safeguards) | UK NCSC | 2025-09-02 | guide | Shows how to extend a disclosure policy to cover AI guardrail bypasses. | also: llm-app-security |
| S247 | optional | [Common Vulnerability Scoring System v4.0](https://www.first.org/cvss/v4-0/) | FIRST | n/a (not shown on page) | standard | The current severity scoring standard used in advisories. |  |
| S248 | optional | [PSIRT Services Framework 1.1](https://www.first.org/standards/frameworks/psirts/) | FIRST | n/a (not shown on page) | standard | Lists the services a product security team should provide, as a sizing guide for a small vendor. | also: incident-response |

## 10. Already captured in `raw/`

These 21 captures came from `ai-agent-wiki/raw/` on 2026-12-16. They are
condensed paraphrases, and their headers record how each page was fetched.
The agents skipped these URLs.

- [Agent identity in Claude Tag: a new access model for autonomous, team-wide AI — Anthropic (claude.com articles)](https://claude.com/resources/articles/agent-identity-access-model) — `raw/anthropic-agent-identity-access-model.md`
- [Auto mode is now the default in Claude Code for Pro, Max, and Team plans — Anthropic (claude.com articles)](https://claude.com/resources/articles/auto-mode-default-in-claude-code) — `raw/anthropic-auto-mode-default.md`
- [Running auto mode in production — Anthropic (claude.com articles)](https://claude.com/resources/articles/auto-mode-in-production) — `raw/anthropic-auto-mode-production.md`
- [How Anthropic's cybersecurity team built a threat detection platform with Claude Code — Anthropic (claude.com articles)](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity) — `raw/anthropic-cybersecurity-triage-agents.md`
- [How we built Claude Code auto mode: a safer way to skip permissions — Anthropic (Engineering blog)](https://www.anthropic.com/engineering/claude-code-auto-mode) — `raw/anthropic-eng-claude-code-auto-mode.md`
- [Beyond permission prompts: making Claude Code more secure and autonomous — Anthropic (Engineering blog)](https://www.anthropic.com/engineering/claude-code-sandboxing) — `raw/anthropic-eng-claude-code-sandboxing.md`
- [Using LLMs to secure source code — Anthropic (claude.com articles)](https://claude.com/resources/articles/using-llms-to-secure-source-code) — `raw/anthropic-llms-secure-source-code.md`
- [Mitigating the risk of prompt injections in browser use — Anthropic](https://www.anthropic.com/research/prompt-injection-defenses) — `raw/anthropic-prompt-injection-defenses-browser.md`
- [How Anthropic secures its AI-native software development lifecycle — Anthropic (claude.com articles)](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle) — `raw/anthropic-securing-ai-native-sdlc.md`
- [The enterprise guide to securing coding agents — Anthropic (claude.com articles)](https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents) — `raw/anthropic-securing-coding-agents-enterprise.md`
- [Keeping your data safe when an AI agent clicks a link — OpenAI (Security)](https://openai.com/index/ai-agent-link-safety/) — `raw/openai-agent-link-safety.md`
- [Agent security in the enterprise — OpenAI](https://openai.com/business/learn/) — `raw/openai-agent-security-enterprise.md`
- [Custom Code Review rules for Codex — OpenAI (Developers blog)](https://developers.openai.com/blog/custom-code-review-rules-for-codex) — `raw/openai-codex-code-review-rules.md`
- [Building security review into your SDLC with Codex Security — OpenAI developer blog](https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security) — `raw/openai-codex-security-review-sdlc.md`
- [Building a safe, effective sandbox to enable Codex on Windows — OpenAI](https://openai.com/index/building-codex-windows-sandbox/) — `raw/openai-codex-windows-sandbox.md`
- [Designing AI agents to resist prompt injection — OpenAI (Security)](https://openai.com/index/designing-agents-to-resist-prompt-injection/) — `raw/openai-designing-agents-resist-prompt-injection.md`
- [Continuously hardening ChatGPT Atlas against prompt injection attacks — OpenAI (Security)](https://openai.com/index/hardening-atlas-against-prompt-injection/) — `raw/openai-hardening-atlas-prompt-injection.md`
- [Inside the Codex sandbox — OpenAI (Engineering)](https://openai.com/index/inside-the-codex-sandbox/) — `raw/openai-inside-the-codex-sandbox.md`
- [Running Codex safely at OpenAI — OpenAI (Security)](https://openai.com/index/running-codex-safely/) — `raw/openai-running-codex-safely.md`
- [Securing persistent agents like OpenClaw at OpenAI — OpenAI developer blog](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai) — `raw/openai-securing-persistent-agents-openclaw.md`
- [Understanding prompt injections: a frontier security challenge — OpenAI (Security)](https://openai.com/index/prompt-injections/) — `raw/openai-understanding-prompt-injections.md`

## Gaps: thin topics

Every in-scope topic has at least two sources. These topics are thin, and
the wiki would be stronger with one or two more primary sources each:

| Topic | Sources now | Candidate fills (already verified by an agent, left out for length) |
| --- | --- | --- |
| SBOM formats | 2 | SPDX and CycloneDX specifications (not yet searched) |
| Secure code review | 4 | OWASP Secure Code Review cheat sheet |
| Repo access control | 5 | GitHub rulesets docs; GitHub immutable releases docs |
| Signing and provenance | 5 | GitHub artifact attestations docs |
| Threat modeling | 7 | OWASP Threat Modeling cheat sheet |
| Fuzzing | 7 | OSV.dev and deps.dev (not yet checked) |
| Secrets | 8 | GitHub changelog: push protection for AI-detected secrets (2026-10-28); PyPI token exfiltration post (2025-09-16) |
| Dependencies | 8 | Dependabot docs; OWASP Vulnerable Dependency and NPM cheat sheets; OpenSSF dependency firewall post (2026-07-28) |

Other gaps the agents reported:

- **No government source** names slopsquatting, AI patching, or formal
  verification. Only the UK NCSC writes about AI-written code, in a blog.
- **ISO/IEC standards** are paywalled and not listed. Candidates to cite by
  number: ISO/IEC 29147 (vulnerability disclosure), 30111 (vulnerability
  handling), 27034 (application security), and 42001 (AI management).
- **No AWS primary source** on Kiro or Amazon Q agent sandboxing. One AWS
  bulletin (CVE-2026-10591) exists, but its date could not be read.
- **Pages that could not be read:** the NSA and ASD originals of the agentic
  AI guidance, NIST NCCoE's agent-identity paper, and Microsoft's SDL
  practices page (all blocked automated requests).
- **Meta's Pysa and Infer** static analyzers have no dedicated page in the
  list.
