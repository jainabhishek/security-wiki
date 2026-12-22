---
title: Secrets management
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [secrets, credentials, oidc, secret-scanning, push-protection]
---

# Secrets management

> Secrets management keeps API keys, tokens, and passwords out of code, gives them a short life and a narrow scope, and lets you revoke them fast.

## Definition

A secret is a credential that proves identity or grants access: an API key, a database password, a cloud key, a registry token, or a certificate. OWASP's cheat sheet covers the whole lifecycle: creation, storage, delivery, rotation, detection, and recovery after a leak ([[owasp-secrets-management-cheat-sheet]]).

The cheat sheet argues for one central store with access by path and least privilege. It also argues for automated delivery, dynamic short-lived secrets, and rotation based on risk ([[owasp-secrets-management-cheat-sheet]]). The pipeline side is in [[ci-cd-security]]. Who can read repository secrets is also a question for [[repository-access-control]].

## Why it matters

Stolen credentials are the common first step in the supply chain attacks of 2025 and 2026. The incidents below show how one stolen token turns into more.

- **Trivy to PyPI.** Aqua Security reports that a non-atomic credential rotation in March 2026 may have let an attacker take the new secrets. The attacker then force-pushed 76 of 77 tags in `trivy-action` ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). PyPI reports that a token leaked from an exploited Trivy dependency was then used to publish malicious `litellm` and `telnyx` releases ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- **Workflow edits that steal tokens.** In September 2025 attackers changed GitHub Actions workflows in repositories that stored PyPI tokens as secrets. The code sent the tokens to outside servers. PyPI invalidated the tokens and says Trusted Publishers cut the risk a lot ([[pypi-token-exfiltration-campaign-github-actions-workflows]]). GitGuardian's own post title cites 3,325 stolen secrets. The PyPI post gives no count.
- **Worms that hold tokens.** GitHub reports that the Shai-Hulud malware scavenges tokens at install time. It can hold some of them for weeks or months before the next campaign ([[github-strengthening-supply-chain-security-preparing-next-malware]]).
- **Tools that hunt for tokens.** Mandiant reports that the QUIETVAULT stealer looks for local AI command-line tools. It runs fixed prompts to find configuration files and collect GitHub and npm tokens ([[google-m-trends-2026-report-executive-edition]]). Mandiant also reports that stolen long-lived OAuth tokens and session cookies bypass MFA ([[google-m-trends-2026-report-executive-edition]]).
- **Secrets in agent pull requests.** A preprint studied 4,022 agent pull requests. It found 252 critical findings that were hard-coded secrets. Of 272 labeled secret findings, 74 (27.2%) were real credentials. A human committed 50 of those 74 (67.6%). Reviewers commented on 14 of 74 (18.9%) ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- **Agents that can reach secrets.** Anthropic warns that a dev container run with `--dangerously-skip-permissions` does not stop a malicious project from sending out anything reachable inside the container, including the `~/.claude` credentials ([[anthropic-development-containers]]). In the GitInject tests, an injected command read a Gemini API key from `/proc/self/environ` ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).

CISA and the FBI list hard-coded credentials in source code as bad practice number 8 ([[cisa-product-security-bad-practices]]).

## What to do

