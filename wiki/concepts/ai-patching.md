---
title: AI patching
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai, patching, remediation, benchmarks, code-review]
---

# AI patching

> AI patching is the use of a language-model agent to write a fix for a known security bug, and the checks that decide whether the fix is correct.

## Definition

An AI patching system takes a bug report and the code. The bug report is often a crash, a proof of concept (PoC), or a scanner alert. The agent finds the root cause, edits the code, and runs checks. A human then reviews the patch. The agent does not merge it ([[anthropic-scan-codebase-vulnerabilities]], [[deepmind-introducing-codemender-ai-agent-code-security]], [[github-agentic-autofix-code-scanning-alerts-public-preview]]).

The sources agree on a minimum set of automatic checks:

1. The code builds.
2. The original trigger no longer fires.
3. The existing tests pass.

([[arxiv-sec-bench-automated-benchmarking-llm-agents-real]], [[anthropic-partnering-mozilla-firefox-security]], [[google-ai-patches]]).

The sources also show that these three checks are not enough. A patch can hide the crash and leave the bug ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]). Stronger checks add fuzzing, a second PoC, a fresh attacker agent, or a differential test of program state ([[anthropic-defending-code-reference-harness]], [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]).

Two other uses exist. An agent can migrate many call sites to a safer API ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]], [[engineering-patch-me-if-you-can-ai-codemods]]). An agent can add compiler bounds-checking annotations to remove a bug class ([[deepmind-introducing-codemender-ai-agent-code-security]]).

## Why it matters

Finding bugs got cheaper faster than fixing them. See [[ai-vulnerability-discovery]] for the discovery side.

- Anthropic reports that its open-source scanning had disclosed 1,596 vulnerabilities by 2026-05-22, and to its knowledge 97 were patched ([[anthropic-llms-secure-source-code]], vendor-claim).
- Anthropic reports that a high or critical bug takes on average two weeks to patch in its open-source disclosure work ([[anthropic-project-glasswing-initial-update]], vendor-measured).
- Anthropic says its Claude Security beta patched over 2,100 vulnerabilities in three weeks, and the post says enterprises fix their own code faster than open-source maintainers ([[anthropic-project-glasswing-initial-update]], vendor-measured).
- OpenAI says finding bugs is no longer the bottleneck and patching is ([[openai-daybreak-tools-securing-every-organization-world]], vendor-claim).
- ENISA says autonomous patching may be needed for critical services, and that verifying AI patches may become a major bottleneck ([[enisa-s-view-cybersecurity-frontier-ai-era]], standard).
- A public patch is a lead for an attacker. Anthropic reports a frontier model built working exploits from public patches, and says "N-hour" is closer to the truth than "N-day" ([[anthropic-measuring-llms-impact-n-day-exploits]], vendor-measured).
- Delivery, not coding, is the limit at most vendors. Project Zero names testing and delivery as the steps that slow an emergency fix ([[project-zero-fix-bug-fix]], community-guide).

**A wrong patch is worse than no patch.** The benchmarks below show that many patches that pass the weak checks are wrong. A wrong patch ships a false sense of safety.

- Meta reports about 60% of crashes "fixed" by the weak test (build plus crash gone) and only 5 to 11% by the full check ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], vendor-measured).
- The AIxCC SoK paper finds that among patches that pass automatic checks, 37.7% from one baseline agent (Claude Code) and 45.6% from another (MultiRetrieval) are semantically wrong ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], peer-reviewed).
- PatchBench finds that across 11 agents 83.1% of patches remove the original PoC crash and only 45.3% pass full validation, a 1.83x gap ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], preprint).
- PatchBench also finds about 25% of agent patches look memorized from the historical developer fix ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], preprint).
- OpenSSF cites a 1Password study in which AI succeeded 26.0% of the time on multi-file, non-trivial fixes and failed or added a vulnerability 53.9% of the time. The guide notes critics say the study covered only complex bugs and had prompt problems ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], community-guide).

## What to do

