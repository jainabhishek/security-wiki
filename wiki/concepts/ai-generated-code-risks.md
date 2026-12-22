---
title: AI-generated code risks
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-code, code-review, sast, supply-chain, vibe-coding]
---

# AI-generated code risks

> The security flaws that appear when a model or agent writes code, and the checks that catch them before the code ships.

## Definition

AI-generated code is code that a model writes in an editor, a chat, or an autonomous agent that opens pull requests. The risk has four parts:

- **Insecure output.** The model writes code with known weakness classes, such as injection, weak cryptography, or path traversal. [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- **Risky changes outside the application code.** Agents edit workflow files, Dockerfiles, and scripts, and these changes carry many supply chain smells. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- **Misplaced trust.** Developers accept output after the tests pass, and believe it is secure. [[arxiv-do-users-write-more-insecure-code-ai]]
- **Thin review.** Review catches few of the problems that reach a pull request. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]

Invented dependencies are a fifth part. They have their own page: [[package-hallucination]].

## Why it matters

**Old lab studies show high rates.** In 2021, researchers tested 89 scenarios on GitHub Copilot's technical preview. About 40% of 1,689 programs were vulnerable. [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]] In a 2022 user study with 47 participants, the assistant group wrote less secure code on four of five tasks, and more often believed it was secure. [[arxiv-do-users-write-more-insecure-code-ai]] Both studies use early models. They do not describe current tools.

**A 2025 benchmark still found about half of working code exploitable.** BaxBench has 392 backend tasks. The authors ran expert exploits against the generated servers. No flagship model passed more than 37% of tasks as "correct and secure". On average, exploits worked on about half of the correct programs. [[arxiv-baxbench-can-llms-generate-correct-secure-backends]] Results are worse in less popular frameworks. [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]

**Field data shows small differences from human code.** A 2026 preprint matched 19,816 AI-involved files against 15,424 human files in the same repositories. CodeQL alerts per thousand lines were 10.04 for AI code and 13.56 for human code. High-risk alerts were about equal (0.514 and 0.52). The result flips by language: AI code has a higher alert density in C. [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]] The dataset holds only code that developers labeled as AI-made. [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]

**Agent pull requests carry supply chain smells.** In 4,022 agent pull requests, 38.9% had at least one smell. Supply chain integrity issues made up 82.3% of the smells, and workflows and Dockerfiles held 87.6%. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]] Typical smells are mutable action tags and unpinned installs. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]

**Secrets in agent pull requests come mostly from humans.** Of 74 genuine leaked secrets, a human committed 50 (67.6%). A bot or reviewer commented on 14 (18.9%). [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]] The judge model in this study has recall 0.775, so the smell counts are lower bounds. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]

**Review capacity is a stated limit.** An NCSC blog post (2026-03-24) says the advice "all AI code must be reviewed by a human" is creaking and will not hold for firms that build aggressively. It says unreviewed AI code in production will be common within about 5 years. [[ncsc-vibe-check-ai-may-replace-saas]] The author gives no data. [[ncsc-vibe-check-ai-may-replace-saas]]

## What to do

These steps suit a company of 20 to 200 people.

