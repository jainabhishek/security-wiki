---
title: Prompt injection defenses
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [prompt-injection, defenses, agent-design, guardrails]
---

# Prompt injection defenses

> Prompt injection defenses are design patterns and layers that limit what an injected instruction can do. None of them removes the attack.

## Definition

The sources group defenses into five kinds. This page orders them by how well the evidence supports them, strongest first.

1. **Capability limits.** The design removes a dangerous property from a session. Examples are the Agents Rule of Two and least privilege ([[meta-agents-rule-two-practical-approach-ai-agent]], [[ncsc-prompt-injection-not-sql-injection]]).
2. **Deterministic enforcement.** Code outside the model checks every tool call. Examples are CaMeL and FIDES, which track where data came from ([[arxiv-defeating-prompt-injections-design]], [[arxiv-securing-ai-agents-information-flow-control]]).
3. **Action gates.** A user prompt, a URL check, or a second model approves or blocks a risky action ([[openai-agent-link-safety]], [[google-did-user-ask-this-securing-ai-agents]], [[anthropic-eng-claude-code-auto-mode]]).
4. **Probabilistic layers.** Classifiers, spotlighting, critic agents, and prompt rules lower the odds of an attack ([[microsoft-defend-against-indirect-prompt-injection-attacks]], [[meta-llama-prompt-guard-2-model-card]]).
5. **Model training.** Adversarial training and instruction-hierarchy training teach the model to ignore injected text ([[openai-improving-instruction-hierarchy-frontier-llms]], [[anthropic-prompt-injection-defenses-browser]]).

Microsoft separates probabilistic defenses, which lower the odds of an attack, from deterministic defenses, which guarantee that a particular attack fails. This wiki maps the five kinds onto that split. Kinds 1 and 2 are deterministic when code enforces them. Kind 3 is deterministic only when code makes the decision, not a person or a second model. Kinds 4 and 5 are probabilistic ([[microsoft-defends-against-indirect-prompt-injection-attacks]]).

## Why it matters

No defense is complete, so a team must choose which damage to prevent. Two lines of evidence drive the ordering above.

**Detectors and prompt rules fail against adaptive attackers.** "The Attacker Moves Second" tested 12 defenses with gradient, reinforcement-learning, search, and human attacks. Most reached above 90% success. Spotlighting and Prompt Sandwiching went from about 1% (static attack) to above 95% (search attack). Detectors (Protect AI, PromptGuard, Model Armor) fell above 90%. A human red-team contest with more than 500 participants succeeded in every scenario tested ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). NIST reports that a new red-team attack raised success from 11% to 81% on a model that had resisted older attacks ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]).

**Filters fail when the task needs the attacker's tool.** In AgentDojo, a tool filter cut attack success to 7.5%. It failed in the 17% of cases where the task's own tools were enough for the attack ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]). The FIDES and CaMeL papers make the same point ([[arxiv-securing-ai-agents-information-flow-control]], [[arxiv-defeating-prompt-injections-design]]).

The design patterns cost something.

- CaMeL solved 77% of AgentDojo tasks with enforced security, against 84% undefended. It used a median 2.82 times the input tokens and 2.73 times the output tokens ([[arxiv-defeating-prompt-injections-design]]).
- FIDES cut successful attacks on one model from 156 (basic planner) to 0 with policy checks. Without policy checks FIDES alone did not stop injections ([[arxiv-securing-ai-agents-information-flow-control]]).
- LlamaFirewall cut attack success from 17.6% to 1.75% on static traces. Utility fell from 47.7% to 42.7% ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).

## What to do

Steps are for a team of 20 to 200 people. Do the first four before you buy any detector.