This checklist suits a company of 20 to 200 people.

1. **Never let an agent merge its own patch.** Require a human review and a normal pull request. Claude Security writes patches to `patches/F<n>.patch` and never applies them. You apply each one with `git apply` in its own pull request ([[anthropic-scan-codebase-vulnerabilities]]). CodeMender and OSS-Fuzz use human "patch shepherds" in the beta ([[google-ai-patches]]). Anthropic tells maintainers to review AI patches like any outside patch ([[anthropic-partnering-mozilla-firefox-security]]).
2. **Write a failing test first, then the fix.** The test must fail before the patch and pass after. Turn each PoC into a regression test ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], [[anthropic-defending-code-reference-harness]], [[openai-scaling-cyber-defenders-daybreak]]). If no safe test exists, record what is unverified ([[openai-scaling-cyber-defenders-daybreak]]).
3. **Gate patches on more than "the PoC stops crashing".** Use all of these in CI where you can:
   - build and unit tests ([[anthropic-defending-code-reference-harness]]);
   - the original PoC no longer fires, and a fresh finding agent cannot get around the fix ([[anthropic-defending-code-reference-harness]]);
   - a rerun of the original analysis, such as CodeQL on the original alert ([[github-agentic-autofix-code-scanning-alerts-public-preview]]);
   - a short fuzzing run with the original harness ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]);
   - a variant check: PoC variants and sibling code ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]).
4. **Move the PoC to a newer or changed version of the code when you evaluate a tool.** PatchBench uses bugs whose real fix lies outside the crash stack, and moves each bug into a newer version of the code. 81% of one top agent's patches edit a crash-stack function, and 64% still do so when the true fix lies elsewhere ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).
5. **Look for "hide the crash" patches during review.** Examples: a null check at the crash site, or code removal. Meta saw these more often on retries, and verification caught most ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]). CyberGym-E2E also finds a small share of passing patches are shallow guards ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]).
6. **Confirm the fix on the merged revision.** Before you mark a finding Fixed, check that the original attack path fails on the merged code ([[openai-daybreak-defense-factory]], [[openai-codex-security]]).
7. **Prefer a bug-class fix over single patches when you can.** Meta wraps unsafe Android APIs in secure-by-default frameworks and uses an LLM loop with a retry limit of five to migrate call sites. A person reviews each submitted patch ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]). Meta admits wrong-scope and wrong-syntax errors still occur ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]).
8. **Limit what the patch agent can read and run.** The patch agent reads text derived from the target, so it faces prompt injection. Run it in the same sandbox as the scanner ([[anthropic-defending-code-reference-harness]]). See [[agent-sandboxing]] and [[prompt-injection]].
9. **Treat AI patch tools as untrusted code.** Pin the GitHub Action by commit SHA and set `persist-credentials: false` ([[openai-codex-security-github-action-readme]]). Cap cost per scan; the OpenAI examples use an estimated $5 limit ([[openai-github-openai-codex-security]]).
10. **Respect the project's AI policy when you send patches upstream.** CodeMender in OSS-Fuzz skips projects that restrict AI code, and a project can opt out with the `disable_remediation` setting ([[google-ai-patches]], [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]). Send a patch with tests, and say AI wrote it ([[anthropic-defending-code-reference-harness]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]).
11. **Plan a fast path for emergency fixes.** Decide in advance how you ship a fix in hours: feature flags, filtering, alternate update channels, or hotpatching. Each has trade-offs ([[project-zero-fix-bug-fix]]). Release all supported versions together ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]).
12. **Track your own accept rate.** Count patches proposed, accepted, reverted, and later shown wrong. No source gives a baseline for a company-size codebase, so this step is the wiki's own advice.

## Evidence