1. **Turn on push protection for the whole organization.** It blocks a push that holds a secret before the secret enters history. Include generic patterns, which need an extra setting. Repository-level protection is off by default and needs GitHub Secret Protection ([[github-push-protection]]). NIST SP 800-204D requires push protection on all repositories and signed commits ([[nist-sp-800-204d-strategies-integration-software-supply]]).
2. **Control who can bypass.** By default anyone with write access can bypass a block. Turn on delegated bypass so requests go to the security team. Treat an open "I'll fix it later" alert as a secret to rotate now ([[github-push-protection]]).
3. **Write a rule that agents never bypass push protection alone.** GitHub states that agents need authorization before they bypass or work around a block ([[github-push-protection-beyond-predefined-secret-patterns]]).
4. **Add a pre-commit scanner and a second scanner in CI.** Use `gitleaks` or `git-secrets` ([[owasp-ci-cd-security-cheat-sheet]]). OWASP advises two or more scanners with de-duplication, because push protection sees only pushes to GitHub ([[owasp-secrets-management-cheat-sheet]]).
5. **Block secret files by path.** Add a push ruleset for `**/*.pem` and `**/*.key`. Turn on "Require secret scanning alerts are resolved". That rule blocks the merge, not the push. It does not cover AI-detected secrets ([[github-rulesets]]).
6. **Replace stored cloud keys in CI with OIDC.** Separate "may exchange a token" from "may read a secret" ([[owasp-ci-cd-security-cheat-sheet]]). GitHub recommends OIDC to cloud providers instead of stored keys ([[github-secure-use-reference]]).
7. **Replace registry tokens with trusted publishing.** Use it on npm and PyPI. Add a reviewed environment and tag protection. PyPI tokens from this flow expire within 15 minutes ([[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]]). See [[package-registry-security]].
8. **Make the pipeline token small.** Set the default `GITHUB_TOKEN` to read-only. Remember that any user with write access can read all repository secrets ([[github-secure-use-reference]]). Use environment secrets with required reviewers for production ([[github-secure-use-reference]]).
9. **Move production secrets into one secrets manager.** Record the owner, purpose, and next rotation date. Keep the platform's own admin credentials in an independent store ([[owasp-secrets-management-cheat-sheet]]). Prefer dynamic short-lease secrets for databases and cloud services ([[owasp-secrets-management-cheat-sheet]]).
10. **Rotate by risk, and rotate all at once after an incident.** Rotate at once on suspected compromise ([[owasp-secrets-management-cheat-sheet]]). Revoke every reachable credential at the same time. Aqua reports that its non-atomic rotation may have given the attacker a second chance ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). A vault lease ending does not stop the backing service from accepting the credential ([[owasp-secrets-management-cheat-sheet]]).
11. **Deliver secrets without environment variables where you can.** Use mounted in-memory volumes or a sidecar. Never use Docker `ENV` or `ARG` for secrets ([[owasp-secrets-management-cheat-sheet]]). Do not store a JSON or YAML blob as one secret, and register derived values such as Base64 forms for masking. Log masking is not guaranteed ([[github-secure-use-reference]]).
12. **Set `persist-credentials: false` on `actions/checkout`.** The default leaves the job token on disk ([[github-keeping-github-actions-workflows-secure-part-2]]).
13. **Give each coding agent its own identity and short-lived credentials.** Do not mount `~/.ssh` or cloud credential files into agent containers ([[anthropic-development-containers]]). Use workload identity federation with `id-token: write` for Claude Code in CI, so no long-lived key is stored ([[anthropic-claude-code-github-actions]]). Use credential masking and deny rules for credential paths ([[anthropic-securing-coding-agents-enterprise]]). See [[agent-identity-and-credentials]].
14. **Plant decoys.** Place decoy credentials where an agent has no task, and alert on any use. Anthropic reports that its refusal-string method would have stopped about 93% of sandbox escapes in its own Siren test ([[anthropic-containing-ai-agents-honeytokens]]).
15. **Write and rehearse the response runbook.** Steps: revoke, rotate, delete from exposed systems, review logs, name the contact. Alert when a pipeline credential reads a secret from an unexpected IP address ([[owasp-secrets-management-cheat-sheet]]). See [[incident-response]].
16. **Require phishing-resistant MFA and set a maximum token lifetime.** Passkeys or hardware keys on GitHub, registries, and email. Remove unused GitHub Apps and OAuth apps each quarter ([[github-strengthening-supply-chain-security-preparing-next-malware]]).

## Evidence

- **standard:** CISA and FBI Product Security Bad Practices v2 (2025-01-17) is voluntary guidance ([[cisa-product-security-bad-practices]]). NIST SP 800-204D (2024-02) gives the push protection requirement ([[nist-sp-800-204d-strategies-integration-software-supply]]).
- **community-guide:** The OWASP Secrets Management and CI/CD cheat sheets are consensus guidance ([[owasp-secrets-management-cheat-sheet]]). The OpenSSF package repository principles (v0.1) list secret-scanner integration with automatic revocation at Level 3 ([[openssf-principles-package-repository-security]]).
- **docs:** Push protection, rulesets, and trusted publishing facts come from product documentation and say how the products behave.
- **vendor-measured:** The honeytoken result (about 93%) comes from Anthropic's own Siren evaluation. It covers over 1,700 scenarios in 26 environments ([[anthropic-containing-ai-agents-honeytokens]]).
- **advisory:** The Trivy timeline comes from Aqua's audit logs ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **vendor-claim:** GitHub reports that its AI classifier "more than doubled" the pushes where push protection caught a secret. It gives no precision figure ([[github-push-protection-beyond-predefined-secret-patterns]]). GitHub also says validation for agents "proactively prevented hundreds" of leaks, with no method shown ([[github-security-validation-third-party-coding-agents]]).
- **preprint:** The agent pull request study uses an LLM judge with precision 0.908 and recall 0.775 ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). The AI code measurement is also a preprint ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]).

## Tools and standards

- [[github]] (push protection, secret scanning, rulesets), [[codeql]], [[openssf-scorecard]], [[sigstore]], [[claude-code]], [[codex]], [[gemini-cli]].
- Standards: [[owasp-asvs]] 5.0 (see [[owasp-application-security-verification-standard-5-0]]), [[nist]] SP 800-204D, [[cisa]] bad practices.

