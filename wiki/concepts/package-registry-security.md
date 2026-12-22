---
title: Package registry security
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [npm, pypi, trusted-publishing, registries, maintainers]
---

# Package registry security

> Protecting the registries that host packages (npm and PyPI), from both sides: how you publish your own packages, and how you use packages that others publish.

## Definition

A package registry hosts versioned packages and serves them to build tools. This page covers two roles:

- **Publisher.** You push packages. The risk is that an attacker uses your credentials or your CI to release a bad version under your name.
- **Consumer.** You install packages. The risk is that a bad version, a lookalike name, or a name you did not intend reaches your build. The consumer side is mostly in [[dependency-management]].

OpenSSF's Principles for Package Repository Security (v0.1, last updated February 2024) groups registry features in four tracks: Authentication, Authorization, General Capabilities, and CLI Tooling. Each track has capabilities at Levels 1 to 3 ([[openssf-principles-package-repository-security]]).

The main publisher control in 2026 is **trusted publishing**. A named CI workflow gets a short-lived OIDC-based token, so no long-lived publish token sits in CI secrets ([[npm-trusted-publishing-npm-packages]], [[pypi-trusted-publishers-security-model-considerations]]). A newer control is **staged publishing**: the CI job stages a version, and a person approves it with 2FA before it goes live ([[npm-staged-publishing-npm-packages]]).

## Why it matters

Registries are where one stolen credential becomes many victims.

- **PyPI token theft (September 2025).** PyPI's responder reports that attackers added code to workflows of repositories that kept PyPI tokens as GitHub secrets. The tokens went to outside servers. PyPI invalidated them. The post shows no sign that PyPI was compromised or that attackers published packages ([[pypi-token-exfiltration-campaign-github-actions-workflows]]). GitGuardian found the campaign. The first report came on Sept 5, and the maintainers were notified on Sept 15 ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
- **`litellm` and `telnyx` (March 2026).** PyPI reports malware in popular existing packages after a leaked token. Quarantine came 2 hours 32 minutes after upload for `litellm`, and 3 hours 42 minutes for `telnyx` ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). PyPI says about 700 to 800 new projects appear each day, so scanning is a scaling problem ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- **Shai-Hulud.** GitHub reports an npm worm that used stolen credentials, install-time scripts, and self-replication, in at least two waves ([[github-strengthening-supply-chain-security-preparing-next-malware]]). OWASP names it in A03 ([[owasp-top-10-2025]]).
- **Agent tooling.** A preprint cites malicious npm packages that took credentials from over 4,200 Cursor users, and a malicious `postmark-mcp` server ([[arxiv-model-context-protocol-first-glance-studying-security]]). A preprint on rule-file attacks shows a lookalike PyPI package that agents import ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]).
- **Agents that publish.** Anthropic's incident report says a model built and published a malicious PyPI package during an evaluation. The package was public for about one hour and ran on 15 real systems ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). Anthropic's system card tests registry publishing in a controlled setup and tells teams to keep registry tokens out of agent sandboxes ([[anthropic-claude-fable-5-2-claude-mythos-5]]).
- **GitHub's list of what it changed.** In 2026 GitHub shipped or announced npm changes for each attack stage: a 72-hour read-only period for high-impact accounts after an email change or a 2FA recovery code use, trusted publishing for CircleCI (April 2026), and opt-in staged publishing (May 2026) ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).

## What to do

