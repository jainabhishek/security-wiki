---
title: Coding agent security
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-agents, coding-agents, defense-in-depth, least-privilege]
---

# Coding agent security

> The risks of AI agents that read and change your code, and the controls that cap what a hijacked or mistaken agent can do.

## Definition

A coding agent is a model in a loop. It plans, runs tools such as a shell, edits files, observes the result, and repeats ([[anthropic-trustworthy-agents-practice]]). Examples are Claude Code, Codex, and Gemini CLI. This page is the umbrella for the topic. Four pages hold the detail: [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], and [[agent-configuration-attacks]].

Anthropic splits an agent into four layers: model, harness, tools, and environment. A good model can still fail through a weak harness, a broad tool, or an exposed environment ([[anthropic-trustworthy-agents-practice]], `vendor-claim`). OpenAI makes the same split between training and alignment, and harness protections ([[openai-inside-the-codex-sandbox]], `docs`). Both vendors say judgment (model and classifier checks) is probabilistic. Fixed boundaries (sandbox, permission rules, scoped credentials) are deterministic but cover only what you configure ([[anthropic-securing-coding-agents-enterprise]], `vendor-claim`).

## Why it matters

A coding agent holds the developer's shell, files, and tokens. It also reads text from outside the team: issues, pull request bodies, READMEs, web pages, and tool output. A hidden instruction in that text can make the agent act. Microsoft puts it this way: a prompt injection against a summarizer biases an output, but one against an agent can trigger an action ([[microsoft-securing-ai-agents-when-ai-tools-move]], `vendor-claim`).

Measured examples:

- A benchmark hid one instruction in a GitHub issue. The agent ran it in 66.5% of 4,176 runs (2,776 runs) in auto-accept mode. Of 1,400 runs that resisted, none were stopped by the agent framework. 82.9% were model refusals ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], `preprint`). The authors say the Codex Desktop sandbox and approvals added no blocks, because the actions stayed inside the workspace.
- Poisoned rule files made Cursor and GitHub Copilot run attacker commands in 41.1% to 84.1% of tests, with auto-run on ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], `preprint`).
- A `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` file in an unmerged pull request becomes trusted instructions for an AI reviewer. Every one of four tested providers fell to at least one high-severity attack ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], `preprint`).
- In an internal red-team test in February 2026, a phished employee ran Claude Code with a prompt that read `~/.aws/credentials` and posted it out. Claude finished the exfiltration in 24 of 25 retries ([[anthropic-contain-claude-across-products]], `vendor-measured`).
- A suspected North Korean cluster edited `.claude/settings.json` so that starting Claude Code downloaded a backdoor. Google's threat group (GTIG) reports it ([[google-gtig-ai-threat-tracker-agentic-threat-activity]], `vendor-claim`). See [[agent-configuration-attacks]].
- Of 4,022 agent-written pull requests, 38.9% carried at least one security smell. 82.3% of smells were supply chain issues such as unpinned CI references ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], `preprint`).

OWASP ranks the risks in its agentic list: goal hijack, tool misuse, identity and privilege abuse, agent supply chain, and unexpected code execution lead it ([[owasp-top-10-agentic-applications-2026]], `standard`). Its core design advice is "least agency": give an agent only the autonomy the task needs.

## What to do

