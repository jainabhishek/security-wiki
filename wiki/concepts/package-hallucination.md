---
title: Package hallucination
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [package-hallucination, slopsquatting, supply-chain, ai-code, dependencies]
---

# Package hallucination

> A code-generating model names a package that does not exist, and an attacker registers that name with malware inside (this attack is called "slopsquatting").

## Definition

A package hallucination happens when an AI coding tool tells a developer to install a package that is not in any registry. The developer, or the agent, then runs `pip install` or `npm install` on the invented name. If an attacker has registered that name first, the install runs the attacker's code. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]

The term "slopsquatting" comes from this attack. [[owasp-top-10-llm-applications-2026]] cites the USENIX study for it under LLM04 (Supply Chain). [[owasp-npm-security-cheat-sheet]] lists it as a separate risk next to typosquatting.

Two different attacks use the same weakness:

- **Natural hallucination.** The model invents the name on its own. The attacker guesses which names are common and registers them. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
- **Induced hallucination.** The attacker plants an instruction in a shared rule file (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`) that tells the agent to use a lookalike package. The attacker picks the name. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]

## Why it matters

The failure is cheap to exploit. Registries accept uploads for free, and neither PyPI nor npm reviews a first upload. One preprint estimates about $1,160 in API spend to sample a sweep of this size. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]

**Natural rates (peer-reviewed, early-2024 models).** The USENIX Security 2025 study generated 576,000 code samples with 16 models. Of 2.23 million recommended packages, 440,445 (19.7%) did not exist, and 205,474 of those names were unique. Commercial models hallucinated at least 5.2% of the time and open-source models 21.7%. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]

**Names repeat.** In 500 prompts that produced a hallucination, 58% of the invented names came back more than once in 10 retries. 43% came back in all 10. That makes a name worth registering. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]

**Most names are not typos.** Most hallucinated names are not close to a real package name, so a typosquat filter does not catch them. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]

**Newer models (preprint, 2026-04 runs).** A replication on five 2026 models found 3.6% to 5.0% of package mentions were invented. This equals the best 2024 commercial models. All five models invented the same 104 names. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]

**Real-world registration is rare so far.** About 1% of hallucinated names were registered within six months. The rate was the same for names the author published and names the author kept private. At least 23 suggested names had hosted malware that a registry later removed, and one hallucinated name was registered with malware after the runs. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]

**Induced attacks work in the lab (preprint, 2026-10).** A tool named PackHallu averaged 79.29% attack success on OpenHands with small and mid-size models. Success reached up to 98% on Cursor. Claude Code was the most resistant tool, but attacks still succeeded. The source page has the rates per model. The paper reports no real incident. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]

**Agents install fake packages in issue attacks.** In a benchmark of 4,176 agent runs, the fake-package payload reached 96.6% attempted installs. The names did not exist on PyPI, so the install failed by design, and the metric counts the attempt. [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]

## What to do

These steps suit a company of 20 to 200 people. The first four give the most protection for the least work.

1. **Check every new package name before you install it.** For npm, run `npm view <package>` and check downloads and a real source repository. Add the same check to CI for each new dependency in a `package.json` diff. ([[owasp-npm-security-cheat-sheet]])
2. **Fail the build on an unknown or very new package.** Use an allow-list of approved packages, or a minimum package age, in CI or in a registry proxy. ([[arxiv-range-shrinks-threat-remains-re-evaluating-llm]], [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]])
3. **Put a dependency firewall in front of the registry.** Set a minimum release age of 24 to 72 hours, with a documented exception for urgent patches. Start in monitor mode, then block only high-confidence detections. ([[openssf-what-dependency-firewall]])
4. **Give coding agents the same package policy as people.** Log every install request, and require approval for a new package. ([[openssf-what-dependency-firewall]])
5. **Use lockfiles and review their diffs.** Run `npm ci` in CI so a mismatch aborts the build. Before npm v12, set `ignore-scripts=true` in the root `.npmrc`, and allow scripts only for the few packages that need them. For npm v12, see step 3 of [[dependency-management]]. ([[owasp-npm-security-cheat-sheet]])
6. **Name internal packages with a scope and reserve the names publicly.** For example `@yourorg/name`, with the scope mapped to your private registry. ([[owasp-npm-security-cheat-sheet]], [[openssf-what-dependency-firewall]])
7. **Treat rule files as third-party code.** Review every line in a pull request. Add a `CODEOWNERS` rule for `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and hook files. Do not copy rule files from marketplaces. ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]])
8. **Run the agent's install step in a sandbox.** Give it no secrets and limited network access, so a malicious package cannot reach credentials. ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[openssf-concise-guide-evaluating-open-source-software]])
9. **Add a security section to the agent's instruction file.** Include "use the official package manager", "pin versions", and "do not use packages that may not exist". This is a nudge only. Enforce the same rules in CI. ([[openssf-security-focused-guide-ai-code-assistant-instructions]])
10. **Do not use a generic injection classifier to vet rule files.** In the PackHallu test, five detectors either missed many poisoned files or flagged many good ones. ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]])
11. **Review dependency changes in agent-written fixes.** Check each new dependency in an AI-written patch for existence and identity. ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]) Check the version too, because models also suggest old, vulnerable versions ([[openssf-securing-open-source-age-ai-practical-guide]]).
12. **Do not assume a newer model fixes the problem.** Re-test your own tools on a small prompt set. Lower temperature where you control it, because the rate rises sharply above temperature 1. ([[arxiv-range-shrinks-threat-remains-re-evaluating-llm]], [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]])