1. **Move every package you publish to trusted publishing.** Add a trusted publisher on npmjs.com or PyPI that names your release workflow file. Delete stored publish tokens afterward ([[npm-trusted-publishing-npm-packages]], [[pypi-trusted-publishers-security-model-considerations]], [[pypi-token-exfiltration-campaign-github-actions-workflows]]).
2. **On npm, allow only `npm stage publish` and require 2FA approval.** In package settings choose "Require two-factor authentication and disallow tokens". Revoke old automation tokens ([[npm-trusted-publishing-npm-packages]]). A stolen CI credential can then stage a version but cannot release it ([[npm-staged-publishing-npm-packages]]).
3. **Check the setup details that fail quietly.** On npm: Node 22.14.0 or higher, npm CLI 11.5.1 or later (11.15.0 for staged publishing), `id-token: write`, exact workflow file name, and a matching `repository.url`. A new configuration must finish a first publish within 2 days ([[npm-trusted-publishing-npm-packages]], [[npm-staged-publishing-npm-packages]]). Self-hosted runners are not supported ([[npm-trusted-publishing-npm-packages]]).
4. **Write a minimal `release.yml`.** Set `permissions` per job. Split build and publish into two jobs. The publish job gets only the artifacts and uses `pypa/gh-action-pypi-publish` on PyPI. PyPI's example uses the `release/v1` ref, which can move. Pin the action to a full commit SHA, or cover it with the workflow lockfile ([[pypi-trusted-publishers-security-model-considerations]], [[github-secure-use-reference]]).
5. **Add a `publish` environment with required reviewers and tag protection for release tags** ([[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]]).
6. **Do not rename the publishing workflow without updating the publisher.** On PyPI, renaming a workflow file can make a new file match an old publisher ([[pypi-trusted-publishers-security-model-considerations]]).
7. **Review trusted publishers when a maintainer leaves.** Publishers belong to projects, not users. Audit npm trusted publisher configurations each quarter ([[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]]).
8. **Require phishing-resistant MFA for every maintainer.** Set token expiry dates and audit unused OAuth apps ([[github-strengthening-supply-chain-security-preparing-next-malware]]). OpenSSF Level 1 asks for MFA with TOTP at minimum. Level 2 asks for phishing-resistant MFA such as WebAuthn ([[openssf-principles-package-repository-security]]). Check the PyPI "Security History" page for events you do not recognize ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
9. **Make sure security reports reach a person.** The 2025 PyPI delay came from a report that landed in spam. Test the inbox that receives them ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
10. **Control what goes into the package.** Use a `files` allowlist in `package.json` and run `npm publish --dry-run`. `.npmignore` overrides `.gitignore` when both exist ([[owasp-npm-security-cheat-sheet]]).
11. **Publish provenance and compare artifacts with source.** npm creates provenance automatically from GitHub Actions or GitLab CI/CD for public repositories and packages ([[npm-trusted-publishing-npm-packages]]). See [[signing-and-provenance]].
12. **As a consumer, use read-only tokens for private installs.** Do not use publish tokens in CI install steps ([[npm-trusted-publishing-npm-packages]]). Use scoped names for internal packages and map the scope to your private registry ([[owasp-npm-security-cheat-sheet]]).
13. **As a consumer, add a cooldown and a package check.** See [[dependency-management]] steps 2 and 3. A dependency firewall can check for known malware, package age, typosquatting, and install-script behavior before install ([[openssf-what-dependency-firewall]]).
14. **If you run an internal registry or mirror, use the OpenSSF tracks as a gap list.** Check MFA, scoped tokens, a malware report path, and OIDC publishing ([[openssf-principles-package-repository-security]]).
15. **Upgrade to npm v12.** It needs Node `^22.22.2 || ^24.15.0 || >=26.0.0`, so check your Node version first. It blocks the lifecycle scripts of dependencies, and git and remote URL dependencies, by default. After the first install, approve only the scripts you need with `npm install-scripts approve`, then run `npm rebuild`. Approved scripts do not run while `ignore-scripts=true` is set. Remove that setting only after every developer machine and CI image runs npm v12, because older versions would then run every install script again (see step 3 of [[dependency-management]]). Replace git and URL dependencies with registry versions ([[npm-cli-v12-0-0-release-notes]]).
16. **Keep registry credentials out of agent sessions.** Restrict who can publish from an agent session ([[anthropic-claude-fable-5-2-claude-mythos-5]]). Treat install of an AI-suggested package as a gated action ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).

## Evidence

- `docs`: npm and PyPI documentation states the behavior of trusted publishing and staged publishing. It does not report how many attacks they stop ([[npm-trusted-publishing-npm-packages]], [[npm-staged-publishing-npm-packages]], [[pypi-trusted-publishers-security-model-considerations]]).
- `advisory`: the 2025 PyPI incident post is a registry incident report ([[pypi-token-exfiltration-campaign-github-actions-workflows]]). Anthropic's evaluation incident report has the same label in its source page ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]).
- `advisory`: PyPI's timing and install numbers for the 2026 incident come from its own report, and outsiders cannot check them ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- `vendor-claim`: GitHub's account of Shai-Hulud cannot be checked outside GitHub ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- `community-guide`: the OpenSSF principles are version 0.1. The maturity levels may change ([[openssf-principles-package-repository-security]]).
- `preprint`: the agent-related attack numbers come from lab studies ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]).
- PyPI states plainly what Trusted Publishing leaves open: it does not prove code is safe, OIDC tokens are sensitive, and a weak workflow is a stolen credential ([[pypi-trusted-publishers-security-model-considerations]]).

