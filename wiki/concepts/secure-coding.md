---
title: Secure coding
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [secure-coding, owasp, asvs, cwe, ai-generated-code]
---

# Secure coding

> Secure coding is writing code with rules that stop the common weakness classes, such as injection, broken access control, and unsafe use of secrets, and checking those rules with tests and tools.

## Definition

Secure coding turns a short list of weakness classes into concrete rules for developers. Three public lists define the classes:

- **OWASP Top 10:2025** ranks ten risk categories from data on more than 2.8 million applications and a community survey. Each category groups several CWEs ([[owasp-top-10-2025]]). It is an awareness list, not a checklist.
- **OWASP ASVS 5.0.0** (published 2025-05-30) holds 345 testable requirements in 17 chapters. Level 1 has 70, Level 2 has 183, and Level 3 has 92 ([[owasp-application-security-verification-standard-5-0]]).
- **MITRE 2026 CWE Top 25** ranks weakness types by frequency, severity, and exploitation evidence. The page was updated 2026-12-15 ([[mitre-2026-cwe-top-25-most-dangerous-software]], [[mitre-2026-cwe-top-25-key-insights]]).

The three lists do not match. OWASP groups CWEs into risk categories. MITRE ranks single CWEs. Do not compare ranks across them ([[owasp-top-10-2025]], [[mitre-2026-cwe-top-25-key-insights]]).

Secure coding differs from [[secure-by-design]]. Secure coding asks each developer to apply a rule. Secure by design moves the rule into the framework so the developer cannot break it ([[google-secure-design-google]]).

## Why it matters

- Access control and injection hold the most volume. In the Top 10:2025, A01 Broken Access Control has 40 CWEs and 1,839,701 occurrences. A05 Injection has 62,445 CVEs ([[owasp-top-10-2025]]).
- The 2026 CWE Top 25 puts cross-site scripting first (score 44.24, 7,945 CVEs), OS command injection second (44.19, 16 in the KEV catalog), and SQL injection third (39.93) ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- Authentication and access control weaknesses rose. CWE-306 (missing authentication) went from rank 21 to 4, and CWE-284 went from 19 to 5 ([[mitre-2026-cwe-top-25-most-dangerous-software]]). MITRE now adds exploitation evidence to frequency and severity. The KEV count and the average EPSS score get equal weight with each other ([[mitre-2026-cwe-top-25-key-insights]]).
- Software supply chain failures became A03 in the Top 10:2025. They have only 6 CWEs and 11 CVEs but the highest average exploit score (8.17) ([[owasp-top-10-2025]]).
- AI assistants write much of the code. Anthropic reports that Claude writes about 80% of the code merged into its codebase (`vendor-claim`) ([[anthropic-securing-ai-native-sdlc]]). The studies below measure whether that code is safe.
- Old studies found a problem. A 2021 test of Copilot found 40.73% of 1,689 programs vulnerable across 89 scenarios (`peer-reviewed`) ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]). A 2022 user study of 47 people found that the assistant group wrote less secure code on four of five tasks and trusted its code more (`peer-reviewed`) ([[arxiv-do-users-write-more-insecure-code-ai]]).
- BaxBench ran real exploits against backends written by 11 models in 2024 and early 2025. No model produced more than 37% correct and secure code, and about half of the working programs were exploitable (`peer-reviewed`) ([[arxiv-baxbench-can-llms-generate-correct-secure-backends]]).
- A 2026 measurement of real repositories found a smaller gap. CodeQL alerts per thousand lines were 10.04 for AI-involved files and 13.56 for matched human files, but the result flipped by language (`preprint`) ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]).

## What to do

This checklist suits a software company of 20 to 200 people. It covers code you write by hand and code an AI writes.