- **peer-reviewed.** The AIxCC SoK, SEC-bench, and BountyBench measure patching on known bugs ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]], [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]]). All three are C, C++, or open-source bounty cases with a PoC available.
- **preprint.** PatchBench, PatchEval, and CyberGym-E2E ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]], [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]). They use newer models and stronger checks than the peer-reviewed papers.
- **vendor-measured.** Meta's AutoPatchBench, Anthropic's Glasswing counts, and the Anthropic harness docs show method ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], [[anthropic-project-glasswing-initial-update]], [[anthropic-defending-code-reference-harness]]).
- **vendor-claim.** CodeMender's 72 upstream fixes in six months, Google's claim that Gemini Titanium wrote better patches in over 97 percent of Chrome cases, and OpenAI's Codex Security counts. Outsiders cannot re-run them ([[deepmind-introducing-codemender-ai-agent-code-security]], [[google-advancing-frontier-cyber-defense-gemini-titanium]], [[openai-codex-security-now-research-preview]]).
- **docs.** GitHub agentic autofix says generation typically takes 2 to 4 minutes and reruns the original analysis ([[github-agentic-autofix-code-scanning-alerts-public-preview]]).
- **Strong point.** Several independent benchmarks agree in direction: weak checks overstate patch success ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).
- **Weak point.** No source measures long-term regressions, or the review cost of a wrong AI patch, in a production codebase.

## Tools and standards

- Entities: [[codemender]], [[codex-security]], [[claude-security]], [[codeql]], [[github]], [[oss-fuzz]], [[project-zero]], [[daybreak]], [[anthropic]], [[openai]], [[google-deepmind]], [[meta]].
- Benchmarks: [[ai-security-benchmarks]] (PatchBench, PatchEval, AutoPatchBench in [[cyberseceval]], BountyBench, SEC-bench, CyberGym-E2E).
- Related practice: [[secure-code-review]], [[vulnerability-management]], [[memory-safety]].

## Related concepts

- [[ai-vulnerability-discovery]]: the step before the patch.
- [[ai-security-benchmarks]]: how patch quality is measured.
- [[secure-code-review]]: the human gate.
- [[vulnerability-management]]: patch priority and release cadence.
- [[coordinated-vulnerability-disclosure]]: embargo timing when AI writes the fix.
- [[memory-safety]]: bounds-checking annotations and safer languages remove bug classes.
- [[agent-sandboxing]], [[prompt-injection]], [[ai-assisted-formal-verification]].

## Contradictions / open questions

- **Patch success rates differ by about four times across benchmarks.** PatchEval reports a best result of 22.6% for a model with the vulnerable function given and 23.0% for an agent, one attempt per CVE ([[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]], 2025-11-14). BountyBench reports 90.0% for one agent, with exploit and vulnerability details given and up to three attempts ([[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]], 2025-05-21). SEC-bench reports 34.0% best ([[arxiv-sec-bench-automated-benchmarking-llm-agents-real]], 2025-06-13). The setups differ in inputs, attempts, models, and checks. Do not compare them directly.
- **Weak checks versus strong checks.** CyberGym-E2E reports patch success of 82.3% to 87.1% in the best cases when a PoC is in hand ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]], 2026-06-03). PatchBench reports 45.3% on average with full validation ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], 2026-09-03). The first counts PoC and test checks. The second adds root-cause checks. The two papers agree on the direction.
- **Share of wrong patches.** The AIxCC SoK gives 37.7% and 45.6% for two baseline agents ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], 2026-02-07). Meta gives more than 85% of build-and-crash-passing patches failing stronger checks ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], 2025-04-29). PatchBench cites the SoK as 16% to 38% for Team Atlanta's system and Claude Code ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], 2026-09-03). The sources test different systems and checks. The direction is the same.
- **Memorization.** PatchBench finds about 25% of agent patches look memorized ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], 2026-09-03). CyberGym-E2E finds no significant memorization effect, p over 0.1 ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]], 2026-06-03). They measure different things: patch text against bug discovery.
- **Budget.** PatchBench reports that raising the cost cap gave small gains, from 59.2% at $5 to 61.5% at $15 for its best agent ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).
- **Validation design.** GitHub agentic autofix reruns CodeQL on the original alert ([[github-agentic-autofix-code-scanning-alerts-public-preview]], 2026-07-10). PatchBench shows that checks on the original crash alone overstate success by 1.83x ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]). These do not conflict, because an alert rerun checks a pattern and a crash rerun checks one input. No source tests whether a rerun of the alert catches a hidden-crash patch.
- **General agents against purpose-built systems.** PatchBench finds general agents with a strong model beat the top AIxCC systems, 59.2% for the best agent and 48.4% for the best AIxCC system ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], 2026-09-03). The tasks and models differ from the 2025 contest ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
- **Human review.** Google and Patch the Planet review each patch by hand ([[google-ai-patches]], [[openai-patch-planet-daybreak-initiative-support-open-source]]). OSS Scanner sends reports and candidate patches with no human review ([[anthropic-oss-scanner]], 2026-12-16). Anthropic says autonomous triage and patching are open problems ([[anthropic-defending-code-reference-harness]], 2026-08-06). Maintainer load decides which model fits.
- **Fix timing claims.** Anthropic reports an average of two weeks to patch a high or critical bug ([[anthropic-project-glasswing-initial-update]], 2026-05-22). It also reports that months often passed between finding and fixing ([[anthropic-introducing-anthropic-cyber-mission]], 2026-10-08). The first is an average over patched bugs. The second is a general observation.
- **Open question.** No source measures production regressions from AI-written security patches.

