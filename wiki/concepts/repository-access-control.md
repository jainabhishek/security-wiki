---
title: Repository access control
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [branch-protection, rulesets, code-review, least-privilege, immutable-releases]
---

# Repository access control

> Repository access control decides who and what can change code, workflows, and releases, and forces a second person or a check to approve each change.

## Definition

Repository access control is the set of rules on your source host that limit pushes, merges, tag changes, and release changes. On GitHub the main tool is the ruleset. A ruleset is a named list of rules for one repository or for many repositories in an organization ([[github-rulesets]]).

Rulesets stack with classic branch protection. All matching rules apply, and the most restrictive version of each rule wins. Anyone with read access can see the active rulesets ([[github-rulesets]]).

SLSA v1.2 puts the same idea into levels. Its Source Track runs from Source L1 (version control) to Source L4 (two trusted persons agree to each change on a protected branch: the author plus one reviewer, or two reviewers) ([[slsa-specification-v1-2]]). SLSA v1.2 was approved on 2025-11-24 ([[slsa-announcing-slsa-v1-2]]).

This page covers people, bots, and agents that hold write rights. It does not cover secret storage ([[secrets-management]]) or the workflow settings themselves ([[ci-cd-security]]).

## Why it matters

OWASP's first CI/CD risk is insufficient flow control: no single account should be able to ship code or artifacts alone. It cites a backdoor pushed to the PHP git repository, a Homebrew auto-merge bypass (2021), and bypass of required reviews with GitHub Actions ([[owasp-top-10-ci-cd-security-risks]]). SLSA's threat model adds cases that two-party review could catch: one actor with several accounts, a robot account that submits without review, and abuse of rule exceptions ([[slsa-specification-v1-2]]).

Recent incidents show the other side: attackers who already hold a token use the rights it carries.

- GitHub reports that Shai-Hulud wave 2 registered self-hosted runners for command and control. GitHub advises branch protection and code scanning on every repository that publishes packages ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- Aqua reports that a force-push moved 76 of 77 `trivy-action` tags. Immutable releases protected the versions that used them ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- Write access to a repository lets a user read all its secrets ([[github-secure-use-reference]]). In the 2025 PyPI campaign, attackers edited workflows so that the workflows sent stored PyPI tokens to outside servers ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
- GitHub's roadmap says write access will stop granting secret management, and a custom role will grant it. This is a plan from 2026-03-26 ([[github-what-s-coming-github-actions-2026-security]]).
- Agents act with someone's rights. Anthropic says an agent that acts "as the user" breaks down in shared channels, because no single person's permissions are the right ones ([[anthropic-agent-identity-access-model]]).

## What to do

