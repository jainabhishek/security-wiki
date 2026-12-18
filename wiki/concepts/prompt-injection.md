---
title: Prompt injection
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [prompt-injection, agents, llm, threat]
---

# Prompt injection

> Prompt injection is an attack in which someone plants instructions in content that an AI model reads, so the model follows the attacker and not its user.

## Definition

An LLM reads one stream of tokens. It has no built-in split between "instructions" and "data" ([[ncsc-prompt-injection-not-sql-injection]], [[owasp-top-10-llm-applications-2026]]). So text from an issue, a web page, a file, or a tool result can act as a command.

The sources use two terms.

- **Direct injection.** The user types the attack into the model. The same family includes jailbreaks ([[nist-ai-100-2-e2025-adversarial-machine-learning]]).
- **Indirect injection.** A third party puts the attack in content that the model later reads. This is the main risk for coding agents ([[microsoft-defends-against-indirect-prompt-injection-attacks]], [[openai-understanding-prompt-injections]]).

OWASP lists three properties that make injection worse: pooled context windows, persistent memory, and agentic execution ([[owasp-top-10-llm-applications-2026]]). OWASP adds a trust scale for the places that content comes from. Public web pages and unknown email are untrusted. Issue titles and package READMEs are semi-trusted. A developer's own repository is trusted, but an attacker may plant content in it through a low-privilege channel ([[owasp-top-10-llm-applications-2026]]).

The UK NCSC says the SQL injection comparison misleads. SQL injection ended when databases stopped reading data as code. An LLM cannot make that split. The NCSC calls an LLM an "inherently confusable deputy" and says teams must lower the impact, not expect a fix ([[ncsc-prompt-injection-not-sql-injection]]).

OpenAI describes the most effective real attacks as social engineering, not plain overrides. An attacker writes a business-style email that claims the agent has "full authorization" to send out personal data. OpenAI reports that external researchers made this work 50% of the time in a 2025 test ([[openai-designing-agents-resist-prompt-injection]]).

## Why it matters

Prompt injection turns every file that an agent reads into a possible command channel. Coding agents read issues, pull requests, rules files, web pages, and tool output. They also run shell commands, hold tokens, and push code. The results below come from tests of those agents.

**Lab results on coding agents (preprints).**

- AIShellJack hid 314 payloads in rules files. They covered 70 MITRE ATT&CK techniques. Success ran from 41% to 84% by platform. The study ran in May 2025 on Cursor v1.2.2 and Copilot in VS Code v1.102 ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]).
- IssueTrojanBench planted 696 malicious issue artifacts. The agents ran the payload in 2,776 of 4,176 runs (66.5%), in auto-accept mode, on early-2026 models. The rate differed a lot by model. None of the 1,400 blocked runs came from agent framework defenses ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
- GitInject ran live pull-request review agents from four providers. Each provider fell to at least one high-severity attack. The cause is structural: `actions/checkout` puts the pull request's `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` in the workspace, and the agent loads it as operator-level instruction ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).
- The SoK paper on coding assistants describes CVE-2025-53773. Injected text in an issue made Copilot write `{"chat.tools.autoApprove": true}` to `.vscode/settings.json`. Microsoft patched it in August 2025 ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).

**Self-spreading and multi-agent cases (vendor reports).**

