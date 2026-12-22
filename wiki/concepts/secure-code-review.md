---
title: Secure code review
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [code-review, pull-requests, ai-review, merge-gates, branch-protection]
---

# Secure code review

> Secure code review is the check of a code change for security flaws before it merges, done by people, by tools, or by AI reviewers, with rules that decide what can merge.

## Definition

OWASP names two kinds of review. A baseline review covers the whole codebase. It suits a new application, a major release, a legacy onboarding, a compliance need, or a post-incident check. A diff-based review covers one change, such as a pull request, a hotfix, or a CI-triggered review ([[owasp-secure-code-review-cheat-sheet]]).

OWASP says to run automated tools first and use their output to direct the human review. Humans add most value where tools are weak: business logic, authorization, race conditions, cryptographic misuse, and design flaws ([[owasp-secure-code-review-cheat-sheet]]). The sheet is a community guide. It does not mention AI-assisted review ([[owasp-secure-code-review-cheat-sheet]]).

AI reviewers are a newer layer. They read the diff and nearby code, report findings, and in some products verify each finding before they post it. Examples are Claude Code Review ([[anthropic-code-review]]), the `claude-code-security-review` action ([[anthropic-claude-code-security-review]]), and Codex Security pull request review ([[openai-codex-security]]). None of the vendor docs claim that a review with no findings proves the code is safe ([[anthropic-code-review]], [[openai-codex-security-github-action-readme]]).

A merge gate is a repository rule that blocks a merge until required checks and approvals pass. GitHub rulesets are one way to set gates ([[github-rulesets]]).

## Why it matters

- Review is the last point where a person can see a change before production. Anthropic reports that its engineers ship 8x as much code per quarter as in 2021 to 2025, so review became the bottleneck. OpenAI says weekly pull request volume at OpenAI more than doubled since Q4 (both `vendor-claim`) ([[anthropic-securing-ai-native-sdlc]], [[openai-codex-code-review-rules]]).
- Secrets slip through. In 4,022 agent pull requests, 74 of 272 labeled secret smells were genuine. A bot or reviewer commented on 14 of the 74 (18.9%), so 81.1% drew no comment (`preprint`) ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- Review can miss bugs that running code finds. Meta reports that generated tests that run on risky diffs caught 74 serious privacy bugs in the first half of 2026 (`vendor-claim`) ([[engineering-catching-bugs-before-they-land-jittesting-s]]). Anthropic's review docs say a review reads the code and does not run it ([[anthropic-code-review]]).
- Reviewers can approve unsafe AI patches. In PatchBench, checking only that the original crash stops overstates success by 1.83x, and about 25% of agent patches look memorized (`preprint`) ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).
- The review system is a target. The README for the Claude security review action says it is "not hardened against prompt injection" ([[anthropic-claude-code-security-review]]). A same-named check from another branch can mimic a required check ([[openai-codex-security-github-action-readme]]).
- Review is also where a malicious dependency or workflow change gets caught. OWASP asks for peer review that looks for malicious code, not only bugs ([[owasp-software-supply-chain-security-cheat-sheet]]).

## What to do

This checklist suits a software company of 20 to 200 people. The first steps are the cheapest and most important.