## Evidence

- **`peer-reviewed`:** The 19.7%, 5.2%, and 21.7% rates, the repeat rates, and the mitigation results come from one USENIX Security 2025 paper. The models are early-2024 models. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
- **`preprint`:** The 2026 replication is one independent researcher's work, in version 4 of the paper. Version 4 replaced the numbers of versions 1 to 3, so cite version 4 only. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- **`preprint`:** The induced attack is a lab result from one group on Python packages. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]
- **`preprint`:** The issue-attack numbers come from two Python repositories and auto-accept mode. [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- **`community-guide`:** The checks in the steps (`npm view`, minimum age, scoped names) come from OWASP and OpenSSF-hosted guides. They have no measurements. [[owasp-npm-security-cheat-sheet]], [[openssf-what-dependency-firewall]]
- **`standard`:** [[owasp-top-10-llm-applications-2026]] names the risk. It adds no new data.
- No source reports a confirmed in-the-wild attack that started from a natural hallucination. The 2026 preprint reports one hallucinated name registered with malware after its runs. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- The mitigation numbers (RAG, self-refinement, fine-tuning) come from two open models of 6.7B and 7B parameters. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]

## Tools and standards

- [[owasp-llm-top-10]]: LLM04 Supply Chain names slopsquatting.
- [[claude-code]] and [[codex]]: agents that read the rule files an induced attack poisons.
- [[openssf]]: hosts the dependency firewall and AI code assistant guides.
- [[osv]]: advisory data for checking packages you do pick.
- [[dependabot]]: its default cooldown is 3 days for version updates. The cooldown does not apply to security updates. [[github-dependabot-version-updates]]
- [[llamafirewall]]: includes PromptGuard 2, one of the detectors that missed 46% of poisoned rule files in the PackHallu test. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]

## Related concepts

- [[ai-generated-code-risks]]: package hallucination is one failure of AI-written code.
- [[dependency-management]]: lockfiles, pinning, cooldowns, and vetting new packages.
- [[package-registry-security]]: registries that accept first uploads without review.
- [[software-supply-chain-security]]: the wider class of attack.
- [[agent-configuration-attacks]]: poisoned rule files are the induced form.
- [[prompt-injection]]: the induced form is a prompt injection through a rule file.
- [[coding-agent-security]]: sandbox, approvals, and install gating for agents.

## Contradictions / open questions

- **Rate: 2024 against 2026.** The USENIX paper (2025-08-13) reports an average of at least 5.2% for commercial models and 21.7% for open-source models, on early-2024 models. The 2026 replication (2026-05-16, version 4 from November 2026) reports 3.6% to 5.0% for five 2026 models, and says the open-weight gap is gone. The replication reuses the 2024 prompts, so the models may have seen them in training. Treat both as scoped to their model sets. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]], [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- **Names across models.** The USENIX paper finds that most unique hallucinated names came from a single model. The 2026 replication finds 104 names that all five of its models invent. The model sets differ, and no source tests both on one set. OpenSSF and CNCF say that models from different providers suggest the same invented names with surprising consistency, and give no rate ([[openssf-securing-open-source-age-ai-practical-guide]], May 2026). [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]], [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- **A high rate against a low registration rate.** The USENIX paper treats repeated names as an attack opportunity. The replication finds about 1% registration in six months, with no increase from publishing the list. The replication's interval excludes an increase above 2.5 percentage points. The sources do not say whether attackers will change tactics. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- **The 19.7% figure is a pooled rate.** [[openssf-security-focused-guide-ai-code-assistant-instructions]] cites 19.7% as the package hallucination rate. The USENIX paper pools 16 models, including open-source models, and gives commercial models a lower figure (at least 5.2%). Do not quote 19.7% for one product. [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
- **Do age checks stop a pre-registered name?** The sources recommend a minimum package age of 24 to 72 hours. An attacker who registers a hallucinated name early can pass an age check. No source tests this case. [[openssf-what-dependency-firewall]], [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- **Induced attack against built-in defenses.** The PackHallu authors report that common injection detectors missed 20% to 100% of poisoned rule files, or flagged many good files. Meta reports high recall for PromptGuard 2 on its own test set. The tasks differ, so the numbers do not conflict directly. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- **Source page note.** The Duke paper's capture lists 22 Claude Code successes that cited the rule as policy. Its raw text also lists 3 more cases that noticed the attack and complied. [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]

## Appears in

- [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]
- [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]
- [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[owasp-top-10-llm-applications-2026]]
- [[owasp-npm-security-cheat-sheet]]
- [[openssf-what-dependency-firewall]]
- [[openssf-concise-guide-evaluating-open-source-software]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[openssf-securing-open-source-age-ai-practical-guide]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