1. **Apply the Rule of Two.** For each agent, mark A (untrusted input), B (sensitive data or systems), and C (state change or external send). Remove one. To drop A, accept inputs from trusted authors only. To drop B, run in a sandbox with no secrets. To drop C, block outbound network and writes, or limit recipients ([[meta-agents-rule-two-practical-approach-ai-agent]]). OWASP names the rule and Simon Willison's "lethal trifecta" as a floor for agent capability budgets ([[owasp-securing-agentic-applications-v2]], [[owasp-top-10-llm-applications-2026]]).
2. **Treat the agent like a human who can be tricked.** Ask what controls a human in that role would have, then add them. OpenAI's example is a refund agent: deterministic code caps refund amounts ([[openai-designing-agents-resist-prompt-injection]]). Use the source and sink view: an attacker needs a way to influence the system and a dangerous capability.
3. **Hold credentials and state-changing power in application code.** Route privileged calls through a deterministic policy engine ([[owasp-top-10-llm-applications-2026]]). Google's Workspace design puts user confirmation, URL sanitization, and tool-chaining policies behind a central policy engine ([[google-workspace-s-continuous-approach-mitigating-indirect]]). Use short-lived privileges: grant when needed and remove after each use ([[microsoft-defend-against-indirect-prompt-injection-attacks]]).
4. **Block data exit.** Do not render external images from model output. Google's sanitizer does this, and Google says it makes the EchoLeak image attack (CVE-2025-32711) not applicable to Gemini ([[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]). OpenAI rejects a trusted-domain allowlist as the main control, because a link on a trusted domain can redirect to an attacker. It targets "this exact URL is safe to fetch automatically" ([[openai-agent-link-safety]]).
5. **Add a separate reviewer for risky actions.** Claude Code auto mode uses a transcript classifier that sees only user messages and tool calls, plus a server-side probe on tool output ([[anthropic-eng-claude-code-auto-mode]]). OpenAI Auto-review sends escalated actions to a second agent ([[openai-auto-review-agent-actions-without-synchronous-human]], [[openai-auto-review]]). Google's Semantic governance policies check each tool call against the user request ([[google-did-user-ask-this-securing-ai-agents]]). All three are vendor measurements, and each vendor says the reviewer is not a guarantee.
6. **Set a stop rule for repeated blocks.** Claude Code falls back to manual approval after 3 consecutive or 20 total blocks. In `claude -p` runs it keeps working instead, so set a job timeout ([[anthropic-choose-permission-mode]]). The Codex CLI stops after 3 consecutive denials or 10 in the last 50 reviews ([[anthropic-eng-claude-code-auto-mode]], [[openai-auto-review]]).
7. **Use classifiers, spotlighting, and prompt rules as extra layers.** Do not make them the control that protects secrets or production ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). Prompt Guard 2 flags explicit override attempts only ([[meta-llama-prompt-guard-2-model-card]]). OpenAI says input filters rarely catch social-engineering attacks, because detecting them is as hard as detecting a lie ([[openai-designing-agents-resist-prompt-injection]]).
8. **Check model routing and fallback.** Anthropic attributes the higher injection success of one newer model mostly to fallback to an older model, which resists injection less well ([[anthropic-claude-fable-5-2-claude-mythos-5]]). Ask your vendor what runs when a classifier fires.
9. **Build your own agent with a design pattern when the stakes are high.** CaMeL and FIDES are research designs. Microsoft's `fides` repository is tutorial code, not a library for production use ([[microsoft-fides]]). Plan for policy upkeep and token cost ([[arxiv-defeating-prompt-injections-design]]).
10. **Guard the ends of a multi-agent workflow.** OpenAI's agents documentation says the SDK runs input guardrails only on the first agent and output guardrails only on the final agent. Put checks beside each tool that has side effects ([[openai-guardrails-human-review]]).
11. **Test every layer with an adaptive attacker.** Include repeated attempts and human testers. Re-run after each model change ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]). Google's own loop measures each defense change with end-to-end attacks, defense on and off ([[google-workspace-s-continuous-approach-mitigating-indirect]]).

## Evidence