1. **Choose ASVS 5.0 as your requirement list, at Level 1 first.** ASVS says an early-stage startup with limited sensitive data may focus on Level 1. Raise to Level 2 for sensitive data ([[owasp-application-security-verification-standard-5-0]]). Cite requirements as `v5.0.0-<chapter>.<section>.<requirement>`.
2. **Use parameterized queries for every database call.** ASVS 1.2.4 and 1.2.5 (Level 1) cover SQL and OS command injection. OWASP puts parameterized interfaces first and calls validation and escaping error-prone fallbacks ([[owasp-application-security-verification-standard-5-0]], [[owasp-top-10-2025]]).
3. **Deny by default and check access on the server.** Enforce checks only in trusted server-side code. Check record ownership. Put authorization at a trusted service layer (ASVS 8.3.1) and check objects (8.2.2) ([[owasp-top-10-2025]], [[owasp-application-security-verification-standard-5-0]]).
4. **Set the authentication basics.** Require MFA (Level 2, requirement 6.3.3). Allow no default accounts. Check passwords against a breached list. Do not force password rotation ([[owasp-application-security-verification-standard-5-0]], [[owasp-top-10-2025]]).
5. **Keep secrets out of code.** Use a secret manager (Level 2, 13.3.1) and scan every push. Use short-lived platform credentials in place of static keys ([[owasp-application-security-verification-standard-5-0]], [[owasp-top-10-2025]], [[cisa-product-security-bad-practices]]).
6. **Set fix deadlines for third-party components.** ASVS 15.1.1 asks for documented risk-based time frames, and 15.2.1 asks for no component beyond them. Keep a component inventory (15.1.2, Level 2) ([[owasp-application-security-verification-standard-5-0]]).
7. **Log security events and fail closed.** Log authentication, failed authorization, and control bypass attempts. Ship logs to a separate system. Return generic error messages. Use one central exception handler and roll back whole transactions on error ([[owasp-application-security-verification-standard-5-0]], [[owasp-top-10-2025]]).
8. **Use current cryptography.** Use TLS 1.2 or higher, Argon2, scrypt, yescrypt, or PBKDF2-HMAC-SHA-512 for passwords, and authenticated encryption. Avoid MD5, SHA1, and CBC. OWASP asks high-risk systems to be ready for post-quantum cryptography by the end of 2030 ([[owasp-top-10-2025]]). Session tokens need at least 128 bits of entropy ([[owasp-secure-code-review-cheat-sheet]]).
9. **Fix your CI workflows too.** Move every `${{ github.event.* }}` value in a `run:` step into an `env:` variable first. Set `persist-credentials: false` on `actions/checkout`. Give each workflow the least `permissions:` ([[github-keeping-github-actions-workflows-secure-part-2]], [[github-secure-use-reference]]).
10. **Turn rules into CI checks.** Enable CodeQL. Fail the build on string-built SQL and OS commands. Run secret scanning ([[cisa-product-security-bad-practices]], [[nist-guidelines-minimum-standards-developer-verification-software]]). Static analysis alone cannot find authentication, access control, or crypto-use problems, so keep human review ([[nist-guidelines-minimum-standards-developer-verification-software]]).
11. **Use memory-safe languages for new code that parses untrusted input.** The pages that hold the sources are [[memory-safety]] and [[secure-by-design]].
12. **Put your rules in the instruction files your AI assistants read.** Use `CLAUDE.md`, Copilot instructions, or Cursor rules. State rules such as parameterized queries only, authentication middleware on API endpoints, and no hardcoded secrets ([[anthropic-security-first-protecting-codebase]], [[openssf-security-focused-guide-ai-code-assistant-instructions]]). Copy only the lines that apply, because irrelevant lines can cause incorrect code ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).
13. **Do not rely on the instruction file as the control.** Enforce the rule in CI or a hook. The guides give no evidence that prose rules constrain an agent ([[anthropic-security-first-protecting-codebase]]). BaxBench found a generic security reminder helped reasoning models and not other models ([[arxiv-baxbench-can-llms-generate-correct-secure-backends]]).
14. **Scan AI-written code before it merges.** GitHub runs CodeQL, an advisory check of new dependencies, and secret scanning on code from third-party coding agents by default ([[github-security-validation-third-party-coding-agents]]). Meta's CodeShield runs static analysis on model output before it reaches a user or a build ([[meta-codeshield-purple-llama]]).
15. **Ask the AI to review its own work, then have a person review it.** The OpenSSF guide suggests two prompts: find problems in your previous answer, then improve it ([[openssf-security-focused-guide-ai-code-assistant-instructions]]). NCSC says to move toward manual control and review for authentication, authorization, sensitive personal data, and secrets ([[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]).
16. **Review hallucinated packages.** The OpenSSF guide quotes a 19.7% rate of proposed packages that did not exist ([[openssf-security-focused-guide-ai-code-assistant-instructions]]). See [[package-hallucination]].
17. **If you build MCP servers, follow the OWASP guide.** Bind local HTTP servers to `127.0.0.1`, validate `Origin`, forbid token passthrough, and keep tokens short-lived with narrow scopes ([[owasp-practical-guide-secure-mcp-server-development]]). Never let the LLM see a secret ([[owasp-practical-guide-secure-mcp-server-development]]).

## Evidence

- `standard`: the Top 10, ASVS, and CWE Top 25 are standards-body documents. The Top 10 and CWE lists come from data. ASVS requirements come from expert consensus. OWASP does not certify software against ASVS ([[owasp-application-security-verification-standard-5-0]]).
- `peer-reviewed`: the Copilot study (2021), the Stanford user study (2022), and BaxBench (2025) are dated and tested early models. They show a risk pattern, not current rates ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], [[arxiv-do-users-write-more-insecure-code-ai]], [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]).
- `preprint`: the 2026 repository measurement used self-admitted AI comments and CodeQL, so it covers only "likely AI-involved" code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]). The "Trust but Verify" study counted risky patterns ("smells") in 4,022 agent pull requests, not proven exploits ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- `community-guide`: the OpenSSF instruction guide says it rests on expert opinion. It gives no measurement of its sample instructions ([[openssf-security-focused-guide-ai-code-assistant-instructions]]).
- `docs` and `vendor-claim`: the Meta CodeShield README reports latency (about 99% of requests in 70 ms) and no accuracy figures ([[meta-codeshield-purple-llama]]).

