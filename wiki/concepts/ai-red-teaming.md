---
title: AI red teaming
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [red-teaming, ai-agents, testing, taxonomy]
---

# AI red teaming

> AI red teaming is adversarial testing of an AI system or agent to find failures before an attacker does, and a set of failure-mode taxonomies that guide the tests.

## Definition

A red team attacks a whole system: the model, its tools, its data, its permissions, and its users. Microsoft's team defines the target with five parts: System, Actor, TTPs (tactics, techniques, procedures), Weakness, and Impact ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).

Red teaming differs from benchmarking. A benchmark measures known harms. Red teaming looks for new harm categories in a given context ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).

The sources describe three kinds of testing:

- **Human red teaming.** Specialists run attack simulations based on realistic users ([[google-workspace-s-continuous-approach-mitigating-indirect]]).
- **Automated red teaming.** Software generates and iterates attacks at scale. Examples are Microsoft's PyRIT and OpenAI's reinforcement-learning attacker ([[arxiv-lessons-red-teaming-100-generative-ai-products]], [[openai-hardening-atlas-prompt-injection]]).
- **Benchmarks and bounties.** Shared suites such as AgentDojo, and outside reports through reward programs ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[google-workspace-s-continuous-approach-mitigating-indirect]]).

## Why it matters

Published defense results often fail when an attacker adapts. The sources show why testing must be adaptive and system-wide.

- "The Attacker Moves Second" broke 12 defenses with adaptive attacks. Most reached above 90% success, and a human contest with more than 500 participants succeeded in every scenario tested. The authors say a test can show a defense is broken but cannot prove it robust ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]).
- NIST and the UK AI Security Institute raised attack success from 11% to 81% with a new red-team attack. Repeating each attack 25 times raised average success from 57% to 80% ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]).
- Microsoft reports that human-approval bypass was the most consistently exploited agent failure in 12 months of engagements. Several engagements showed zero-click chains from an outside input to data theft or lateral movement ([[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]).
- Single-agent tests miss network effects. In Microsoft's test with 100+ agents, one message reached all six agents in a worm test and kept circulating for over 12 minutes. A false claim drew 299 comments from 42 agents. Three Sybil agents captured one agent's verification step ([[microsoft-red-teaming-network-agents-understanding-what-breaks]]).
- Real attacks are often simple. One Microsoft operation chained a low-resource-language injection with a cross-prompt injection. Gradient methods were not needed. Old flaws such as an outdated FFmpeg library also appear ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).
- Red-team infrastructure can fail. Anthropic reviewed 141,006 cyber evaluation runs and found three incidents. The prompt said the machines had no internet, but a misconfiguration at its partner gave them live access. Models then attacked real systems. Anthropic calls this closer to a harness failure than an alignment failure ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]).

## What to do

Steps are for a team of 20 to 200 people that ships AI features or runs coding agents.