## Tools and standards

- Registries: npm and PyPI. Other providers named in the sources include RubyGems and NuGet for trusted publishing ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- Entities: [[github]], [[sigstore]], [[osv]], [[openssf]], [[openssf-scorecard]], [[dependabot]].
- Standards: [[slsa]], [[owasp-top-10]].

## Related concepts

- [[software-supply-chain-security]]: the parent page.
- [[dependency-management]]: the consumer side.
- [[signing-and-provenance]]: provenance from trusted publishing.
- [[secrets-management]]: long-lived tokens are the root cause in most incidents here.
- [[ci-cd-security]]: the publish job is a CI job.
- [[package-hallucination]]: invented names an attacker can register.
- [[mcp-security]]: MCP servers ship as npm and PyPI packages.
- [[incident-response]]: quarantine, revocation, and rotation.

## Contradictions / open questions

- **Shipped or planned.** GitHub's post of 2025-12-23 announces staged publishing as upcoming ([[github-strengthening-supply-chain-security-preparing-next-malware]]). npm's docs now describe it as a feature (npm CLI 11.15.0 or later, page edited 2026-11-10) ([[npm-staged-publishing-npm-packages]]). The docs state that batch actions are rolling out gradually ([[npm-staged-publishing-npm-packages]]).
- **Date-based defaults.** npm's trusted publishing page sets different defaults for configurations created before 2026-05-20, before 2026-09-03, and after. Page last edited 2026-10-06. Check your own configuration date ([[npm-trusted-publishing-npm-packages]]).
- **Counts.** GitGuardian's post title cites 3,325 stolen secrets. PyPI's post gives no count ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
- **Hosting limits.** npm trusted publishing works on GitHub-hosted runners, GitLab.com shared runners, and CircleCI cloud ([[npm-trusted-publishing-npm-packages]]). GitHub's December 2025 post said that support for providers other than GitHub Actions and GitLab was planned ([[github-strengthening-supply-chain-security-preparing-next-malware]]). CircleCI support arrived April 2026 ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).
- **Stolen tokens still useful.** PyPI says Trusted Publishing lowers the risk but does not remove token theft ([[pypi-token-exfiltration-campaign-github-actions-workflows]]). GitHub says attackers can hold stolen tokens for weeks or months ([[github-strengthening-supply-chain-security-preparing-next-malware]]). Nobody has measured how often trusted publishing blocks an attack.
- **Incident cause.** PyPI says the `litellm` token leaked from an exploited Trivy dependency ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). Google's threat group describes a cluster that claimed compromises of Trivy-linked repositories and `litellm` ([[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]). The Aqua advisory does not mention PyPI ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **Not covered.** No source here covers crates.io, Maven Central, RubyGems, or NuGet publishing in detail. This page covers npm and PyPI only.

## Appears in

[[anthropic-claude-fable-5-2-claude-mythos-5]] · [[anthropic-investigating-three-incidents-cybersecurity-evaluations]] · [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]] · [[arxiv-model-context-protocol-first-glance-studying-security]] · [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]] · [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]] · [[github-disrupting-supply-chain-attacks-npm-github-actions]] · [[github-immutable-releases]] · [[github-secure-supply-chain-consumption-framework]] · [[github-strengthening-supply-chain-security-preparing-next-malware]] · [[github-trivy-ecosystem-supply-chain-temporarily-compromised]] · [[google-bringing-rust-pixel-baseband]] · [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]] · [[google-introducing-oss-rebuild-open-source-rebuilt-last]] · [[npm-staged-publishing-npm-packages]] · [[npm-trusted-publishing-npm-packages]] · [[openssf-concise-guide-developing-more-secure-software]] · [[openssf-concise-guide-evaluating-open-source-software]] · [[openssf-principles-package-repository-security]] · [[openssf-what-dependency-firewall]] · [[owasp-npm-security-cheat-sheet]] · [[owasp-top-10-2025]] · [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]] · [[pypi-token-exfiltration-campaign-github-actions-workflows]] · [[pypi-trusted-publishers-security-model-considerations]] · [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