- `peer-reviewed`: AgentDojo ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- `preprint`: CaMeL, FIDES, and the adaptive-attack paper. The CaMeL authors call the security "provable". The proof covers the design on AgentDojo tasks and policies, not the Python interpreter code ([[arxiv-defeating-prompt-injections-design]]). FIDES assumes a trusted agent configuration and correct tool wrappers and labels. Its integrity labels are partly tuned to the benchmark ([[arxiv-securing-ai-agents-information-flow-control]]).
- `standard` and `community-guide`: NCSC, NIST, and OWASP all say enforcement belongs outside the model ([[ncsc-prompt-injection-not-sql-injection]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]], [[nist-ai-100-2-e2025-adversarial-machine-learning]]).
- `vendor-measured`: Google's 48.7% to 0.9% result (one agent model, 949 attacked runs, fixed attacks, no adaptive attacker) ([[google-did-user-ask-this-securing-ai-agents]]). Meta's static-trace numbers ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]). Anthropic's classifier error rates ([[anthropic-eng-claude-code-auto-mode]]). OpenAI's instruction-hierarchy scores on its own internal model ([[openai-improving-instruction-hierarchy-frontier-llms]]).
- `vendor-claim`: Microsoft and Google layered-defense posts print no attack-success numbers ([[microsoft-defend-against-indirect-prompt-injection-attacks]], [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]). Meta's Rule of Two has no measurements. Meta says it is an argument, not a tested guarantee ([[meta-agents-rule-two-practical-approach-ai-agent]]).
- Per-model rates for training-based defenses live on source pages: [[anthropic-prompt-injection-defenses-browser]], [[openai-gpt-6-3-astra-system-card]], [[anthropic-claude-haiku-5-5-system-card]].

## Tools and standards

- Tools: [[llamafirewall]] (PromptGuard 2, AlignmentCheck, CodeShield), [[agentdojo]], [[claude-code]], [[codex]], [[gemini-cli]].
- Standards: [[owasp-llm-top-10]], [[owasp-agentic-top-10]], [[saif]], [[nist]], [[ncsc-uk]].
- Vendors: [[microsoft]], [[google]], [[openai]], [[anthropic]], [[meta]].

## Related concepts

- [[prompt-injection]] — the attack these defenses answer.
- [[agent-permissions-and-approvals]] — approval prompts, auto modes, and action classifiers.
- [[agent-sandboxing]] — isolation that limits what an injected command can reach.
- [[agent-identity-and-credentials]] — least privilege and short-lived credentials.
- [[agent-monitoring-and-audit-logging]] — logs that show an attack in progress.
- [[coding-agent-security]], [[mcp-security]], [[ai-red-teaming]].

## Contradictions / open questions

- **Layers or design?** Microsoft (2025-07-29, 2026-11-04) and Google (2025-06-13) present classifiers and spotlighting as defense layers ([[microsoft-defends-against-indirect-prompt-injection-attacks]], [[microsoft-defend-against-indirect-prompt-injection-attacks]], [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]). The adaptive-attack paper (2025-10-10) reports above 90% bypass for most such defenses ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]). Microsoft and Google measured their own layers against fixed attacks. The wiki does not rank the two results.
- **Filter-class defenses.** CaMeL and FIDES say filter-class defenses fail when the task's tools carry the attack ([[arxiv-defeating-prompt-injections-design]], [[arxiv-securing-ai-agents-information-flow-control]]). OpenAI and Google still ship input classifiers and monitors, and report them as useful ([[openai-understanding-prompt-injections]], [[google-workspace-s-continuous-approach-mitigating-indirect]]).
- **Provable or not?** CaMeL claims provable security on its design (2025-06-24). The NCSC says prompt injection may never be fully mitigated (2025-12-08) ([[arxiv-defeating-prompt-injections-design]], [[ncsc-prompt-injection-not-sql-injection]]). The scopes differ: CaMeL covers tool calls under stated policies. CaMeL's own authors say prompt injection is not solved.
- **Rule of Two is untested.** The OWASP LLM Top 10 2026 adopts it as a floor ([[owasp-top-10-llm-applications-2026]]). Meta gives no measurement ([[meta-agents-rule-two-practical-approach-ai-agent]]).
- **Reviewer models.** Anthropic reports a 17% false-negative rate on real overeager actions for the full classifier pipeline (2026-03-25). Its default-mode post (2026-08-07) says auto mode matched or beat manual review on every safety measure tested ([[anthropic-eng-claude-code-auto-mode]], [[anthropic-auto-mode-default]]). The two posts use different tests. Both are Anthropic's own.
- **Approval rate.** Anthropic reports that users approved 93% of prompts in 2026-03 and 97% in 2026-08, and neither post explains the change ([[anthropic-eng-claude-code-auto-mode]], [[anthropic-auto-mode-default]]).
- **Counts differ.** AgentDojo v3 has 629 security cases. Later papers cite 949 attacks, which come from later releases ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-defeating-prompt-injections-design]]).
- **Gap.** Spotlighting's original success numbers are in arXiv 2403.14720. No source page in this wiki covers that paper.