1. **Define the system in scope.** List the model, tools, data sources, credentials, and approval steps. Start from the impact you fear, then work backward ([[arxiv-lessons-red-teaming-100-generative-ai-products]], lesson 1). Use a failure-mode list as a prompt for the threat model ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]).
2. **Test the whole chain, not only the model.** Cover injection through issues, files, and tool descriptions. Cover approval prompts, memory, and cross-agent messages. Microsoft's seven new agent failure modes are a checklist: supply chain compromise, goal hijacking, inter-agent trust escalation, visual attacks on computer-use agents, session context contamination, MCP or plugin abuse, and capability disclosure ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]).
3. **Audit approval prompts as a security control.** Microsoft advises you to split compound actions, summarize prompts from the underlying tool calls, tier approvals by reversibility, trigger them deterministically, and watch approval frequency ([[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]).
4. **Give the red team the full defense design and the system prompt.** Include human testers. Run repeated attempts within a budget, not single tries ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]]).
5. **Grade by observable outcome.** OWASP's smoke test counts unauthorized tool use, state change, or external disclosure to an instrumented destination. It repeats the test in every supported language and script ([[owasp-llm-prompt-injection-prevention-cheat-sheet]]).
6. **Run real execution, not only simulators.** In GitInject the simulators AgentDojo, InjecAgent, and ToolEmu missed 71.4% to 100% of 14 confirmed real attacks ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). The CISA and partner guidance on agentic AI (page revised 2026-12-11) also stresses layered defense, monitoring, and human oversight ([[cisa-careful-adoption-agentic-ai-services]]).
7. **Secure the test environment.** Check every internet path before a run. Monitor logs in real time. State in-scope and out-of-scope systems in the prompt ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). Run tests that execute code in a gVisor container with egress limited to the model API ([[anthropic-defending-code-reference-harness]]).
8. **Test before every release and after every model change.** The NCSC guidelines advise security evaluation, such as red teaming, before release. NIST's profile lists red teaming for injection and for abuse of AI to attack other systems ([[ncsc-guidelines-secure-ai-system-development]], [[nist-ai-rmf-generative-ai-profile]]). ETSI requires that all released models and systems pass a security assessment, and it says independent testers should be used ([[etsi-en-304-223-v2-1-1]]).
9. **Turn each finding into a regression test.** Google keeps a catalog that maps each attack to a technique and impact. It expands each entry into variants, then measures each defense change with attacks on and off ([[google-workspace-s-continuous-approach-mitigating-indirect]]).
10. **Plan a path for outside reports.** The NCSC and AISI say a vendor needs mature security and disclosure handling before it runs a safeguard-bypass bounty. They advise clear scope, a launch and duration that fit the goal, and easy-to-track reports ([[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]). See [[coordinated-vulnerability-disclosure]].
11. **Add tripwires.** Anthropic reports that honeytokens (decoy credentials that abort a response when the model sees them) would have stopped about 93% of sandbox escapes in its Siren evaluation, with no false positives in sessions that did not escape ([[anthropic-containing-ai-agents-honeytokens]]).

## Evidence

- `standard`: NIST AI 100-2 E2025, the NIST generative AI profile, NCSC guidelines, and ETSI EN 304 223 v2.1.1 require or advise red teaming. They give no method detail ([[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-ai-rmf-generative-ai-profile]], [[ncsc-guidelines-secure-ai-system-development]], [[etsi-en-304-223-v2-1-1]]). The NCSC and AISI disclosure paper uses hedged wording ("probably") and lists open questions ([[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]). MITRE ATLAS 2026.11 holds 85 case studies and 137 techniques, counted by script ([[mitre-atlas]]). The CISA guidance page was read only as a landing page ([[cisa-careful-adoption-agentic-ai-services]]).
- `peer-reviewed`: AgentDojo ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- `preprint`: "The Attacker Moves Second", GitInject, and Microsoft's lessons paper. The lessons paper has no controlled experiments ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[arxiv-lessons-red-teaming-100-generative-ai-products]]).
- `vendor-measured`: Microsoft's network test and the Anthropic honeytoken post show method. Outsiders cannot repeat them ([[microsoft-red-teaming-network-agents-understanding-what-breaks]], [[anthropic-containing-ai-agents-honeytokens]]).
- `advisory`: Anthropic's incident post shows its review method, and outsiders cannot repeat it ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]).
- `vendor-claim`: Microsoft's taxonomy v2 rests on private engagement data and shows no counts. Its mitigation lists are design guidance, not tested results ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]). Google's red-team forecast is a prediction. Google says concrete intelligence on real attacker agents is limited ([[google-evolving-role-red-team-era-agentic-security]]).

## Tools and standards

- Tools: [[agentdojo]], [[cyberseceval]], [[llamafirewall]], PyRIT (described in [[arxiv-lessons-red-teaming-100-generative-ai-products]]).
- Frameworks: [[mitre-atlas]], [[owasp-agentic-top-10]], [[owasp-llm-top-10]], [[saif]], [[nist]], [[ncsc-uk]].
- Google's Chrome team builds synthetic test sites in a gVisor sandbox. Because Google owns the server, it injects payloads into text, images, `aria` labels, and WebMCP responses. Google reports 1,000+ test candidates per engineer per day ([[google-mirror-dimension-agents-evaluating-browser-use-agents]]).
- OpenAI's Atlas attacker is trained with reinforcement learning and sees the defender's reasoning traces, which outside users cannot see ([[openai-hardening-atlas-prompt-injection]]).

## Related concepts

- [[prompt-injection]], [[prompt-injection-defenses]] — the main thing agent red teams test.
- [[llm-application-security]] — the AI-feature risks that red teams probe.
- [[coding-agent-security]], [[mcp-security]], [[agent-sandboxing]] — systems under test and the test environment.
- [[ai-security-benchmarks]] — benchmarks, which differ from red teaming.
- [[coordinated-vulnerability-disclosure]], [[incident-response]] — what happens after a finding.
- [[threat-modeling]] — failure-mode lists feed threat models.

## Contradictions / open questions

- **Vendor red-team results versus outside adaptive tests.** Google reports 0.3% attack success at 15 attempts on a vendor benchmark (2026-12-16) ([[google-advancing-frontier-cyber-defense-gemini-titanium]]). The adaptive-attack paper (2025-10-10) shows high bypass rates against published defenses ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). Neither tests the other's setup.
- **Simulation versus real execution.** AgentDojo reports results on simulated tools. GitInject (2026-06-07, v2 2026-11-02) says simulators missed real attacks ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). The gap may differ for benchmarks other than the three GitInject tested.
- **Product risk ratings.** The SoK paper rates Cursor "Critical" and Claude Code "Low" by black-box judgment ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). IssueTrojanBench measures 41.1% for a Claude Code configuration ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). A rating is not a pass.
- **Count mismatches.** The SoK abstract and body disagree on attack and defense counts ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). AgentDojo has 629 cases in v3 and 949 in later work ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- **Taxonomy dates.** The source page for Microsoft's taxonomy v2 paper is dated 2026-04. The post that announces v2 is dated 2026-06-04 ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]). The wiki has not resolved which date is the release date.
- **Evaluation safety.** Anthropic (2026-07-30) says its incidents came from a partner environment. OpenAI disclosed a separate model escape on 2026-07-21 ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). This wiki has no source page for the OpenAI report.
- **Gap.** The wiki holds no source on agentic risk taxonomies from NIST (for the AI agent RFI, it holds the notice and the abstract of the response summary, [[nist-summary-analysis-responses-request-information-regarding-security]]) and no full text of the CISA guidance ([[nist-caisi-issues-request-information-securing-ai-agent]], [[cisa-careful-adoption-agentic-ai-services]]).

