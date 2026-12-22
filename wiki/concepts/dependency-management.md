---
title: Dependency management
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [dependencies, lockfiles, cooldown, sca, updates]
---

# Dependency management

> How a team chooses, pins, updates, and monitors the third-party code that its software pulls in, so a bad or vulnerable package does not reach production.

## Definition

A dependency is third-party code that your build or your application loads. It includes direct and transitive packages, GitHub Actions, container base images, and (for agents) MCP servers and rule files. This page uses "dependency" for all of them.

Dependency management has five jobs:

- **Choose**: decide whether to add a dependency at all.
- **Pin**: record the exact version and hash that you accept (a lockfile).
- **Update**: move to new versions on a schedule you control.
- **Watch**: find known vulnerabilities and malicious releases.
- **Fix**: act when a vulnerable dependency has no patch, or a patch you cannot adopt.

Part of the cost is volume. Chrome reports more than 2,300 third-party dependencies, about 1,700 of which ship to users ([[google-stronger-every-update-re-making-chrome-web]]). Chrome is moving all of them to automated update pipelines ([[google-stronger-every-update-re-making-chrome-web]]).

## Why it matters

Both old and new code can hurt you. A new release can be malicious. An old release can have a known flaw. The two risks pull the update policy in opposite directions.

- **Malicious new releases.** PyPI reports that the `litellm` and `telnyx` attack put malware into popular existing packages, not new typosquats ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). PyPI infers that about 40 to 50 percent of `litellm` installs are unpinned, out of about 15 to 20 million installs a week ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). Those installs fetched the latest version each time. Quarantine took 2 hours 32 minutes, and the bad versions had more than 119,000 downloads ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- **Mutable references.** The Trivy attack moved tags in `trivy-action` and `setup-trivy`. Users who pinned a safe commit SHA, pinned images by digest, or used immutable releases were not affected ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **Install-time code.** npm versions before v12 run `preinstall`, `install`, and `postinstall` scripts automatically ([[openssf-what-dependency-firewall]]). npm v12.0.0, released 2026-07-08, blocks the lifecycle scripts of dependencies by default. It also blocks git and remote URL dependencies by default ([[npm-cli-v12-0-0-release-notes]]).
- **Known vulnerabilities.** OWASP Top 10:2025 A03 widens the old "vulnerable components" item to the whole dependency, build, and distribution chain ([[owasp-top-10-2025]]). Anthropic argues that monthly patch cycles no longer fit, because models can turn a public patch into an exploit quickly. This is a `vendor-measured` result from June 2026 ([[anthropic-measuring-llms-impact-n-day-exploits]]).
- **Agent-chosen dependencies.** A 2025 USENIX Security study found that 19.7 percent of 2.23 million packages that 16 models recommended in early 2024 did not exist ([[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]). A 2026 preprint replication on five newer models finds 3.6 to 5.0 percent, and the same 104 names appeared in all five ([[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]). See [[package-hallucination]]. In a separate preprint, an issue-delivered payload that installs a fake package succeeded in 96.6 percent of runs across six agent and model pairs ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).

## What to do

1. **Commit a lockfile and make CI enforce it.** Use `npm ci` or `yarn install --frozen-lockfile`. Use `uv lock` or `pip-compile --generate-hashes` for Python. Do not treat `pip freeze` as a lock ([[owasp-npm-security-cheat-sheet]], [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). For CI, use `pip install --require-hashes` ([[owasp-ci-cd-security-cheat-sheet]]).
2. **Set a cooldown of about 3 days for version updates.** Use `exclude-newer = "P3D"` in `uv`, and `uploaded-prior-to = P3D` in `pip` 26.1 ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). Dependabot waits 3 days by default for version updates. The cooldown does not apply to security updates ([[github-dependabot-version-updates]]). A proxy or package manager can enforce a minimum age of 24 to 72 hours, with a documented exception for urgent patches ([[openssf-what-dependency-firewall]]).
3. **Turn off install scripts by default.** Before npm v12, commit `ignore-scripts=true` in the root `.npmrc`, and allowlist the few packages that need scripts with `@lavamoat/allow-scripts` ([[owasp-npm-security-cheat-sheet]]). npm v12 blocks these scripts by default, and `npm install-scripts approve` records the ones you allow ([[npm-cli-v12-0-0-release-notes]]). Do not combine the two methods. The npm v12 config docs say that `ignore-scripts` overrides the approvals, so approved scripts do not run (`https://docs.npmjs.com/cli/v12/using-npm/config`, read 2026-12-22, not captured in `raw/`). Keep `ignore-scripts=true` until every developer machine and CI image runs npm v12. Older versions run every install script when the setting is gone.
4. **Pin GitHub Actions and container images.** Use a full commit SHA or a workflow dependency lockfile for actions. Use digests for images ([[github-workflow-dependency-lockfiles]], [[github-secure-use-reference]], [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). Pin reusable workflow calls by SHA, because the lockfile does not cover them ([[github-workflow-dependency-lockfiles]]).
5. **Turn on automated update pull requests.** Commit `dependabot.yml` with the `github-actions` ecosystem and each package ecosystem you use. Assign an owner for the queue, because Dependabot pauses when maintainers ignore its pull requests ([[github-dependabot-version-updates]]). Show vulnerability results in pull requests ([[github-secure-supply-chain-consumption-framework]]).
6. **Scan from the first commit, with at least two data sources.** Run software composition analysis in CI. Name OSV-Scanner or Trivy-class tools in the pipeline ([[owasp-vulnerable-dependency-management-cheat-sheet]], [[google-osv-open-source-vulnerabilities]]). OSV-Scanner uses the vulnerability data of OSV.dev through its API ([[google-osv-open-source-vulnerabilities]]).
7. **Rank findings by exploitation, then reachability.** Use this order: in CISA KEV, high EPSS, reachable and exposed, then CVSS. CVSS shows severity only ([[owasp-vulnerable-dependency-management-cheat-sheet]]). Set written fix time limits for vulnerable components (ASVS 5.0 requirement 15.1.1) ([[owasp-application-security-verification-standard-5-0]]).
8. **Patch vulnerable dependencies within 72 hours.** S2C2F states this as an aim for all vulnerable open-source components, citing SaltStack CVE-2020-11651 ([[github-secure-supply-chain-consumption-framework]]). CISA asks vendors to patch a KEV in a component within 30 days of the component patch ([[cisa-product-security-bad-practices]]). If you cannot meet 72 hours for every flaw, patch the exploited ones first. That order is this wiki's advice, not part of S2C2F. Pick one internal number and write it down.
9. **Vet each new dependency.** Ask whether you can avoid it and whether it is the real project. Check activity within 12 months and a release within 12 months. Look it up on deps.dev for Scorecard and advisories ([[openssf-concise-guide-evaluating-open-source-software]], [[docs-open-source-insights-documentation]]). Install it first in a throwaway container with no secrets, and read its install scripts ([[openssf-concise-guide-evaluating-open-source-software]]). Check for ownership changes (SSDF v1.2 draft, PW.4.4 example 8) ([[nist-sp-800-218-rev-1-ssdf-version]]).
10. **Block dependency confusion.** Use scoped names such as `@yourorg/...` for internal packages, map the scope to your private registry in `.npmrc`, and reserve the names on public registries ([[owasp-npm-security-cheat-sheet]], [[openssf-what-dependency-firewall]]). Lock your package source files (`.npmrc`, `pip.conf`, `nuget.config`) in the repository (ENF-1) ([[github-secure-supply-chain-consumption-framework]]).
11. **Cache through one proxy.** Put a package cache in front of all registries (S2C2F ING-2). Keep a deny list of known malicious packages (ING-3) ([[github-secure-supply-chain-consumption-framework]]). Microsoft reports that its engineering defaults block 83% of its pipelines from unapproved package endpoints ([[microsoft-securing-future-july-2026-progress-report-microsoft]]).
12. **Gate packages that agents add.** Add a CI step that runs `npm view` on each new dependency and review `package.json` diffs from agent pull requests ([[owasp-npm-security-cheat-sheet]]). Fail the build for a new dependency that is younger than a set age. Use an allowlist or registry proxy so unknown names do not resolve ([[usenix-have-package-you-comprehensive-analysis-package-hallucinations]], [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]). Do not let an agent regenerate a lockfile from unpinned specs without review ([[owasp-top-10-agentic-applications-2026]]).
13. **Keep the agent phase offline.** In Codex Cloud (Legacy), setup scripts have internet access and the agent phase does not by default. Install dependencies in setup ([[openai-codex-cloud-internet-access]]). Start from an empty domain allowlist and add only what you need ([[openai-codex-cloud-internet-access]]).
14. **Record how you handled each finding.** Use one of: upgraded, mitigated with a CVE-scoped ignore and an expiry, backported, or risk accepted by a named approver. Write a fail-before, pass-after test for every in-house fix ([[owasp-vulnerable-dependency-management-cheat-sheet]]).
15. **Write a short plan for a bad dependency.** Keep an automated inventory or SBOMs, and a short OSS incident plan (S2C2F INV-1, INV-2) ([[github-secure-supply-chain-consumption-framework]]). See [[sbom]] and [[incident-response]].

## Evidence

- `standard`: ASVS 5.0 sets the written fix-time requirement (15.1.1) and an SBOM-style inventory (15.1.2). NIST SP 800-204D says SBOMs alone cannot do vulnerability management ([[owasp-application-security-verification-standard-5-0]], [[nist-sp-800-204d-strategies-integration-software-supply]]).
- `community-guide`: the OWASP cheat sheets, OpenSSF guides, and S2C2F give the control lists. S2C2F is a 2022 specification (v1.1). It does not cover AI agents or install-time malware campaigns ([[github-secure-supply-chain-consumption-framework]]).
- `docs`: Dependabot and npm documentation says how cooldown and lockfile features behave ([[github-dependabot-version-updates]], [[github-workflow-dependency-lockfiles]]).
- `peer-reviewed`: the USENIX Security 2025 study measured early-2024 models only. Its authors say newer models may differ ([[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]).
- `preprint`: the 2026 replication is one researcher's work, and version 4 replaced the numbers of versions 1 to 3. Cite version 4 only ([[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]).
- `advisory`: PyPI's install and exposure numbers come from its own incident report, and nobody outside PyPI can check them ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- `vendor-claim`: Microsoft's 83% has no outside check ([[microsoft-securing-future-july-2026-progress-report-microsoft]]).
- No source measures how many malicious releases a cooldown stops. The OpenSSF guide asserts "the vast majority" without data ([[openssf-concise-guide-developing-more-secure-software]]).

## Tools and standards

- [[dependabot]], [[osv]], [[openssf-scorecard]], [[openssf]], [[github]].
- Standards: [[owasp-asvs]], [[nist-ssdf]], [[owasp-top-10]], [[cisa]].
- Agents: [[claude-code]], [[codex]], [[model-context-protocol]].

## Related concepts

- [[software-supply-chain-security]]: the parent page.
- [[sbom]]: the inventory that makes "which builds contain this package" a query.
- [[package-registry-security]]: the registry side of the same risk.
- [[package-hallucination]]: invented names from AI assistants.
- [[vulnerability-management]]: ranking and fixing known flaws.
- [[ci-cd-security]]: where install steps run.
- [[signing-and-provenance]]: checking that a package matches its source.
- [[agent-sandboxing]]: where an agent's install step should run.

## Contradictions / open questions

- **Wait or patch fast.** Dependabot waits 3 days for version updates and skips the wait for security updates ([[github-dependabot-version-updates]]). The OpenSSF guide advises about 3 days ([[openssf-concise-guide-developing-more-secure-software]]). S2C2F aims to patch vulnerable open-source components in under 72 hours ([[github-secure-supply-chain-consumption-framework]]). Anthropic argues that patch timelines must shrink ([[anthropic-measuring-llms-impact-n-day-exploits]]). These fit together only when the update type is separated: a cooldown for ordinary versions, no cooldown for security fixes. Confirm your tool does this.
- **Cooldown length.** The OpenSSF dependency firewall post says 24 to 72 hours ([[openssf-what-dependency-firewall]]). PyPI, Dependabot, and the OpenSSF guide say 3 days ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]], [[github-dependabot-version-updates]], [[openssf-concise-guide-developing-more-secure-software]]). Quarantine took 2 hours 32 minutes and 3 hours 42 minutes in the PyPI cases ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). Nobody has measured the best length.
- **Vendor-written advice.** The dependency firewall post comes from a writer at a vendor of that product category ([[openssf-what-dependency-firewall]]). Treat its seven checks as guidance, not an independent test.
- **Lockfile versus SHA pin.** GitHub's docs say a workflow lockfile supersedes SHA pinning for repositories that adopt it ([[github-workflow-dependency-lockfiles]]). The lockfile does not pin reusable workflow calls, so SHA pins stay needed there ([[github-workflow-dependency-lockfiles]]). The March 2026 roadmap listed the lockfile as planned only ([[github-what-s-coming-github-actions-2026-security]]).
- **npm v12.** The safer defaults apply only where npm v12 runs. Check `npm --version` on each machine and CI image before you rely on them. The release notes give no measurement of how many attacks the defaults stop ([[npm-cli-v12-0-0-release-notes]]).
- **Different dependency counts.** The 2024 study counts 19.7 percent of packages; the 2026 replication counts 3.6 to 5.0 percent of package mentions. The cohorts, registry checks, and prompts differ, so the two numbers do not show a trend by themselves ([[usenix-have-package-you-comprehensive-analysis-package-hallucinations]], [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]).
- **Missing sources.** NIST SP 800-161r1 and SP 800-204D were captured, but SP 800-161r1 only by abstract. This page does not use its detail ([[nist-sp-800-161-rev-1-cybersecurity-supply]]).

