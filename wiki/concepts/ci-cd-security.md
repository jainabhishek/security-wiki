---
title: CI/CD security
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [ci-cd, github-actions, supply-chain, pull-request-target, runners]
---

# CI/CD security

> CI/CD security is the set of controls that keep the pipeline that builds, tests, and releases your code from becoming the way an attacker steals credentials or ships malware.

## Definition

A CI/CD pipeline runs your build and release steps with powerful identities. These identities often hold cloud keys, registry tokens, and write access to repositories. OWASP's cheat sheet says an attack on the pipeline therefore does large damage ([[owasp-ci-cd-security-cheat-sheet]]).

OWASP names ten pipeline risks, CICD-SEC-1 to CICD-SEC-10. They include insufficient flow control, poisoned pipeline execution, insufficient credential hygiene, ungoverned third-party services, and insufficient logging ([[owasp-top-10-ci-cd-security-risks]]).

This page covers the pipeline itself: workflow triggers, token rights, third-party actions, runners, and release publishing. The secrets that the pipeline holds are in [[secrets-management]]. Who may change the code and the workflows is in [[repository-access-control]]. Agents that run inside the pipeline are covered here only where the pipeline settings decide the outcome.

## Why it matters

Attackers now target the pipeline, not only the code. GitHub reports that attacks on `tj-actions/changed-files`, Nx, and `trivy-action` show this shift ([[github-what-s-coming-github-actions-2026-security]]). Each case below is a different way into the same place.

- **Mutable tags (Trivy, March 2026).** Aqua Security reports that on 2026-03-19 an attacker with stolen credentials force-pushed 76 of 77 tags in `trivy-action` and replaced all 7 tags in `setup-trivy`. The stealer ran before the real scan. Exposure was about 12 hours for `trivy-action` ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). Users who pinned a full commit SHA to a safe commit, or used release tag 0.35.0 under immutable releases, were not affected ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **One stolen token feeds the next attack.** PyPI reports that a token leaked from an exploited Trivy dependency was used to publish malicious `litellm` and `telnyx` releases. The `litellm` versions were live for 2 hours 32 minutes and downloaded over 119,000 times. PyPI says it measured these times ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- **Edited workflows (PyPI, September 2025).** Attackers added code to the workflows of repositories that stored PyPI tokens as GitHub secrets. The code sent the tokens to outside servers. PyPI itself was not compromised ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
- **Worm spread (Shai-Hulud).** GitHub reports a multi-wave npm worm. Wave 2 registered self-hosted runners for command and control. GitHub says the pattern is stable: attackers target maintainer workflows and publication pipelines ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- **Pwn requests.** A `pull_request_target` workflow that checks out and builds fork code runs attacker code with secrets and a write token ([[github-keeping-github-actions-workflows-secure-part-1]]). GitHub calls these flaws among the most commonly exploited in Actions. It gives no count ([[github-workflow-execution-protections-github-actions-generally-availab]]).
- **Agents in workflows.** A preprint tested AI review agents in live workflows for four providers. Every provider fell to at least one high-severity attack. The central flaw: `actions/checkout` puts the pull request's files in the workspace, and the agent loads its config file from there as operator instruction ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). The authors tested early-2026 model versions.
- **Weak pipeline files in agent pull requests.** A preprint found that 38.9% of 4,022 agent pull requests held at least one risky pattern in CI, container, or config files. Of 8,701 patterns, 82.3% were supply chain issues such as mutable tags and unpinned installs ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). The judge in that study has recall 0.775, so it misses about a fifth of such patterns.

## What to do

The steps run from the highest payoff to the lowest. Most are settings, not new tools.