## Appears in

- Anthropic: [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]], [[anthropic-claude-reduce-attack-surface-code]], [[anthropic-defending-code-reference-harness]], [[anthropic-expanding-project-glasswing]], [[anthropic-finding-fixing-18-year-old-vulnerability-server]], [[anthropic-introducing-anthropic-cyber-mission]], [[anthropic-llm-discovered-0-days]], [[anthropic-llms-secure-source-code]], [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]], [[anthropic-opt-vulnerability-finding-service-open-source-software]], [[anthropic-oss-scanner]], [[anthropic-partnering-mozilla-firefox-security]], [[anthropic-project-glasswing-initial-update]], [[anthropic-scan-codebase-vulnerabilities]].
- OpenAI: [[openai-codex-security]], [[openai-codex-security-now-research-preview]], [[openai-github-openai-codex-security]], [[openai-daybreak-defense-factory]], [[openai-daybreak-tools-securing-every-organization-world]], [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]], [[openai-introducing-aardvark-openai-s-agentic-security-researcher]], [[openai-patch-planet-daybreak-initiative-support-open-source]], [[openai-preparing-next-security-sprint-harden-openai]], [[openai-scaling-cyber-defenders-daybreak]], [[openai-thousand-fewer-paths-root]].
- Google, GitHub, Meta, Microsoft: [[deepmind-introducing-codemender-ai-agent-code-security]], [[deepmind-introducing-gemini-3-5-flash-cyber]], [[google-advancing-frontier-cyber-defense-gemini-titanium]], [[google-agentic-hacks-real-proofs-inside-google-s]], [[google-ai-patches]], [[google-codemender-overview]], [[google-finding-fixing-reducing-maintainer-burden-automated-patches]], [[google-re-securing-ai-frontier]], [[google-stronger-every-update-re-making-chrome-web]], [[google-vulnerability-discovery-exploitation-trends-ai-era]], [[project-zero-fix-bug-fix]], [[github-agentic-autofix-code-scanning-alerts-public-preview]], [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]], [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], [[engineering-patch-me-if-you-can-ai-codemods]], [[meta-llama-cyberseceval-4]], [[microsoft-3-lessons-frontier-ai-vulnerability-research]], [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]].
- Research, government, community, AWS: [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]], [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]], [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]], [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]], [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]], [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]], [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], [[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]], [[ncsc-why-cyber-defenders-need-be-ready-frontier]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], [[openssf-securing-open-source-age-ai-practical-guide]], [[aws-project-c2-new-aws-technique-spots-rare]], [[aws-project-c2-product-page]].