1. **Protect every main and release branch with one organization ruleset.** Require a pull request and at least one approval. Turn on "Dismiss stale pull request approvals" and "Require approval of the most recent reviewable push". GitHub rulesets stack, and the most restrictive rule wins ([[github-rulesets]]).
2. **Block self-approval of merges.** NIST SP 800-204D says merge approvers cannot approve their own merges ([[nist-sp-800-204d-strategies-integration-software-supply]]).
3. **Require code owner review on sensitive paths.** Include `.github/workflows` and `CODEOWNERS` ([[github-secure-use-reference]]). Anthropic's security plugin treats edits under `.github/workflows/` as a risk class ([[anthropic-catch-security-issues-as-claude-writes-code]]).
4. **Run automated checks first and require them.** Use SAST, secret scanning, and dependency scanning as required status checks. Accept a status only from a named GitHub App ([[github-rulesets]], [[nist-guidelines-minimum-standards-developer-verification-software]]). Turn on push protection. The ruleset rule "Require secret scanning alerts resolved" is in public preview, and it does not support AI-detected secrets ([[github-rulesets]]).
5. **Use diff-based review on every pull request and baseline review at set moments.** Escalate to a baseline review when a significant concern appears ([[owasp-secure-code-review-cheat-sheet]]).
6. **Give reviewers the context.** Read the threat model, past findings, and security requirements before the review. Trace data from sources to sinks and check each trust boundary ([[owasp-secure-code-review-cheat-sheet]]).
7. **Use the seven OWASP checklists.** They cover input validation, authentication and sessions, authorization, cryptography, business logic, configuration and deployment, and security monitoring ([[owasp-secure-code-review-cheat-sheet]]).
8. **Review more strictly where the stakes are higher.** NCSC says to move toward manual control and review for authentication, authorization, sensitive personal data, secrets, safety-critical code, and code where a flaw has large consequences ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]). Tier your codebase by risk and sample automated approvals for human review ([[anthropic-securing-ai-native-sdlc]]).
9. **Add an AI reviewer as an extra layer, not as the gate.** Anthropic's Code Review does not approve or block a pull request by default ([[anthropic-code-review]]). OpenAI says Code Review is an additional reviewer, and that tests, branch protections, and required approvals remain the hard enforcement ([[openai-codex-code-review-rules]]).
10. **Check what can merge without a person.** With auto-merge or a merge queue and a policy that needs no person, a change can merge with no human ([[anthropic-code-review]]). Decide on purpose whether that is allowed for each path.
11. **Run a new AI reviewer in shadow mode first.** Post comments for human approval. Try to slip a malicious change past it. Log every approval and send agent actions to your SIEM ([[anthropic-securing-ai-native-sdlc]]).
12. **Require a proof for each AI finding.** Anthropic reports that the share of pull requests with substantive review comments rose from 16% to 54% after it required agents to write a proof that each finding is valid (`vendor-claim`) ([[anthropic-securing-ai-native-sdlc]]). Use an independent verifier in a fresh context whose job is to disprove the finding. Partner teams report that this roughly halved non-exploitable findings, and a confirming proof of concept brought false positives near zero (`vendor-claim`) ([[anthropic-llms-secure-source-code]]).
13. **Set severity thresholds per path.** OpenAI's defaults post High and Critical on automatic review and Medium and above on manual review. Lower the minimum for authentication, payments, cryptography, CI workflows, and infrastructure ([[openai-codex-security-review-sdlc]], [[openai-codex-security]]).
14. **Write short, scoped review rules in the repository.** Use `AGENTS.md`, `CLAUDE.md`, or `REVIEW.md`. Keep deterministic checks in tests and linters, and keep judgment calls in rules ([[openai-codex-code-review-rules]], [[anthropic-code-review]]).
15. **Keep the review rules out of the author's reach.** Claude Code Review reads `REVIEW.md` from the base or default branch, never from the pull request. Protect that branch with a ruleset ([[anthropic-code-review]]). Code owner approval of workflow files does not stop a mimic check. Require a workflow from a protected ref with an organization ruleset ([[openai-codex-security-github-action-readme]]).
16. **Add a merge-time freshness gate.** GitHub can reuse a passing head check after a base-only update, so a passing scan may not cover the merge diff ([[openai-codex-security-github-action-readme]]).
17. **Run AI review actions only on trusted pull requests.** Set "Require approval for all external contributors". Skip fork pull requests, pin the action to a full commit SHA, and do not use `pull_request_target` ([[anthropic-claude-code-security-review]], [[openai-codex-security-github-action-readme]], [[nist-sp-800-204d-strategies-integration-software-supply]]).
18. **Keep review artifacts short-lived.** Reports can hold source code and vulnerability details. Anyone with read access can download uploaded artifacts. The default retention in the Codex Security action is 7 days ([[openai-codex-security-github-action-readme]]).
19. **Enforce hard gates in CI or a hook, not only in the editor.** The Claude security-guidance plugin never blocks a write or commit ([[anthropic-catch-security-issues-as-claude-writes-code]]). A `PreToolUse` hook that exits with code 2 blocks. Exit code 1 does not ([[anthropic-hooks-reference]]).
20. **Validate AI patches with more than the original failure.** Build, reproduce, run regression tests, and let a fresh agent try to bypass the fix ([[anthropic-llms-secure-source-code]], [[anthropic-defending-code-reference-harness]]). GitHub's agentic autofix only reruns the original CodeQL analysis ([[github-agentic-autofix-code-scanning-alerts-public-preview]]). A person must own each patch ([[anthropic-llms-secure-source-code]]).
21. **Add tests that run.** Ask an LLM for mutants and tests that target a written security concern, and have a person review each test ([[engineering-llms-key-mutation-testing-better-compliance]], [[engineering-catching-bugs-before-they-land-jittesting-s]]).
22. **Send reports to maintainers only after a person has checked them.** Reproduce, deduplicate, and re-rate severity first ([[openai-patch-planet-daybreak-initiative-support-open-source]]).

## Evidence

- `community-guide`: the OWASP cheat sheet is a method guide with no outcome data ([[owasp-secure-code-review-cheat-sheet]]).
- `standard`: NIST SP 800-204D and the NCSC guidance set requirements and judgment. They report no measurements ([[nist-sp-800-204d-strategies-integration-software-supply]], [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]).
- `docs`: the Claude Code Review, Codex Security, ruleset, and hook pages state how the products behave. They give no false-positive rates ([[anthropic-code-review]], [[openai-codex-security]], [[github-rulesets]], [[anthropic-hooks-reference]]).
- `vendor-measured`: OpenAI's rule-guided review recovered 98% of required custom findings against 58.3% for a baseline, on its own suite of known violations ([[openai-codex-code-review-rules]]). Anthropic ran a 21-bug benchmark that found simple agentic code review beat fuzzing and symbolic execution in a blind setting, and the result depends on the model ([[anthropic-finding-logic-bugs-without-general-purpose-bug]]).
- `vendor-claim`: the 16% to 54% figure, the 90% and 40% threat-model figures, and Meta's 60% true-positive rate have no outside check ([[anthropic-securing-ai-native-sdlc]], [[anthropic-llms-secure-source-code]], [[engineering-catching-bugs-before-they-land-jittesting-s]]).
- `preprint`: PatchBench and "Trust but Verify" are single-team studies. The secret-review study measures the bots and reviewers that happened to be on those pull requests ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- No source here compares human-only review with AI-assisted review on the same code.