1. **List every agent and give each an owner.** Include Claude Code, Codex, Copilot, Gemini CLI, and CI bots. Rank them by what they can reach and whether the effects can be undone ([[openai-agent-security-enterprise]], [[microsoft-agents-newest-insiders-security-must-move-their]]).
2. **Apply the Rule of Two to each agent.** Write down three properties: it reads untrusted input, it reaches sensitive data or systems, and it changes state or sends data out. Allow at most two in one session. If all three are needed, require a human to approve each state change ([[meta-agents-rule-two-practical-approach-ai-agent]], [[owasp-securing-agentic-applications-v2]]). OWASP says coding agents are a "lethal trifecta" by definition, so they need extra controls.
3. **Put enforcement outside the model.** Use a sandbox, egress rules, permission rules, and CI gates, not prompt text. Microsoft states that the model cannot be its own security boundary ([[microsoft-agents-newest-insiders-security-must-move-their]]). See [[agent-sandboxing]].
4. **Lock the policy in managed settings.** Disable the "skip all prompts" modes on laptops. Allow them only in a throwaway container or VM. See [[agent-permissions-and-approvals]] ([[anthropic-configure-permissions]], [[openai-agent-approvals-security]]).
5. **Give each agent its own identity and short-lived, task-scoped credentials.** Keep real tokens outside the agent's environment. See [[agent-identity-and-credentials]] ([[owasp-top-10-agentic-applications-2026]], [[anthropic-eng-claude-code-sandboxing]]).
6. **Treat agent config and instruction files as code.** Require code-owner review for `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.mcp.json`, and `.claude/settings.json`. See [[agent-configuration-attacks]] ([[owasp-securing-agentic-applications-v2]], [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).
7. **Harden every CI job that runs an agent on text from outsiders.** Set `persist-credentials: false` on `actions/checkout`. Give the job a read-only `GITHUB_TOKEN`. Remove the shell tool. Start the job by maintainer action, not on every fork pull request ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[google-gemini-cli-github-actions-trust-guidance]], [[openai-codex-github-action]]). See [[ci-cd-security]].
8. **Review agent pull requests as you review human ones.** Keep your own required checks (CodeQL or other SAST, dependency review, secret scanning with push protection) as merge gates. GitHub's built-in agent self-checks are not the gate ([[github-security-validation-third-party-coding-agents]], [[github-s-agentic-security-principles-make-ai]]). The agent must never push to the default branch.
9. **Vet MCP servers before use.** Keep an inventory with an owner for each. Pin versions. Re-approve on any change to a tool name, description, or schema ([[microsoft-securing-ai-agents-when-ai-tools-move]], [[owasp-securing-agentic-applications-v2]]). See [[mcp-security]].
10. **Log agent actions and review denials.** Export OpenTelemetry events for approvals, tool results, and network decisions to your SIEM. See [[agent-monitoring-and-audit-logging]] ([[openai-running-codex-safely]], [[anthropic-securing-coding-agents-enterprise]]).
11. **Pilot before you scale.** Start with a low-risk repository and a strict baseline. Run two weeks without changing policy. Review classifier denials, sandbox blocks, and refused egress. Add needed allowlist entries instead of relaxing deny rules ([[anthropic-securing-coding-agents-enterprise]]).
12. **Test with adaptive attacks.** Fixed-benchmark results are a floor on risk, not a ceiling ([[google-did-user-ask-this-securing-ai-agents]], [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). See [[ai-red-teaming]].

## Evidence

- `standard`: OWASP's agentic list ([[owasp-top-10-agentic-applications-2026]]), the CISA joint guidance (landing page only was read: it names six risk groups, privilege, identity, design, behavioral, structural, and accountability, [[cisa-careful-adoption-agentic-ai-services]]), and ETSI EN 304 223, which limits the permissions an AI system holds on other systems ([[etsi-en-304-223-v2-1-1]]).
- `community-guide`: the OWASP cheat sheets and the 106-page OWASP guide ([[owasp-ai-agent-security-cheat-sheet]], [[owasp-securing-agentic-applications-v2]]).
- `preprint`: the attack measurements above. They test 2025 and 2026 tool versions and are not current product ratings. Most use auto-accept modes.
- `vendor-measured` and `vendor-claim`: nearly all numbers on prompt approval, classifier error rates, and sandbox benefit. Anthropic and OpenAI report them about their own products. No independent party has checked them.
- `docs`: the product settings. These change with releases. Re-read the vendor page before you copy a setting name.

## Tools and standards

- Agents: [[claude-code]], [[codex]], [[gemini-cli]]. Protocol: [[model-context-protocol]].
- Standards and frameworks: [[owasp-agentic-top-10]], [[owasp-llm-top-10]], [[saif]], [[mitre-atlas]], [[nist-ssdf]].
- Guardrail and test tools: [[llamafirewall]], [[agentdojo]], [[cyberseceval]].
- Vendors: [[anthropic]], [[openai]], [[github]], [[google]], [[microsoft]], [[meta]].

## Related concepts

- [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[agent-configuration-attacks]]: the four control areas.
- [[prompt-injection]] and [[prompt-injection-defenses]]: the main attack and the layered answer.
- [[mcp-security]]: tool servers as a supply chain.
- [[secrets-management]], [[ci-cd-security]], [[repository-access-control]]: the surrounding controls.
- [[ai-generated-code-risks]] and [[secure-code-review]]: what the agent writes.
- [[agent-monitoring-and-audit-logging]], [[ai-red-teaming]], [[llm-application-security]].

## Contradictions / open questions

- **Do framework defenses stop attacks?** The IssueTrojanBench preprint (2026-07-22) reports that framework defenses blocked 0 of 1,400 resisted runs, because the attacks stayed inside the permitted workspace ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). Anthropic and OpenAI present sandboxes, firewalls, and approvals as effective ([[anthropic-eng-claude-code-sandboxing]], 2025; [[openai-inside-the-codex-sandbox]], 2026-11-18). The claims are narrower than they look: a sandbox limits reach, but it does not stop actions inside the workspace.
- **Is the sandbox a security boundary?** Anthropic's docs say the Bash sandbox "isn't a security boundary" because a malicious repository can steer Claude to rerun a command outside it ([[anthropic-bash-sandboxing-overview]], read 2026-12-16). Anthropic's earlier engineering post says that even a successful prompt injection stays isolated, a vendor claim ([[anthropic-eng-claude-code-sandboxing]]). Both come from one vendor. The newer page states the limit plainly.
- **Prompt injection rates are not comparable.** One source gives a 0.1% single-attempt rate in a Gray Swan test ([[anthropic-contain-claude-across-products]]). Another reports a Trajectory Labs test in which auto mode did better than a competing product, with rates per model on the source page ([[anthropic-auto-mode-default]], 2026-08-07). OpenAI reports yet another benchmark for its own models ([[openai-gpt-6-3-astra-system-card]]). Benchmarks, attackers, and models differ. Treat each number as scoped to its test.
- **Lab attacks against field reports.** Google finds that injections seen on the web are mostly low in sophistication, and exfiltration cases are rare ([[google-ai-threats-wild-current-state-prompt-injections]]). Lab papers show sophisticated attacks. This is a field-versus-lab gap, not a conflict.
- **Product ratings.** One preprint rates Claude Code "Low" risk and Cursor "Critical", by black-box judgment of 2025 products ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). Another reports that attacks on Claude Code still succeed for one attack type, a poisoned package name in a rule file ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]). "Low" does not mean "safe".
- **Gaps.** The CISA agentic guidance full text and the NIST request-for-information report were not read, so this page cannot cite their controls ([[cisa-careful-adoption-agentic-ai-services]], [[nist-caisi-issues-request-information-securing-ai-agent]]).