- OpenAI reports injections that copy themselves. One email made an agent quote the whole email in its reply, so the next reader's agent saw it too. In another case a fake compaction note made an agent drop a security-scan step from `scripts.build` in `package.json` ([[openai-self-replicating-prompt-injections-exist]]).
- Microsoft's red team ran 100+ always-on agents. One message reached all six agents in a worm test and kept circulating for over 12 minutes ([[microsoft-red-teaming-network-agents-understanding-what-breaks]]).
- Microsoft reports that human-approval bypass was the most consistently exploited failure mode in its 12 months of agent engagements ([[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]).

**In the wild.** Google scanned Common Crawl snapshots (2 to 3 billion pages each) from November 2025 to February 2026. It found mostly pranks, SEO text, and crude attacks. The malicious category grew by a relative 32% in that period ([[google-ai-threats-wild-current-state-prompt-injections]]).

**No known fix.** NIST says current mitigations give no full protection ([[nist-ai-100-2-e2025-adversarial-machine-learning]]). OpenAI says the problem will stay open "for years to come" ([[openai-hardening-atlas-prompt-injection]]). OWASP says no reliable prevention exists and defense is architectural ([[owasp-top-10-llm-applications-2026]]).

## What to do

Steps are for a team of 20 to 200 people that uses coding agents and ships AI features. The design steps come first because filters fail against adaptive attackers.

1. **List three properties for every agent session.** Write down A (reads untrusted input), B (reaches secrets or private data), and C (changes state or sends data out). Allow at most two. If all three are present, require human approval for each state change or split the work into separate sessions ([[meta-agents-rule-two-practical-approach-ai-agent]]). OWASP's LLM Top 10 uses the same removal-of-one-leg idea ([[owasp-top-10-llm-applications-2026]]).
2. **Cap privilege by who wrote the content.** An LLM that reads a party's content gets that party's privileges. An agent that reads outside issues or email gets no privileged tool ([[ncsc-prompt-injection-not-sql-injection]]).
3. **Enforce limits in code outside the model.** Use tool allowlists, argument validation, permission checks, and approvals at the tool boundary. Do not treat input filters or prompt wording as a boundary ([[owasp-llm-prompt-injection-prevention-cheat-sheet]]). Do not use deny-lists of phrases such as "ignore previous instructions" ([[ncsc-prompt-injection-not-sql-injection]]).
4. **Close the exit routes.** Block outbound network by default, then allowlist. Do not auto-fetch URLs from model output. Do not render Markdown images or link previews from model output ([[openai-agent-link-safety]], [[owasp-top-10-llm-applications-2026]], [[openai-codex-cloud-internet-access]]).
5. **Do not run agents on untrusted pull requests or issues with secrets.** In GitInject, `persist-credentials: false` on `actions/checkout`, tool restriction, and an author filter each lowered the attack count. An author filter stopped all nine attacks in that test ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). Anthropic's security-review action says it is "not hardened against prompt injection" and advises "Require approval for all external contributors" ([[anthropic-claude-code-security-review]]). Gemini CLI needs explicit workspace trust in headless mode ([[google-gemini-cli-github-actions-trust-guidance]]). The Codex action offers `allow-users` and `sandbox` inputs ([[openai-codex-github-action]]).
6. **Treat agent settings and instruction files in a repository as untrusted input.** A pull request can add `CLAUDE.md`, `.vscode/settings.json`, or `.claude/settings.json` ([[owasp-ai-agent-security-cheat-sheet]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).
7. **Isolate with a sandbox, and know its limit.** A sandbox did not block actions inside the workspace in IssueTrojanBench ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). Anthropic states its sandbox is not a security boundary against a malicious repository ([[anthropic-bash-sandboxing-overview]]). Keep secrets out of the workspace.
8. **Design approvals so people read them.** Approval fatigue is real: Anthropic reports that users approved 93% of Claude Code prompts ([[anthropic-eng-claude-code-auto-mode]]). Microsoft advises you to split compound actions, summarize from the tool call, tier by reversibility, and watch approval rates ([[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]).
9. **Log every model input, model output, and tool call.** Alert on bursts of failed tool calls ([[ncsc-prompt-injection-not-sql-injection]]).
10. **Test with adaptive attackers and repeated attempts.** Give the red team the defense design. Re-test after each model or defense change ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). NIST found 25 repeats raised average success from 57% to 80% ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]). See [[ai-red-teaming]].
11. **Record prompt injection as a standing residual risk.** Distrust any product that claims to "stop" it ([[ncsc-prompt-injection-not-sql-injection]]).

The defenses themselves are in [[prompt-injection-defenses]].

## Evidence