## Related concepts

- [[ci-cd-security]] for how pipelines hold and leak secrets.
- [[repository-access-control]] for rulesets and bypass lists.
- [[agent-identity-and-credentials]] and [[agent-sandboxing]] for agent credentials.
- [[package-registry-security]] for trusted publishing.
- [[ai-generated-code-risks]] for secrets in AI-written code.
- [[incident-response]] for the rotation runbook.
- [[software-supply-chain-security]] for the wider attack pattern.

## Contradictions / open questions

- **Who leaks secrets in agent pull requests.** The agent pull request study (2026-07-14) found a human committed 67.6% of the genuine leaked secrets ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). A study of labeled AI code (2026-03-28) found that human code has more hard-coded passwords, tokens, and keys than AI code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]). The datasets differ: one covers agent pull requests, the other covers code that developers labeled as AI-written. Neither shows that agents are safer.
- **Where secrets should live in CI.** The OWASP CI/CD cheat sheet ranks three options and puts first the option that keeps secrets out of CI/CD, so the deployed service fetches its own through a platform identity ([[owasp-ci-cd-security-cheat-sheet]]). GitHub's guides mostly describe fetching short-lived credentials by OIDC inside the pipeline ([[github-secure-use-reference]]). These are different levels of the same advice, not a direct conflict.
- **Environment variables.** OWASP says avoid them for secrets where you can ([[owasp-secrets-management-cheat-sheet]]). The Claude Code Action and Codex Action docs store API keys as GitHub secrets, which reach the job as environment variables ([[anthropic-claude-code-github-actions]], [[openai-codex-github-action]]). Codex's docs add `drop-sudo` to protect the key in memory ([[openai-codex-github-action]]).
- **Secrets scope is changing.** GitHub's March 2026 roadmap says write access will stop granting secret management, and a custom role will grant it. It also plans scoped secrets bound to branches, environments, and workflow paths. This is a plan, not a shipped feature, as of the roadmap date ([[github-what-s-coming-github-actions-2026-security]]).
- **Honeytoken limits.** Anthropic says that about 4% of escapes avoided the tokens because of real limits: the agent did not probe, or probing missed the tokens. It says that honeytokens work together with sandboxing and other controls ([[anthropic-containing-ai-agents-honeytokens]]). The reference server is unmaintained and has no contributions accepted ([[anthropic-honeytokens]]). Only Claude Enterprise customers with Inference hooks can use it as built.
- **Open:** the 3,325 count comes only from a GitGuardian post title, not from PyPI ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).

## Appears in

- [[owasp-secrets-management-cheat-sheet]], [[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]], [[owasp-npm-security-cheat-sheet]]
- [[github-push-protection]], [[github-push-protection-beyond-predefined-secret-patterns]], [[github-rulesets]], [[github-secure-use-reference]]
- [[github-keeping-github-actions-workflows-secure-part-1]], [[github-keeping-github-actions-workflows-secure-part-2]], [[github-what-s-coming-github-actions-2026-security]], [[github-workflow-execution-protections-github-actions-generally-availab]]
- [[github-trivy-ecosystem-supply-chain-temporarily-compromised]], [[github-disrupting-supply-chain-attacks-npm-github-actions]], [[github-strengthening-supply-chain-security-preparing-next-malware]]
- [[github-s-agentic-security-principles-make-ai]], [[github-security-validation-third-party-coding-agents]]
- [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]], [[pypi-token-exfiltration-campaign-github-actions-workflows]], [[pypi-trusted-publishers-security-model-considerations]], [[npm-trusted-publishing-npm-packages]]
- [[cisa-product-security-bad-practices]], [[nist-sp-800-204d-strategies-integration-software-supply]], [[nist-guidelines-minimum-standards-developer-verification-software]], [[cncf-software-supply-chain-security-best-practices-v2]]
- [[openssf-concise-guide-developing-more-secure-software]], [[openssf-principles-package-repository-security]], [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[anthropic-honeytokens]], [[anthropic-containing-ai-agents-honeytokens]], [[anthropic-authentication]], [[anthropic-claude-code-github-actions]], [[anthropic-development-containers]], [[anthropic-securing-coding-agents-enterprise]], [[anthropic-sandbox-runtime]], [[anthropic-eng-claude-code-sandboxing]]
- [[openai-codex-github-action]], [[openai-codex-cloud-internet-access]], [[google-gemini-cli-github-actions-trust-guidance]], [[google-faq]]
- [[google-m-trends-2026-report-executive-edition]], [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