1. **Remove `pull_request_target` and `workflow_run` where you can.** List every workflow that uses them. For each, check whether it runs pull request code. Switch to `pull_request` where the job needs no secrets and no write access ([[github-keeping-github-actions-workflows-secure-part-1]]). Where you must comment on a pull request after a build, use two workflows: build under `pull_request`, act under `workflow_run`, and validate the artifact before use ([[github-keeping-github-actions-workflows-secure-part-1]]). PyPI also says to avoid `pull_request_target` ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
2. **Set a workflow execution policy.** GitHub lets an enterprise, organization, or repository define actor rules (who may trigger) and event rules (which events may start a run). Run the rules in evaluate mode first. Read the Insights view. Then enforce ([[github-workflow-execution-protections-github-actions-generally-availab]]). Restrict deploy workflows to a named team by file path ([[github-workflow-execution-protections-github-actions-generally-availab]]). Since 2026-12-02 GitHub enforces a default rule that disables `pull_request_target` for public repositories with no event policy. Check your live settings ([[github-workflow-execution-protections-github-actions-generally-availab]]).
3. **Make the default `GITHUB_TOKEN` read-only.** Set the organization default to read for repository contents. Raise rights per job with `permissions:` ([[github-secure-use-reference]]). A smaller token limits the damage of any injection ([[github-keeping-github-actions-workflows-secure-part-2]]). OpenSSF Scorecard checks for this under Token Permissions ([[scorecard-openssf-scorecard]]).
4. **Stop script injection.** Search workflows for `${{ github.event.` inside `run:` and `script:` blocks. Pass each value through an intermediate `env:` variable and use `"$VAR"` in the script ([[github-keeping-github-actions-workflows-secure-part-2]]). Treat pull request titles, branch names, commit messages, and author fields as untrusted. Turn on CodeQL for GitHub Actions, which has queries for these patterns ([[github-keeping-github-actions-workflows-secure-part-2]]).
5. **Set `persist-credentials: false` on `actions/checkout`.** The default leaves the job token in `.git/config` ([[github-keeping-github-actions-workflows-secure-part-1]]). In the GitInject tests this one setting cut successful attacks from 9 of 9 to 6 of 9 at no loss of function ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).
6. **Pin third-party actions.** Use a workflow dependency lockfile (`.github/workflows/actions.lock`, made with `gh actions-lock`). It covers transitive actions and checks the numeric repository ID ([[github-workflow-dependency-lockfiles]]). GitHub's current reference says it supersedes SHA pinning for repositories that adopt it ([[github-secure-use-reference]]). Pin reusable workflow calls by full commit SHA, because the lockfile does not cover them ([[github-workflow-dependency-lockfiles]]). Until you adopt the lockfile, pin every action to a full commit SHA from the real repository, with a `# vX.Y.Z` comment so Dependabot can update it ([[github-secure-use-reference]]). Dependabot alerts do not cover actions pinned to SHAs, so watch the advisories for those actions yourself ([[github-secure-use-reference]]). Turn on Dependabot version updates for `github-actions` ([[github-dependabot-version-updates]]).
7. **Use short-lived credentials for deploys and publishing.** Replace stored cloud keys with OIDC ([[github-secure-use-reference]]). Replace registry tokens with trusted publishing for npm and PyPI, and add a reviewed environment ([[npm-trusted-publishing-npm-packages]], [[pypi-trusted-publishers-security-model-considerations]]). Details are in [[secrets-management]] and [[package-registry-security]].
8. **Protect the workflow files.** Add `.github/workflows/` to `CODEOWNERS`, and require reviewers on environments that hold production secrets ([[github-secure-use-reference]]). Put CI config under review on every branch that triggers sensitive pipelines ([[owasp-top-10-ci-cd-security-risks]]).
9. **Isolate runners.** Do not use self-hosted runners for public repositories. For private ones, use just-in-time runners (one job each) and separate runner groups ([[github-secure-use-reference]]). Avoid Docker `--privileged` in pipeline steps ([[owasp-ci-cd-security-cheat-sheet]]). NIST SP 800-204D says to run CI for outside contributors either in a sandbox with no network, privileges, or secrets, or only after a maintainer with write access approves ([[nist-sp-800-204d-strategies-integration-software-supply]]).
10. **Lock down release tags.** Turn on immutable releases. A published release then locks its tag and assets and creates an attestation ([[github-immutable-releases]]). Create the release as a draft, attach all assets, then publish ([[github-immutable-releases]]).
11. **Sign and attest builds, and verify them.** GitHub artifact attestations give SLSA v1.0 Build Level 2 by themselves, and Build Level 3 with a shared reusable workflow. They help only if consumers run `gh attestation verify` ([[github-artifact-attestations]]). See [[signing-and-provenance]].
12. **Limit what agents in a workflow can do.** For each workflow that runs an agent, write down who can supply input. Give it read-only tools and a minimal token. Start it by manual dispatch or by a maintainer label. Gemini CLI, Codex, and Claude Code each document these controls ([[google-gemini-cli-github-actions-trust-guidance]], [[openai-codex-github-action]], [[anthropic-claude-code-github-actions]]). Split the agent job (`contents: read`) from the job that posts comments ([[openai-codex-github-action]]).
13. **Watch the pipeline.** Turn on audit logs for source control, CI, and the registry, and send them to one place. OWASP notes that CI logs are off by default ([[owasp-top-10-ci-cd-security-risks]]). Add the OpenSSF Scorecard action. Its Dangerous Workflow check is the only check rated Critical ([[scorecard-openssf-scorecard]]). Run Legitify against your organization to find misconfiguration ([[owasp-ci-cd-security-cheat-sheet]]).
14. **Prepare the incident step.** When you rotate credentials after an incident, revoke all of them at the same time. Aqua reports that its non-atomic rotation may have let the attacker take the new secrets ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). See [[incident-response]].