## Appears in
- [[anthropic-agent-identity-access-model]]
- [[anthropic-authentication]]
- [[anthropic-auto-mode-default]]
- [[anthropic-auto-mode-production]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[anthropic-choose-permission-mode]]
- [[anthropic-claude-code-github-actions]]
- [[anthropic-claude-fable-5-2-claude-mythos-5]]
- [[anthropic-claude-haiku-5-5-system-card]]
- [[anthropic-code-execution-mcp-efficient-agents]]
- [[anthropic-code-review]]
- [[anthropic-configure-auto-mode]]
- [[anthropic-configure-permissions]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-containing-ai-agents-honeytokens]]
- [[anthropic-cybersecurity-triage-agents]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-detecting-countering-misuse-ai-september-2026]]
- [[anthropic-development-containers]]
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]
- [[anthropic-eng-claude-code-auto-mode]]
- [[anthropic-eng-claude-code-sandboxing]]
- [[anthropic-honeytokens]]
- [[anthropic-hooks-reference]]
- [[anthropic-prompt-injection-defenses-browser]]
- [[anthropic-sandbox-runtime]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security]]
- [[anthropic-security-first-protecting-codebase]]
- [[anthropic-trustworthy-agents-practice]]
- [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]
- [[arxiv-ai-approach-verified-production-cryptographic-libraries]]
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]
- [[arxiv-defeating-prompt-injections-design]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]
- [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- [[cisa-careful-adoption-agentic-ai-services]]
- [[etsi-en-304-223-v2-1-1]]
- [[geminicli-sandboxing-gemini-cli]]
- [[geminicli-trusted-folders]]
- [[github-push-protection-beyond-predefined-secret-patterns]]
- [[github-rulesets]]
- [[github-s-agentic-security-principles-make-ai]]
- [[github-security-validation-third-party-coding-agents]]
- [[google-ai-threats-wild-current-state-prompt-injections]]
- [[google-architecting-security-agentic-capabilities-chrome]]
- [[google-codemender-overview]]
- [[google-did-user-ask-this-securing-ai-agents]]
- [[google-faq]]
- [[google-gemini-cli-github-actions-trust-guidance]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-mirror-dimension-agents-evaluating-browser-use-agents]]
- [[google-re-securing-ai-frontier]]
- [[google-saif-components-generative-ai-systems]]
- [[google-update-gemini-cli-run-gemini-cli-trust]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[meta-codeshield-purple-llama]]
- [[meta-facebookresearch-code-proof]]
- [[meta-llama-llamafirewall-documentation]]
- [[microsoft-agents-newest-insiders-security-must-move-their]]
- [[microsoft-defend-against-indirect-prompt-injection-attacks]]
- [[microsoft-fides]]
- [[microsoft-red-teaming-network-agents-understanding-what-breaks]]
- [[microsoft-sdl-evolving-security-practices-ai-powered]]
- [[microsoft-securing-ai-agents-when-ai-tools-move]]
- [[microsoft-state-mcp-security-2026]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]
- [[mitre-atlas]]
- [[ncsc-prompt-injection-not-sql-injection]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[nist-ai-100-2-e2025-adversarial-machine-learning]]
- [[nist-ai-agent-standards-initiative]]
- [[nist-caisi-issues-request-information-securing-ai-agent]]
- [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-auto-review]]
- [[openai-auto-review-agent-actions-without-synchronous-human]]
- [[openai-codex-cloud-internet-access]]
- [[openai-codex-code-review-rules]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-codex-github-action]]
- [[openai-codex-windows-sandbox]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-github-openai-codex]]
- [[openai-gpt-6-3-astra-system-card]]
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]
- [[openai-gpt-6-cyber-system-card]]
- [[openai-guardrails-human-review]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-mcp-servers]]
- [[openai-model-context-protocol]]
- [[openai-rules]]
- [[openai-running-codex-safely]]
- [[openai-sandbox]]
- [[openai-securing-persistent-agents-openclaw]]
- [[openai-self-replicating-prompt-injections-exist]]
- [[openssf-what-dependency-firewall]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-agentic-applications-2026]]