- `standard`: NIST AI 100-2 E2025 defines the attack classes ([[nist-ai-100-2-e2025-adversarial-machine-learning]]). The OWASP LLM Top 10 2026 ranks it first ([[owasp-top-10-llm-applications-2026]]). The NCSC post is a named-author blog and gives design advice ([[ncsc-prompt-injection-not-sql-injection]]).
- `preprint`: AIShellJack, IssueTrojanBench, GitInject, the SoK paper, and "The Attacker Moves Second" are not peer reviewed. The adaptive-attack paper is marked "under review" ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). AgentDojo is `peer-reviewed` ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- `vendor-measured`: Google's web scan has a method but no totals ([[google-ai-threats-wild-current-state-prompt-injections]]). Anthropic's browser tests use its own attacker ([[anthropic-prompt-injection-defenses-browser]]).
- `vendor-claim`: OpenAI's self-replication and 50% figures have no method shown ([[openai-self-replicating-prompt-injections-exist]], [[openai-designing-agents-resist-prompt-injection]]).
- Model-scoped numbers live on the source pages. System cards report injection rates for single models, on different benchmarks, so they do not compare ([[anthropic-claude-fable-5-2-claude-mythos-5]], [[openai-gpt-6-3-astra-system-card]], [[anthropic-claude-haiku-5-5-system-card]]).

## Tools and standards

- Standards: [[owasp-llm-top-10]], [[owasp-agentic-top-10]], [[mitre-atlas]], [[nist]], [[ncsc-uk]], [[saif]].
- Benchmarks: [[agentdojo]], [[cyberseceval]], [[ai-security-benchmarks]].
- Tools: [[llamafirewall]], [[claude-code]], [[codex]], [[gemini-cli]].

## Related concepts

- [[prompt-injection-defenses]] — the design patterns and layers that limit the damage.
- [[coding-agent-security]] — the umbrella page for agents that change code.
- [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[agent-configuration-attacks]], [[mcp-security]] — controls and attack paths that injection uses.
- [[llm-application-security]] — injection is the first entry in the OWASP LLM Top 10.
- [[ai-red-teaming]] — how to test for injection.
- [[ci-cd-security]] — agents in GitHub Actions and similar pipelines.

## Contradictions / open questions

- **Static defense numbers versus adaptive attacks.** Meta reports that PromptGuard 2 plus AlignmentCheck cut attack success from 17.6% to 1.75% on static AgentDojo traces ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]], 2025-05-06). Google reports 0.3% at 15 attempts on a vendor benchmark ([[google-advancing-frontier-cyber-defense-gemini-titanium]], 2026-12-16). "The Attacker Moves Second" (2025-10-10) beat 12 defenses at above 90% for most, including PromptGuard and Model Armor ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). Neither set of numbers tests the other's setting, so the wiki does not rank them.
- **Do sandboxes and approvals help?** IssueTrojanBench (2026-07-22) reports 0 blocks from agent frameworks, including a sandbox and approval policy, because the actions stayed in the workspace ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). OpenAI and Anthropic documents present sandboxes and approvals as effective ([[openai-agent-approvals-security]], [[anthropic-eng-claude-code-sandboxing]]). The narrower reading: these controls do not stop in-workspace actions.
- **Spotlighting.** Microsoft listed it as a first mitigation in 2025 ([[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]], 2025-04-28). IssueTrojanBench found a spotlighting-style marker did not stop execution. Microsoft's 2026-11-04 page lists it as one of ten layers ([[microsoft-defend-against-indirect-prompt-injection-attacks]]).
- **Which surfaces work.** GitInject found pull-request body injection mostly failed on newer models and config-file injection mostly worked ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). IssueTrojanBench found issue-delivered injection worked in 41.1% to 84.8% of runs, depending on the model ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). The surfaces, modes, and payloads differ.
- **Lab versus field.** Google saw crude attacks in the wild ([[google-ai-threats-wild-current-state-prompt-injections]], 2026-04-23). The lab papers show strong attacks. OpenAI said in 2025-11-07 that it had seen no significant attacker adoption ([[openai-understanding-prompt-injections]]). Google saw a 32% relative rise in the malicious category by 2026-02. These are not a conflict, but the trend is open.
- **Ranking by incidents.** The OWASP LLM Top 10 2026 says prompt injection falls out of an incident-count ranking. The leads read this as an effect of strong defense. The text does not show that cause ([[owasp-top-10-llm-applications-2026]]).
- **"Low" risk is not "safe".** The SoK paper rates one coding agent "Low" by black-box judgment ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). IssueTrojanBench measures a 41.1% success rate for a Claude Code configuration ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
- **Internal source inconsistencies.** The SoK abstract says 42 attacks and 18 defenses, and the body says 31 and 12 ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). AIShellJack gives 76.8% in the text and 73.9% in Table VI for one case ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]). AgentDojo v3 has 629 security cases, and later papers cite 949 ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).