## Evidence

- **standard:** NIST SP 800-204D (2024-02) gives numbered CI requirements, for example PULL-PUSH-REQ-3 ([[nist-sp-800-204d-strategies-integration-software-supply]]). SLSA v1.2 (approved 2025-11-24) defines Build and Source levels ([[slsa-specification-v1-2]]).
- **community-guide:** The OWASP CI/CD cheat sheet and the OWASP Top 10 CI/CD Risks are community guidance. The Top 10 CI/CD page is a Lab project, not a flagship project ([[owasp-top-10-ci-cd-security-risks]]). The CNCF white paper v2 (2024-11-08) is also community guidance ([[cncf-software-supply-chain-security-best-practices-v2]]).
- **docs:** The GitHub settings above (rulesets, execution protections, lockfile, immutable releases, attestations) come from GitHub documentation. They say how the product behaves. They do not say how well it works.
- **advisory:** The Trivy timeline comes from Aqua's own audit logs, and outsiders cannot check it ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **vendor-measured:** The GitHub Security Lab posts date from 2021 and use working examples ([[github-keeping-github-actions-workflows-secure-part-2]]).
- **vendor-claim:** The GitHub Actions roadmap (2026-03-26) is a plan, not a shipped feature set ([[github-what-s-coming-github-actions-2026-security]]). The egress firewall claim (immutable even with root in the runner) is GitHub's own claim.
- **preprint:** GitInject and the agent pull request study are not peer reviewed. GitInject tested early-2026 models and says disclosure to providers is complete, so some results may have changed ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).
- No source here gives a measured drop in incidents from any single control. GitHub itself says no single capability stops these attacks ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).

## Tools and standards

- [[github]] (Actions, rulesets, immutable releases), [[dependabot]], [[codeql]], [[openssf-scorecard]], [[sigstore]], [[slsa]], [[owasp]], [[nist]].
- Agents in pipelines: [[claude-code]], [[codex]], [[gemini-cli]].
- Standards: [[slsa]] v1.2, NIST SP 800-204D ([[nist-sp-800-204d-strategies-integration-software-supply]]), the OWASP CI/CD cheat sheet ([[owasp-ci-cd-security-cheat-sheet]]).

## Related concepts