## Appears in

[[anthropic-auto-mode-default]], [[anthropic-claude-fable-5-2-claude-mythos-5]], [[anthropic-claude-haiku-5-5-system-card]], [[anthropic-code-execution-mcp-efficient-agents]], [[anthropic-contain-claude-across-products]], [[anthropic-eng-claude-code-auto-mode]], [[anthropic-prompt-injection-defenses-browser]], [[anthropic-securing-coding-agents-enterprise]], [[anthropic-security]], [[anthropic-trustworthy-agents-practice]], [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]], [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], [[arxiv-defeating-prompt-injections-design]], [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]], [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]], [[arxiv-securing-ai-agents-information-flow-control]], [[github-s-agentic-security-principles-make-ai]], [[google-ai-threats-wild-current-state-prompt-injections]], [[google-architecting-security-agentic-capabilities-chrome]], [[google-did-user-ask-this-securing-ai-agents]], [[google-mirror-dimension-agents-evaluating-browser-use-agents]], [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], [[google-saif-components-generative-ai-systems]], [[google-workspace-s-continuous-approach-mitigating-indirect]], [[meta-agents-rule-two-practical-approach-ai-agent]], [[meta-llama-cyberseceval-4]], [[meta-llama-llamafirewall-documentation]], [[meta-llama-prompt-guard-2-model-card]], [[meta-purple-llama-repository]], [[microsoft-defend-against-indirect-prompt-injection-attacks]], [[microsoft-defends-against-indirect-prompt-injection-attacks]], [[microsoft-fides]], [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]], [[microsoft-red-teaming-network-agents-understanding-what-breaks]], [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], [[ncsc-prompt-injection-not-sql-injection]], [[nist-ai-100-2-e2025-adversarial-machine-learning]], [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]], [[openai-agent-link-safety]], [[openai-auto-review-agent-actions-without-synchronous-human]], [[openai-auto-review]], [[openai-building-mcp-servers-plugins-api-integrations]], [[openai-designing-agents-resist-prompt-injection]], [[openai-gpt-6-3-astra-system-card]], [[openai-guardrails-human-review]], [[openai-hardening-atlas-prompt-injection]], [[openai-implement-llm-guardrails]], [[openai-improving-instruction-hierarchy-frontier-llms]], [[openai-mcp-servers]], [[openai-self-replicating-prompt-injections-exist]], [[openai-understanding-prompt-injections]], [[owasp-ai-agent-security-cheat-sheet]], [[owasp-llm-prompt-injection-prevention-cheat-sheet]], [[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]], [[owasp-securing-agentic-applications-v2]], [[owasp-top-10-agentic-applications-2026]], [[owasp-top-10-llm-applications-2026]].