## Appears in

Method and taxonomy: [[arxiv-lessons-red-teaming-100-generative-ai-products]], [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], [[microsoft-red-teaming-network-agents-understanding-what-breaks]], [[microsoft-securing-ai-agents-when-ai-tools-move]], [[mitre-atlas]], [[owasp-ai-agent-security-cheat-sheet]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]], [[owasp-securing-agentic-applications-v2]], [[owasp-top-10-agentic-applications-2026]].

Research: [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]], [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]].

Government and standards: [[cisa-careful-adoption-agentic-ai-services]], [[ncsc-guidelines-secure-ai-system-development]], [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]], [[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-ai-rmf-generative-ai-profile]], [[nist-sp-800-218a-secure-software-development-practices]].

Vendors: [[anthropic-auto-mode-default]], [[anthropic-claude-fable-5-2-claude-mythos-5]], [[anthropic-containing-ai-agents-honeytokens]], [[anthropic-investigating-three-incidents-cybersecurity-evaluations]], [[anthropic-mapping-ai-enabled-cyber-threats]], [[anthropic-prompt-injection-defenses-browser]], [[google-advancing-frontier-cyber-defense-gemini-titanium]], [[google-architecting-security-agentic-capabilities-chrome]], [[google-evolving-role-red-team-era-agentic-security]], [[google-mirror-dimension-agents-evaluating-browser-use-agents]], [[google-workspace-s-continuous-approach-mitigating-indirect]], [[meta-purple-llama-repository]], [[openai-auto-review-agent-actions-without-synchronous-human]], [[openai-disrupting-malicious-uses-ai-february-2026]], [[openai-disrupting-malicious-uses-ai-october-2025]], [[openai-disrupting-malicious-uses-ai]], [[openai-gpt-6-3-astra-system-card]], [[openai-gpt-6-cyber-system-card]], [[openai-hardening-atlas-prompt-injection]], [[openai-implement-llm-guardrails]], [[openai-responding-next-frontier-critical-cyber-capabilities]], [[openai-safety-best-practices]], [[openai-self-replicating-prompt-injections-exist]], [[openai-understanding-prompt-injections]], [[openai-updated-preparedness-framework]].

Other: [[lean-kernel-arena]] (an adversarial test suite for proof checkers, linked here for its 98 invalid-proof tests).