## Tools and standards

- [[owasp-top-10]], [[owasp-asvs]], [[cwe-top-25]], [[owasp]], [[mitre]], [[openssf]]
- [[codeql]], [[github]], [[claude-code]], [[codex]], [[cyberseceval]], [[llamafirewall]]
- Source pages: [[owasp-secure-code-review-cheat-sheet]], [[mitre-capec-common-attack-pattern-enumeration-classification]].

## Related concepts

- [[secure-by-design]], [[static-analysis]], [[secure-code-review]], [[secure-development-lifecycle]]
- [[ai-generated-code-risks]], [[package-hallucination]], [[memory-safety]]
- [[secrets-management]], [[ci-cd-security]], [[mcp-security]], [[llm-application-security]]

## Contradictions / open questions

- **Is AI code less safe than human code?** The 2021 Copilot study found 40.73% of options vulnerable ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]). The 2026 repository study found fewer CodeQL alerts per thousand lines in AI-involved code overall (10.04 against 13.56) and a reversal by language: higher in C, lower in C++, Java, and Python ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], 2026-03-28). The designs differ: lab prompts against real repositories. The 2026 authors say their finding of small differences contrasts with several lab studies.
- **Who leaks secrets?** The 2026 repository study finds more hard-coded secrets in human code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]). The "Trust but Verify" study (2026-07-14) finds that humans, not agents, committed 50 of 74 genuine secret smells in agent pull requests ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]). These two agree. The second also says 81.1% of genuine secrets drew no review comment.
- **A claimed 2.7x rate is untested.** The Trust but Verify paper cites an estimate that AI code has about 2.7 times the vulnerability introduction rate. It does not test it ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]).
- **Top 10:2025 disagrees with itself.** The introduction gives A03 as 5 CWEs, A05 as 38, and A01 average incidence as 3.73%. The category pages give 6, 37, and 3.74%. The A03 text says 5.19 and its table says 5.72%. Use the category pages ([[owasp-top-10-2025]]).
- **ASVS counts.** The standard says 286 requirements in version 4.0.3 in one place and 278 in another ([[owasp-application-security-verification-standard-5-0]]).
- **CWE ranks changed because the data doubled.** The 2026 list uses 81,550 CVE Records against 39,080 in 2025. MITRE warns that year-to-year frequency changes are probably not informative. "Discouraged" CWE mappings rose from 5.42% to 19.36% ([[mitre-2026-cwe-top-25-key-insights]]).
- **CodeShield coverage.** The README says 7 languages and more than 50 CWEs. LlamaFirewall docs say 8 languages ([[meta-codeshield-purple-llama]]).
- **Gap.** The wiki holds no ASVS-to-CWE mapping, because ASVS 5.0 dropped it ([[owasp-application-security-verification-standard-5-0]]). It holds no controlled test of instruction files on current models.

## Appears in

- [[anthropic-claude-reduce-attack-surface-code]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-security-first-protecting-codebase]]
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- [[arxiv-do-users-write-more-insecure-code-ai]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- [[cisa-product-security-bad-practices]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]
- [[engineering-patch-me-if-you-can-ai-codemods]]
- [[engineering-protecting-user-data-through-source-code-analysis]]
- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[github-keeping-github-actions-workflows-secure-part-1]]
- [[github-keeping-github-actions-workflows-secure-part-2]]
- [[github-secure-use-reference]]
- [[github-security-validation-third-party-coding-agents]]
- [[google-agentic-hacks-real-proofs-inside-google-s]]
- [[google-bringing-rust-pixel-baseband]]
- [[google-secure-design-google]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[meta-codeshield-purple-llama]]
- [[mitre-2026-cwe-top-25-key-insights]]
- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[mitre-capec-common-attack-pattern-enumeration-classification]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[openai-security-privacy]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[owasp-application-security-verification-standard-5-0]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-top-10-2025]]