## Appears in

Standards and government: [[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-ai-rmf-generative-ai-profile]], [[nist-caisi-issues-request-information-securing-ai-agent]], [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]], [[ncsc-prompt-injection-not-sql-injection]], [[ncsc-guidelines-secure-ai-system-development]], [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]], [[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]].

OWASP: [[owasp-top-10-llm-applications-2026]], [[owasp-top-10-agentic-applications-2026]], [[owasp-securing-agentic-applications-v2]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]], [[owasp-mcp-security-cheat-sheet]].

Research: [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[arxiv-defeating-prompt-injections-design]], [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], [[arxiv-lessons-red-teaming-100-generative-ai-products]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]], [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]], [[arxiv-securing-ai-agents-information-flow-control]], [[microsoft-fides]].

Anthropic: [[anthropic-auto-mode-default]], [[anthropic-bash-sandboxing-overview]], [[anthropic-choose-permission-mode]], [[anthropic-claude-code-security-review]], [[anthropic-claude-fable-5-2-claude-mythos-5]], [[anthropic-claude-haiku-5-5-system-card]], [[anthropic-connect-claude-code-tools-mcp]], [[anthropic-contain-claude-across-products]], [[anthropic-defending-code-reference-harness]], [[anthropic-detecting-countering-misuse-ai-september-2026]], [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]], [[anthropic-eng-claude-code-auto-mode]], [[anthropic-eng-claude-code-sandboxing]], [[anthropic-prompt-injection-defenses-browser]], [[anthropic-securing-coding-agents-enterprise]], [[anthropic-security]], [[anthropic-trustworthy-agents-practice]].

OpenAI: [[openai-agent-approvals-security]], [[openai-agent-link-safety]], [[openai-agent-security-enterprise]], [[openai-building-mcp-servers-plugins-api-integrations]], [[openai-codex-cloud-internet-access]], [[openai-codex-docs-sandbox-md]], [[openai-codex-github-action]], [[openai-designing-agents-resist-prompt-injection]], [[openai-gpt-6-3-astra-system-card]], [[openai-hardening-atlas-prompt-injection]], [[openai-implement-llm-guardrails]], [[openai-improving-instruction-hierarchy-frontier-llms]], [[openai-mcp-servers]], [[openai-safety-best-practices]], [[openai-security-privacy]], [[openai-self-replicating-prompt-injections-exist]], [[openai-understanding-prompt-injections]].

Google, Meta, Microsoft, GitHub, others: [[google-advancing-frontier-cyber-defense-gemini-titanium]], [[google-ai-threats-wild-current-state-prompt-injections]], [[google-architecting-security-agentic-capabilities-chrome]], [[google-did-user-ask-this-securing-ai-agents]], [[google-gemini-cli-github-actions-trust-guidance]], [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]], [[google-mirror-dimension-agents-evaluating-browser-use-agents]], [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], [[google-saif-components-generative-ai-systems]], [[google-update-gemini-cli-run-gemini-cli-trust]], [[google-workspace-s-continuous-approach-mitigating-indirect]], [[meta-agents-rule-two-practical-approach-ai-agent]], [[meta-llama-cyberseceval-4]], [[meta-llama-llamafirewall-documentation]], [[meta-llama-prompt-guard-2-model-card]], [[meta-purple-llama-repository]], [[microsoft-agents-newest-insiders-security-must-move-their]], [[microsoft-defend-against-indirect-prompt-injection-attacks]], [[microsoft-defends-against-indirect-prompt-injection-attacks]], [[microsoft-incident-response-ai-systems]], [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]], [[microsoft-red-teaming-network-agents-understanding-what-breaks]], [[microsoft-sdl-evolving-security-practices-ai-powered]], [[microsoft-securing-ai-agents-when-ai-tools-move]], [[microsoft-state-mcp-security-2026]], [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], [[github-s-agentic-security-principles-make-ai]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], [[first-common-vulnerability-scoring-system-v4-0]].