1. **Review AI-written code as you review code from an unknown contributor.** Require human review by a named owner for authentication, authorisation, secrets handling, payment, and personal-data code, even when an agent wrote it. ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]], [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]])
2. **Make scanners required merge checks.** Run CodeQL or another SAST tool, dependency review, and secret scanning. Do not use the agent's own fix step as the gate. ([[github-security-validation-third-party-coding-agents]], [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]])
3. **Turn on secret scanning and push protection on every repository.** A push that holds a secret then fails before review. ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[github-push-protection]])
4. **Pin every GitHub Action to a full commit SHA and every container image to a digest.** Set the narrowest `permissions:` block in workflows that agents write. ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[openssf-security-focused-guide-ai-code-assistant-instructions]])
5. **Add `CODEOWNERS` for `.github/workflows/`, Dockerfiles, Terraform, and shell scripts.** These files hold most of the smells. ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[anthropic-catch-security-issues-as-claude-writes-code]])
6. **Write a short policy that sorts code into tiers.** For example: prototype, internal tool, customer-facing, authentication and secrets. Set the allowed AI autonomy for each tier. Label pull requests that an agent wrote. ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]])
7. **Do not merge on passing tests alone.** Add exploit-style tests (path traversal, injection, resource exhaustion) for endpoints that AI wrote. Run them in containers with no secrets. ([[arxiv-baxbench-can-llms-generate-correct-secure-backends]], [[arxiv-do-users-write-more-insecure-code-ai]])
8. **Use vetted libraries and internal wrappers for cryptography, signing, and path handling.** This leaves the assistant little room to pick weak primitives. ([[arxiv-do-users-write-more-insecure-code-ai]])
9. **Put security rules in the agent's instruction file, and enforce them in CI.** Use `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, or `.cursor/rules`. Keep the file under code review. Treat it as a nudge. ([[openssf-security-focused-guide-ai-code-assistant-instructions]])
10. **Enable a security review plugin for the whole team, and add a hard gate.** The Claude Code `security-guidance` plugin reviews edits and diffs, but it never blocks a write or a commit. For rules that must never fail, add a hook or a required CI check. ([[anthropic-catch-security-issues-as-claude-writes-code]])
11. **If your product returns model-written code to users, scan it before use.** Meta's CodeShield blocks or warns on insecure output. Measure its false positives on your own code first. ([[meta-codeshield-purple-llama]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]])
12. **Keep agent pull requests small, and plan follow-up review.** Flag rates rise with pull request size. AI-involved code needs more follow-up edits at 14, 30, and 90 days. ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]])
13. **Measure your own results.** Count agent-opened pull requests and findings each month. Re-test your assistant on a small scenario set, because the published rates are for older models. ([[github-security-validation-third-party-coding-agents]], [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]])
14. **Check new dependencies in AI-written code.** See [[package-hallucination]]. ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]])

## Evidence