1. **Put every default and release branch under one organization-wide ruleset.** Require a pull request and at least one approval. Block force pushes and deletions. These two are on by default ([[github-rulesets]]). OWASP and CNCF also say no one should merge alone ([[owasp-ci-cd-security-cheat-sheet]], [[cncf-software-supply-chain-security-best-practices-v2]]).
2. **Stop approvals from going stale.** Turn on "Dismiss stale pull request approvals" and "Require approval of the most recent reviewable push". GitHub notes that dismissing stale reviews is safer against a hijacked pull request ([[github-rulesets]]).
3. **Require code owner review on sensitive paths.** Use `CODEOWNERS` for `.github/workflows/`, authentication code, and infrastructure files ([[github-secure-use-reference]], [[github-rulesets]]). Use "Required reviewers" for security-team review on those paths. The limit is 15 teams, each with 0 to 10 approvals ([[github-rulesets]]).
4. **Require status checks, and pin each check to the app that posts it.** Cover tests, static analysis, and dependency review ([[github-rulesets]]).
5. **Keep the bypass list short.** Name roles and apps. Review the list each quarter ([[github-rulesets]]). OWASP says reviews must not be bypassable, and auto-merge rules need limits and review ([[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]]).
6. **Block secrets and bad files at push time.** Add a push ruleset for file paths such as `**/*.pem`, and turn on "Require secret scanning alerts are resolved". That rule blocks the merge, not the push. It does not support AI-detected secrets ([[github-rulesets]]). See [[secrets-management]].
7. **Require signed commits on release branches.** Tell developers how to rewrite unsigned commits. An unsigned commit on a head branch can block a squash merge ([[github-rulesets]]). NIST SP 800-204D requires signed commits and says merge approvers cannot approve their own merges ([[nist-sp-800-204d-strategies-integration-software-supply]]).
8. **Require MFA, and prefer phishing-resistant MFA.** OpenSSF baseline requirement OSPS-AC-01.01 requires MFA for sensitive resources in the authoritative repository. GitHub has required MFA since March 2023 ([[openssf-secure-oss-project-guide-openssf-baseline-badge]]). OpenSSF also advises MFA for every privileged developer ([[openssf-concise-guide-developing-more-secure-software]]). Use passkeys or hardware keys on GitHub, registries, and email ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
9. **Limit who can start workflows.** Use actor rules and event rules in a workflow execution policy. Restrict `deploy.yml` to one team by file path ([[github-workflow-execution-protections-github-actions-generally-availab]]).
10. **Gate production with environments.** Add required reviewers on environments that hold production secrets. For publishing, add tag protection for `v*` tags ([[github-secure-use-reference]], [[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]]).
11. **Turn on immutable releases for repositories that publish binaries or actions.** A published release locks its tag and assets. You cannot reuse a deleted tag name. A new repository with an old name cannot reuse old tags ([[github-immutable-releases]]).
12. **Review package-publisher rosters when people leave.** Trusted Publishers belong to projects, not users. Add "review Trusted Publishers" to the maintainer offboarding checklist ([[pypi-trusted-publishers-security-model-considerations]]). Allow only `npm stage publish` and require a 2FA approver for each release ([[npm-trusted-publishing-npm-packages]], [[npm-staged-publishing-npm-packages]]).
13. **Give each agent its own identity.** Do not reuse a person's token. Use separate read-only and write credentials for the same service, and attach the write credential only to a small private channel ([[anthropic-agent-identity-access-model]]). Revoking one identity then cuts the agent's access everywhere ([[anthropic-agent-identity-access-model]]).
14. **Know how each agent opens pull requests.** GitHub's Copilot agent can only open pull requests, cannot commit to the default branch, and is co-committed by the initiating user ([[github-s-agentic-security-principles-make-ai]]). The ruleset adds one extra approval for unattributed Copilot pull requests, on by default in public preview ([[github-rulesets]]). Check what other agents do.
15. **Keep write-access checks on for agent triggers.** The Claude Code Action checks that the triggering user has write access and that the actor is not an unlisted bot. Do not widen `allowed_non_write_users` or `allowed_bots` without a reason ([[anthropic-claude-code-github-actions]]). The Codex Action defaults to users with write access ([[openai-codex-github-action]]). Gemini CLI advises manual start for untrusted input ([[google-gemini-cli-github-actions-trust-guidance]]).
16. **Read the app's permission list before you install it.** The shared Claude GitHub App holds many permissions, including Administration (read) and Workflows. GitHub does not let you accept a subset. For fewer permissions, create a custom GitHub App ([[anthropic-claude-code-github-actions]]).
17. **Protect the branch that holds review instructions.** Claude Code Review reads `REVIEW.md` from the base or default branch, never from the pull request. Some `REVIEW.md` features work only when that branch is protected by a ruleset ([[anthropic-code-review]]).
18. **Run Scorecard and audit.** Scorecard checks Branch Protection, Code Review, and Token Permissions, all rated High risk ([[scorecard-openssf-scorecard]]). Run Legitify to find misconfiguration, and send audit logs to one store ([[owasp-ci-cd-security-cheat-sheet]]).

## Evidence

- **standard:** SLSA v1.2 (2025-11-24) defines the Source Track levels ([[slsa-specification-v1-2]]). NIST SP 800-204D (2024-02) gives numbered requirements ([[nist-sp-800-204d-strategies-integration-software-supply]]). The CISA attestation form (2024-05-14) asks producers to attest to protected source supply chains. Its landing page now cites OMB M-26-05, under which agencies "may choose" to use it ([[cisa-secure-software-development-attestation-form]]).
- **community-guide:** OWASP CI/CD guidance, the OWASP supply chain cheat sheet ([[owasp-software-supply-chain-security-cheat-sheet]]), the OpenSSF baseline, and the CNCF paper. The OpenSSF baseline badge answers are mostly self-asserted ([[openssf-secure-oss-project-guide-openssf-baseline-badge]]).
- **docs:** All ruleset, execution policy, and immutable release facts are product documentation. They say how GitHub behaves, not how often a control stops an attack.
- **vendor-claim:** The roadmap items (scoped secrets, secrets permission change) are plans ([[github-what-s-coming-github-actions-2026-security]]). The agentic principles post gives no test data ([[github-s-agentic-security-principles-make-ai]]). Anthropic's agent identity model describes planned features (just-in-time grants) as not shipped ([[anthropic-agent-identity-access-model]]).
- **preprint:** The agent pull request study found that a bot or reviewer commented on only 14 of 74 genuine secrets (18.9%) ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). Review alone caught few leaks.
- No source here measures how much a ruleset reduces compromise. Treat the checklist as consensus guidance.