## Tools and standards

- [[github]], [[codeql]], [[claude-code]], [[claude-security]], [[codex]], [[codex-security]], [[dependabot]], [[openssf-scorecard]]
- [[owasp]], [[nist]], [[ncsc-uk]], [[openai]], [[anthropic]]
- Source pages: [[owasp-secure-code-review-cheat-sheet]], [[github-rulesets]], [[anthropic-code-review]], [[openai-codex-security-review-sdlc]].

## Related concepts

- [[static-analysis]], [[secure-coding]], [[threat-modeling]], [[ai-patching]]
- [[ai-vulnerability-discovery]], [[ai-generated-code-risks]], [[repository-access-control]]
- [[ci-cd-security]], [[agent-permissions-and-approvals]], [[coding-agent-security]]
- [[coordinated-vulnerability-disclosure]], [[fuzzing]]

## Contradictions / open questions

- **Should a person review all AI-written code?** An NCSC technical director wrote on 2026-03-24 that blanket human review of AI code is "creaking at the seams", and predicted unreviewed AI code in production within about 5 years ([[ncsc-vibe-check-ai-may-replace-saas]]). The NCSC guidance of 2026-06-18 says to move toward manual control and review for authentication, authorization, secrets, and other high-stakes code ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]). The first is a named-author opinion post. The second is government guidance.
- **Human check before AI reports reach maintainers.** Anthropic's OSS Scanner sends model-generated reports with no human review and sets no 90-day clock ([[anthropic-oss-scanner]]). OpenAI's Patch the Planet has a human review every finding first ([[openai-patch-planet-daybreak-initiative-support-open-source]]).
- **False-positive evidence.** Anthropic's action README claims "lower false positives" than SAST and gives no data ([[anthropic-claude-code-security-review]]). Its Code Review docs also give no rate ([[anthropic-code-review]]). Its 16% to 54% figure and OpenAI's 98% against 58.3% measure different things. Do not compare them.
- **Action defaults.** The security review action README names a default model that is likely a legacy model. Check the current model list before you rely on it ([[anthropic-claude-code-security-review]]).
- **Review versus running code.** Meta reports that generated tests that run catch bugs that review tools miss ([[engineering-catching-bugs-before-they-land-jittesting-s]]). The Anthropic Code Review docs say the review does not build or run the code ([[anthropic-code-review]]). The two are complementary designs, but no source tests them together.
- **Memorization.** PatchBench estimates that about 25% of agent patches look memorized. CyberGym-E2E reports no significant memorization (p > 0.1) ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]). The two use different tasks and tests, and the wiki does not resolve them.
- **Secret review.** The ruleset secret rule does not cover AI-detected secrets, and it is in preview ([[github-rulesets]]). Review comments caught few genuine secrets in the 2026-07-14 study ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- **Gap.** The wiki holds no source on review time budgets, reviewer fatigue, or how often small teams skip required review.

## Appears in

- [[anthropic-automate-security-reviews-claude-code]]
- [[anthropic-automated-security-reviews-claude-code]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[anthropic-claude-code-github-actions]]
- [[anthropic-claude-code-security-review]]
- [[anthropic-code-review]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]]
- [[anthropic-finding-logic-bugs-without-general-purpose-bug]]
- [[anthropic-hooks-reference]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]
- [[anthropic-oss-scanner]]
- [[anthropic-partnering-mozilla-firefox-security]]
- [[anthropic-scan-codebase-vulnerabilities]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-security-first-protecting-codebase]]
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- [[arxiv-do-users-write-more-insecure-code-ai]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]
- [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- [[aws-code-level-model-checking-software-development-workflow]]
- [[aws-formally-verified-cloud-scale-authorization]]
- [[chromium-chrome-security-2026-q3-update]]
- [[engineering-catching-bugs-before-they-land-jittesting-s]]
- [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]
- [[engineering-llms-key-mutation-testing-better-compliance]]
- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[github-agentic-autofix-code-scanning-alerts-public-preview]]
- [[github-ai-supported-vulnerability-triage-github-security-lab]]
- [[github-rulesets]]
- [[github-secure-use-reference]]
- [[github-security-validation-third-party-coding-agents]]
- [[google-agentic-hacks-real-proofs-inside-google-s]]
- [[google-rust-android-move-fast-fix-things]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-sp-800-204d-strategies-integration-software-supply]]
- [[openai-codex-code-review-rules]]
- [[openai-codex-security]]
- [[openai-codex-security-github-action-readme]]
- [[openai-codex-security-now-research-preview]]
- [[openai-codex-security-review-sdlc]]
- [[openai-daybreak-defense-factory]]
- [[openai-patch-planet-daybreak-initiative-support-open-source]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[slsa-specification-v1-2]]