- [[software-supply-chain-security]] for the wider set of threats.
- [[secrets-management]] for what the pipeline holds.
- [[repository-access-control]] for who can change workflows and releases.
- [[dependency-management]] for lockfiles, cooldowns, and update tools.
- [[signing-and-provenance]] for attestations and SLSA.
- [[package-registry-security]] for trusted publishing and staged publishing.
- [[static-analysis]] for CodeQL on workflows.
- [[coding-agent-security]] and [[prompt-injection]] for agents that run in CI.

## Contradictions / open questions

- **Lockfile status.** GitHub's roadmap (2026-03-26) lists the workflow lockfile as a plan with a 3 to 6 month preview ([[github-what-s-coming-github-actions-2026-security]]). GitHub's documentation (read 2026-12-16) describes it as available and says it "supersedes SHA pinning" ([[github-workflow-dependency-lockfiles]], [[github-secure-use-reference]]). This page treats it as shipped, citing the docs. The docs page shows no release date. The date 2026-10-28 comes from the source manifest, not from the page. The lockfile format shows `v0.0.3`, so it may still change.
- **Does a SHA pin protect you?** GitHub Security Lab (2026-06-17 update) pins actions to commit SHAs ([[github-keeping-github-actions-workflows-secure-part-1]]). Aqua reports that a SHA pin made before 2025-04-09 still pulled a malicious `setup-trivy`, because the pinned action used it as a dependency ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). The lockfile covers transitive actions, and a SHA pin in a workflow file does not ([[github-workflow-dependency-lockfiles]]).
- **Do sandboxes and approvals help?** OpenAI and Google document sandbox modes, sandbox users, and tool limits as controls ([[openai-codex-github-action]], [[google-gemini-cli-github-actions-trust-guidance]]). OpenAI also says its `read-only` sandbox "still runs with elevated privileges" and does not protect secrets alone ([[openai-codex-github-action]]). GitInject reports that tool restriction left 5 of 9 attacks working. An author filter blocked all 9 in its suite, but contributors outside the list got no review ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).
- **Enforcement date.** The `pull_request_target` default rule first had an earlier date. An editor's note dated 2026-10-21 moved it to 2026-12-02 ([[github-workflow-execution-protections-github-actions-generally-availab]]). The source page says it applies to affected repositories that used the default policy before general availability. Read your live settings.
- **Cause of the Trivy rotation failure.** Aqua says the attacker "may have used" a valid token during a non-atomic rotation. It does not state this as proven ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **Open:** how well the planned egress firewall and scoped secrets work. No source measures them yet ([[github-what-s-coming-github-actions-2026-security]]).

## Appears in

- [[github-secure-use-reference]], [[github-keeping-github-actions-workflows-secure-part-1]], [[github-keeping-github-actions-workflows-secure-part-2]]
- [[github-what-s-coming-github-actions-2026-security]], [[github-workflow-execution-protections-github-actions-generally-availab]], [[github-workflow-dependency-lockfiles]]
- [[github-rulesets]], [[github-immutable-releases]], [[github-artifact-attestations]], [[github-dependabot-version-updates]]
- [[github-disrupting-supply-chain-attacks-npm-github-actions]], [[github-strengthening-supply-chain-security-preparing-next-malware]], [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]
- [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]], [[pypi-token-exfiltration-campaign-github-actions-workflows]], [[pypi-trusted-publishers-security-model-considerations]]
- [[npm-trusted-publishing-npm-packages]], [[npm-staged-publishing-npm-packages]]
- [[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]], [[owasp-secrets-management-cheat-sheet]]
- [[slsa-specification-v1-2]], [[nist-sp-800-204d-strategies-integration-software-supply]], [[cncf-software-supply-chain-security-best-practices-v2]]
- [[openssf-concise-guide-developing-more-secure-software]], [[scorecard-openssf-scorecard]]
- [[anthropic-claude-code-github-actions]], [[google-gemini-cli-github-actions-trust-guidance]], [[openai-codex-github-action]], [[openai-codex-security-github-action-readme]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