- **`peer-reviewed`:** The Copilot study (IEEE S&P 2022), the user study (ACM CCS 2023), and BaxBench (ICML 2025). All three use models from 2021 to early 2025. [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], [[arxiv-do-users-write-more-insecure-code-ai]], [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- **`preprint`:** The two 2026 field measurements. Neither has peer review. The first finds AI code by self-admitted comments. The second uses an LLM judge with recall 0.775. [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- **`vendor-measured`:** Meta's LlamaFirewall paper reports CodeShield precision 96% and recall 79% on 50 labeled completions per language. [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- **`docs`:** The `security-guidance` plugin docs give limits (30 files per turn, 20 commit reviews per rolling hour) and no detection rates. [[anthropic-catch-security-issues-as-claude-writes-code]] GitHub's validation page gives no detection rates either. [[github-security-validation-third-party-coding-agents]]
- **`vendor-claim`:** GitHub reports that its validation "proactively prevented hundreds" of leaks and vulnerabilities since 2025-10-28, with no method. [[github-security-validation-third-party-coding-agents]]
- **`community-guide`:** The OpenSSF instruction-file guide rests on expert opinion and the literature. It reports no test of its own sample instructions. [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- **`standard`:** The NCSC vibe coding post gives no data of its own. [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]

## Tools and standards

- [[codeql]]: the scanner used in three of the studies above.
- [[claude-code]] and [[codex]]: agents that open pull requests.
- [[llamafirewall]] and [[cyberseceval]]: Meta's output scanner and benchmark for insecure code.
- [[github]]: runs CodeQL, advisory checks, and secret scanning on third-party agents' pull requests.
- [[owasp-llm-top-10]]: lists package hallucination under supply chain risk.
- [[cwe-top-25]]: the Copilot study built its scenarios from the 2021 edition.

## Related concepts

- [[package-hallucination]]: invented dependencies in AI output.
- [[secure-code-review]]: human and AI review gates for merges.
- [[static-analysis]]: the main automated check.
- [[secrets-management]]: hard-coded secrets in agent pull requests.
- [[ci-cd-security]]: workflow and image pinning.
- [[coding-agent-security]]: controls on the agent itself.
- [[secure-coding]]: the weakness classes that the models repeat.
- [[formal-verification]]: proof as a stronger check, with the limits below.

## Contradictions / open questions

- **Lab studies against field data.** The Copilot study (2021) found about 40% vulnerable programs. BaxBench (2025) found about half of correct programs exploitable. The 2026 field measurement found fewer CodeQL alerts per thousand lines in AI code (10.04) than in human code (13.56). The field authors say their finding contrasts with several lab studies. The methods differ: prompts built to tempt a flaw, exploit tests, and alerts on real repositories. No source reconciles them. [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], [[arxiv-baxbench-can-llms-generate-correct-secure-backends]], [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- **Who leaks secrets.** The agent pull request study (2026-07-14) finds that humans commit 67.6% of genuine secrets in agent pull requests. The field measurement (2026-03-28) finds that human code has more hard-coded secrets than AI-involved code. The datasets differ. Both say not to blame the agent alone, and both say to keep secret scanning on. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- **Unchecked multiplier.** The agent pull request paper cites estimates that AI code has about 2.7 times the vulnerability introduction rate of human code, and does not test it. The Lean essay cites a Veracode report that nearly half of AI code fails basic security tests. This wiki checked neither figure. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], [[lean-when-ai-writes-world-s-software-who]]
- **How much code AI writes.** An essay (2026-02-28) says Google and Microsoft report 25% to 30% of new code is AI-generated. A company blog post (2026-10-29) says 75% of Google's new code is AI-generated. Both quote other sources. The dates differ, and no source reconciles the numbers. [[lean-when-ai-writes-world-s-software-who]], [[andtruth-blog-ground-truth-what-program-verification]]
- **Does a security reminder help?** BaxBench finds that a generic "follow security best practices" reminder helps reasoning models and does not help other models, and that an oracle reminder naming the flaws helps most. The OpenSSF guide recommends instruction-file rules and reports no test. [[arxiv-baxbench-can-llms-generate-correct-secure-backends]], [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- **Human review: two NCSC positions.** The 2026-03-24 post, by a named author, doubts that blanket human review will last. The 2026-06-18 post says to move toward manual control and review for authentication, secrets, and safety-critical code. The first is an opinion piece. These are compatible only if review is risk-tiered. [[ncsc-vibe-check-ai-may-replace-saas]], [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- **Review catches little, but a bot is not a gate.** In the agent pull request data, 81.1% of genuine secrets drew no comment. The sources do not say whether required scanners would have caught them. [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- **CodeShield coverage.** The Purple Llama page says 7 languages. The LlamaFirewall docs say 8. The paper itself says 8 in one section and 7 in another. Meta's latency figures also differ by page: "70 ms" and "under 100 ms". [[meta-codeshield-purple-llama]], [[meta-llama-llamafirewall-documentation]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- **Proof as the answer to unreviewable code.** Two vendor essays argue that machine-checked proof beats tests and review for AI code. Both are `vendor-claim`. A proof covers only its specification. The 2026 Lean kernel bug shows that the checker is also software: the advisory (2026-08-02) says a forged proof passed the independent checker nanoda, and the Lean team's account (2026-08-01) says only a week-old nanoda accepted it, because of a separate nanoda bug. Any "verified" claim needs the tool and version, the property, the code covered, and the assumptions. [[lean-when-ai-writes-world-s-software-who]], [[andtruth-blog-ground-truth-what-program-verification]], [[oss-security-lean-4-kernel-soundness-bug]], [[lean-postmortem-kernel-soundness-bug-14576]]
- **Gap.** No source measures current agents (late 2026) on a lab benchmark like BaxBench. The 2026 data cover field code or pull requests, not controlled tasks.

## Appears in

- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-do-users-write-more-insecure-code-ai]]
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[github-security-validation-third-party-coding-agents]]
- [[meta-codeshield-purple-llama]]
- [[meta-llama-cyberseceval-4]]
- [[meta-llama-llamafirewall-documentation]]
- [[meta-purple-llama-repository]]
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[owasp-samm]]
- [[openssf-securing-open-source-age-ai-practical-guide]]
- [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
- [[lean-when-ai-writes-world-s-software-who]]
- [[andtruth-blog-ground-truth-what-program-verification]]