## Tools and standards

- [[github]] (rulesets, CODEOWNERS, immutable releases), [[openssf-scorecard]], [[codeql]], [[sigstore]], [[claude-code]], [[codex]], [[gemini-cli]].
- Standards: [[slsa]] v1.2 Source Track, [[nist-ssdf]], [[owasp]] CI/CD guidance, [[openssf]] baseline.

## Related concepts

- [[ci-cd-security]] for workflow triggers and tokens.
- [[secrets-management]] for push protection and secret scope.
- [[secure-code-review]] for what reviewers check.
- [[signing-and-provenance]] for signed commits, attestations, and SLSA.
- [[package-registry-security]] for publisher rosters and staged publishing.
- [[agent-identity-and-credentials]] and [[agent-permissions-and-approvals]] for agents.
- [[coding-agent-security]] for the wider agent risks.

## Contradictions / open questions

- **Which approval setting is safest.** GitHub's docs list "approval of the most recent reviewable push" (a person other than the last pusher) and "dismiss stale approvals". The docs note that dismissing stale reviews is safer if you worry about hijacked pull requests ([[github-rulesets]]). The ruleset page does not say that one replaces the other. This page advises both.
- **Review as a control for secrets.** The agent pull request study found reviewers commented on 18.9% of genuine leaked secrets ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). OWASP and SLSA still treat two-party review as a core control ([[owasp-top-10-ci-cd-security-risks]], [[slsa-specification-v1-2]]). The study covers secrets only, so it does not show that review fails in general.
- **AI review is not a gate.** Claude Code Review does not approve or block a pull request by default ([[anthropic-code-review]]). OpenAI says its Codex Code Review is an extra reviewer, and tests, branch protections, and required approvals remain the hard enforcement ([[openai-codex-code-review-rules]]). Both vendors agree. Their data covers different tools and dates (docs read 2026-12-16 and a 2026-07-20 post).
- **Agent identity.** GitHub's Copilot agent uses its own identity with a co-committing user ([[github-s-agentic-security-principles-make-ai]]). Anthropic's Claude Tag model gives the agent its own account in each system ([[anthropic-agent-identity-access-model]]). The Claude Code Action runs with a shared GitHub App that holds many permissions ([[anthropic-claude-code-github-actions]]). No source compares the three designs.
- **Login limits are not complete.** Claude Code's `forceLoginOrgUUID` is not enforced by `claude setup-token` and `/install-github-app`. Only `forceLoginMethod` is ([[anthropic-authentication]]).
- **Open:** whether the planned custom role for secrets and the scoped secrets feature shipped. The roadmap (2026-03-26) gives only target windows of 3 to 6 months ([[github-what-s-coming-github-actions-2026-security]]). Check GitHub's changelog.

## Appears in

- [[github-rulesets]], [[github-secure-use-reference]], [[github-immutable-releases]], [[github-workflow-execution-protections-github-actions-generally-availab]]
- [[github-what-s-coming-github-actions-2026-security]], [[github-keeping-github-actions-workflows-secure-part-1]], [[github-disrupting-supply-chain-attacks-npm-github-actions]]
- [[github-strengthening-supply-chain-security-preparing-next-malware]], [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]
- [[github-push-protection]], [[github-push-protection-beyond-predefined-secret-patterns]], [[github-agentic-autofix-code-scanning-alerts-public-preview]], [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]]
- [[github-s-agentic-security-principles-make-ai]]
- [[slsa-specification-v1-2]], [[slsa-announcing-slsa-v1-2]], [[nist-sp-800-204d-strategies-integration-software-supply]], [[cisa-secure-software-development-attestation-form]]
- [[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]], [[owasp-software-supply-chain-security-cheat-sheet]], [[cncf-software-supply-chain-security-best-practices-v2]]
- [[openssf-concise-guide-developing-more-secure-software]], [[openssf-secure-oss-project-guide-openssf-baseline-badge]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], [[scorecard-openssf-scorecard]]
- [[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]], [[npm-staged-publishing-npm-packages]], [[pypi-token-exfiltration-campaign-github-actions-workflows]]
- [[anthropic-agent-identity-access-model]], [[anthropic-authentication]], [[anthropic-code-review]], [[anthropic-configure-permissions]], [[anthropic-hooks-reference]], [[anthropic-security]], [[anthropic-claude-code-github-actions]]
- [[openai-codex-code-review-rules]], [[openai-codex-github-action]], [[openai-codex-security-github-action-readme]], [[google-gemini-cli-github-actions-trust-guidance]], [[google-secure-design-google]], [[google-faq]], [[google-m-trends-2026-report-executive-edition]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