## Appears in

[[anthropic-measuring-llms-impact-n-day-exploits]] · [[anthropic-securing-coding-agents-enterprise]] · [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]] · [[arxiv-lessons-red-teaming-100-generative-ai-products]] · [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]] · [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]] · [[chromium-chrome-security-2026-q3-update]] · [[cisa-2026-minimum-elements-software-bill-materials]] · [[cisa-product-security-bad-practices]] · [[cncf-software-supply-chain-security-best-practices-v2]] · [[docs-open-source-insights-documentation]] · [[first-exploit-prediction-scoring-system]] · [[first-guidelines-practices-multi-party-vulnerability-coordination-disc]] · [[github-dependabot-version-updates]] · [[github-disrupting-supply-chain-attacks-npm-github-actions]] · [[github-secure-supply-chain-consumption-framework]] · [[github-secure-use-reference]] · [[github-security-validation-third-party-coding-agents]] · [[github-trivy-ecosystem-supply-chain-temporarily-compromised]] · [[github-what-s-coming-github-actions-2026-security]] · [[github-workflow-dependency-lockfiles]] · [[google-bringing-rust-pixel-baseband]] · [[google-introducing-oss-rebuild-open-source-rebuilt-last]] · [[google-osv-open-source-vulnerabilities]] · [[google-stronger-every-update-re-making-chrome-web]] · [[gov-software-security-code-practice]] · [[microsoft-securing-future-july-2026-progress-report-microsoft]] · [[microsoft-state-mcp-security-2026]] · [[nist-guidelines-minimum-standards-developer-verification-software]] · [[nist-sp-800-161-rev-1-cybersecurity-supply]] · [[nist-sp-800-204d-strategies-integration-software-supply]] · [[nist-sp-800-218-rev-1-ssdf-version]] · [[openai-codex-cloud-internet-access]] · [[openai-codex-security-review-sdlc]] · [[openai-security-privacy]] · [[openssf-concise-guide-developing-more-secure-software]] · [[openssf-concise-guide-evaluating-open-source-software]] · [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]] · [[openssf-principles-package-repository-security]] · [[openssf-secure-oss-project-guide-openssf-baseline-badge]] · [[openssf-security-focused-guide-ai-code-assistant-instructions]] · [[openssf-what-dependency-firewall]] · [[owasp-application-security-verification-standard-5-0]] · [[owasp-ci-cd-security-cheat-sheet]] · [[owasp-mcp-security-cheat-sheet]] · [[owasp-npm-security-cheat-sheet]] · [[owasp-software-supply-chain-security-cheat-sheet]] · [[owasp-top-10-2025]] · [[owasp-top-10-agentic-applications-2026]] · [[owasp-top-10-ci-cd-security-risks]] · [[owasp-vulnerable-dependency-management-cheat-sheet]] · [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]] · [[scorecard-openssf-scorecard]] · [[slsa-specification-v1-2]] · [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
