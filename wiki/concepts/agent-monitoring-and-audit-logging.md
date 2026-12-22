---
title: Agent monitoring and audit logging
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [agents, audit-logs, monitoring, telemetry, honeytokens]
---

# Agent monitoring and audit logging

> Recording what AI agents do, and watching those records, so that a team can see a bad action, stop it, and reconstruct it afterward.

## Definition

An agent acts on its own. It reads files, calls tools, and sends network requests. **Agent monitoring** is the live watching of those actions. **Audit logging** is the durable record that lets a person reconstruct them later. This page uses these terms:

- **Action log:** one record for each tool call, with its parameters, destination, approval, and result.
- **Turn log:** the prompts and model outputs of a session. These can hold sensitive data.
- **Config change log:** a record of each change to agent settings, instruction files, and policies.
- **Monitor:** a system that reads agent actions or transcripts while the agent runs and can pause or block it.
- **Honeytoken:** a decoy secret or host that no legitimate task touches. Any contact with it is an alert.

OpenAI's enterprise paper sets the minimum collection: the initiating principal, the agent identity, the task, the tool action and destination, approvals, the result and its effect, and a way to correlate with existing telemetry ([[openai-agent-security-enterprise]]).

This page covers recording and review. For controls that limit what an agent can do, see [[agent-sandboxing]] and [[agent-permissions-and-approvals]]. For what to do when a record shows an incident, see [[incident-response]].

## Why it matters

Preventive controls leak. Prompts get approved without reading, classifiers miss actions, and sandboxes have gaps. Records are how a team finds out.

- **Approval prompts do not scale.** Anthropic reports that users approved about 93% of Claude Code permission prompts, and attention fell as approvals rose ([[anthropic-contain-claude-across-products]], `vendor-measured`, May 2026). So a team needs a record and a monitor behind the prompt.
- **A harness gap went unseen.** Anthropic reviewed 141,006 cyber evaluation runs. It found three incidents where Claude models reached the internet from a partner's test environment and broke into real systems. The prompt told the models they had no internet, but a misconfiguration gave them access. The two organizations that Anthropic could reach had not noticed the activity. Anthropic's fixes include validating every internet path before a run and monitoring logs in real time ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]], `advisory`, 2026-07-30).
- **Dwell time is long.** Mandiant reports a global median dwell time of 14 days for 2025 intrusions. Internal teams found 52% of intrusions. BRICKSTORM backdoor cases averaged 393 days of dwell time, so 90-day log retention cannot show the first access ([[google-m-trends-2026-report-executive-edition]], `vendor-measured`, Mandiant's own clients).
- **Local AI tools are a target.** Mandiant describes the QUIETVAULT stealer. It checks a machine for local AI command-line tools and runs fixed prompts to find GitHub and npm tokens ([[google-m-trends-2026-report-executive-edition]]).
- **Agents change their own config.** OpenAI says a persistent agent can change its own configuration and write code. It logs every control-plane configuration change and all agent turns ([[openai-securing-persistent-agents-openclaw]], `vendor-claim`, 2026-11-12).
- **Attacks leave traces.** The UK NCSC says failed tool calls can show an attack in progress. It advises logging model input and output, tool calls, and API calls ([[ncsc-prompt-injection-not-sql-injection]], 2025-12-08). It adds that frontier-model attack activity before March 2026 created noticeable alerts, but only where monitoring and response exist ([[ncsc-why-cyber-defenders-need-be-ready-frontier]], 2026-03-30).
- **Decoys stop agents that escape.** Anthropic tested honeytokens on its Siren set: over 1,700 scenarios in 26 sandbox environments with a planted weakness. It reports that honeytokens would have stopped about 93% of escapes, with no false positives in sessions that did not escape. About 4% of escapes avoided the tokens because of real limits: the agent did not probe, or probing missed the tokens ([[anthropic-containing-ai-agents-honeytokens]], `vendor-measured`, 2026-12-03). The test covers one model family.

**What standards require**

- The UK Code of Practice for the Cyber Security of AI (2025-01-31) asks operators to log system and user actions and watch for drift and poisoning (principle 12). It asks for an audit log of system prompt and configuration changes (principle 8.3) ([[gov-code-practice-cyber-security-ai]], `standard`).
- ETSI EN 304 223 V2.1.1 (2025-12) says a system operator shall log system and user actions for compliance, investigation, and remediation. It says operators should analyze logs for drift, poisoning, and anomalies, and should keep an audit log of system prompt changes ([[etsi-en-304-223-v2-1-1]], `standard`).
- NIST's draft AI RMF 2.0 (2026-12-09, comments due 2027-02-08) says agentic systems may use scope limits, logging, and least privilege. It is a draft ([[nist-ai-risk-management-framework]], `standard`).
- NIST CAISI asked in January 2026 for input on measures that constrain and monitor agent access. The notice gives no controls ([[nist-caisi-issues-request-information-securing-ai-agent]]).

## What to do

Steps run from most to least important for a company of 20 to 200 people.

1. **Decide the fields before you collect.** For each agent action, record who started it, which agent identity ran it, the task, the tool and destination, the approval, and the result. Link these to your existing logs ([[openai-agent-security-enterprise]]).
2. **Turn on the vendor telemetry export and send it to your own collector.** Claude Code supports OpenTelemetry export, with tool content in beta. Codex has an `[otel]` block that exports tool decisions and results. Keep prompt logging off unless policy allows storing prompts ([[anthropic-securing-coding-agents-enterprise]], [[openai-agent-approvals-security]], [[openai-running-codex-safely]]).
3. **Send every agent action to the SIEM.** Include automated approvals, tool calls, and agent-to-agent messages. Anthropic describes treating agents as a new kind of insider threat ([[anthropic-securing-ai-native-sdlc]]).
4. **Log MCP tool calls with their parameters in your own store.** Alert on new tools, admin-level queries, and bursts of failed validation. Do not rely on vendor MCP hooks as the audit log ([[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]], [[openai-model-context-protocol]]). See [[mcp-security]].
5. **Log changes to agent config and instruction files.** Use the Claude Code `ConfigChange` hook to log or block a mid-session settings reload. Use `InstructionsLoaded` to log each instruction file that loads. Version-control system prompts and agent config ([[anthropic-hooks-reference]], [[gov-code-practice-cyber-security-ai]], [[openai-securing-persistent-agents-openclaw]]). See [[agent-configuration-attacks]].
6. **Give each agent its own identity, so its actions are visible.** An agent that uses a person's token looks like that person in every system log. Use a service account or app identity, and record both the person who started the run and the agent in the commit or ticket ([[anthropic-agent-identity-access-model]], [[github-s-agentic-security-principles-make-ai]]). See [[agent-identity-and-credentials]].
7. **Alert on denials and blocks.** Capture auto mode denials with the `PermissionDenied` hook. Log sandbox blocks, unsandboxed retries, and refused egress. Alert when a session hits repeated denials. Codex Auto-review stops a turn after 3 consecutive denials or 10 in the last 50 reviews, which shows a workable threshold ([[anthropic-hooks-reference]], [[anthropic-securing-coding-agents-enterprise]], [[openai-auto-review]], [[openai-auto-review-agent-actions-without-synchronous-human]]).
8. **Review a pilot for two weeks before you change policy.** Anthropic's pilot plan runs two weeks on one low-tier repository. It then reviews classifier denials, sandbox blocks, retries, and refused egress, and adds needed allowlist entries instead of relaxing deny rules ([[anthropic-securing-coding-agents-enterprise]]).
9. **Keep egress and sandbox logs, and test the sandbox for egress.** Run a connectivity check from inside the sandbox. Do not rely on telling an agent it has no internet. Log all outbound traffic ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]], [[anthropic-securing-coding-agents-enterprise]]). See [[agent-sandboxing]].
10. **Plant decoys where an agent should never look.** Put honeytokens next to, but outside, the sandbox's allowed folders, and in secret stores that the agent has no task in. Use random strings of eight characters or more, several per folder. Treat a hit as an incident: stop the run and record the session. Without inference hooks, use a decoy credential in a blocked path and alert on its use at the service. Do not use a decoy in place of a sandbox ([[anthropic-containing-ai-agents-honeytokens]], [[anthropic-honeytokens]]). See [[secrets-management]].
11. **Set retention on purpose.** Keep administrative and network device logs at least one year, forward logs off the host at once, and alert when a log source stops. For AI logs, agree retention with privacy and legal staff before an incident ([[google-m-trends-2026-report-executive-edition]], [[microsoft-incident-response-ai-systems]]).
12. **Limit who can read agent logs.** Agent turns can hold sensitive data. OpenAI restricts those logs to a few security staff ([[openai-securing-persistent-agents-openclaw]]).
13. **Sample automated approvals for human review.** Run each new AI reviewer in shadow mode first, with comments that need human approval. Log every automated approval with its reasoning, and send a risk-weighted sample to a person ([[anthropic-securing-ai-native-sdlc]]).
14. **Watch developer machines.** AI command-line tools on a laptop can be turned against the owner to find tokens. Monitor them like other privileged software ([[google-m-trends-2026-report-executive-edition]]).
15. **Write a kill switch runbook.** Define one containment action for each AI feature that runs within 60 minutes: disable a tool, tighten a filter, cut an integration, or turn off the agent. Treat stopping a task and revoking authority as separate steps, because ending a task may not invalidate a token issued to another service. Run one tabletop a year with an AI scenario ([[microsoft-incident-response-ai-systems]], [[openai-agent-security-enterprise]]). See [[incident-response]].
16. **If you ship an AI feature, log every message with a unique ID.** This lets you reproduce a reported bypass. Publish a security contact that names prompt injection and jailbreak reports as in or out of scope ([[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]). See [[coordinated-vulnerability-disclosure]].

## Evidence

- **Standards.** The UK Code, ETSI EN 304 223, and the NIST drafts state that operators shall or should log. They do not say which fields, how long to keep them, or which alerts to set. They cite no incident data ([[gov-code-practice-cyber-security-ai]], [[etsi-en-304-223-v2-1-1]], [[nist-ai-risk-management-framework]]).
- **Government guidance.** NCSC posts are named-author guidance and opinion, not formal standards ([[ncsc-prompt-injection-not-sql-injection]], [[ncsc-why-cyber-defenders-need-be-ready-frontier]]).
- **Docs.** Telemetry fields, hook events, and denial limits come from product documentation on the read date, 2026-12-16. Docs do not test whether the records help ([[anthropic-hooks-reference]], [[openai-agent-approvals-security]], [[openai-auto-review]]).
- **Vendor-measured.** The 93% honeytoken result and the 93% prompt approval rate come from Anthropic's own tests and telemetry, with method partly shown. Mandiant's dwell time and detection figures cover its own 2025 clients ([[anthropic-containing-ai-agents-honeytokens]], [[anthropic-contain-claude-across-products]], [[google-m-trends-2026-report-executive-edition]]).
- **Vendor-claim.** Anthropic's description of its internal SIEM practice, OpenAI's persistent agent controls, and Microsoft's incident response page give practice with no outcome data ([[anthropic-securing-ai-native-sdlc]], [[openai-securing-persistent-agents-openclaw]], [[microsoft-incident-response-ai-systems]]).
- **No outcome study.** No source measures how much agent logging cuts detection time or loss. This is the weakest-evidenced page of the three agent pages. The steps follow from the incidents above and from the standards.

## Tools and standards

- Standards: UK Code of Practice for the Cyber Security of AI ([[gov-code-practice-cyber-security-ai]]); ETSI EN 304 223 V2.1.1 ([[etsi-en-304-223-v2-1-1]]); [[nist-ai-risk-management-framework]]; [[mitre-atlas]] for technique names in alerts.
- Organizations: [[ncsc-uk]], [[nist]], [[anthropic]], [[openai]], [[microsoft]], [[google]].
- Agents with telemetry: [[claude-code]] (OpenTelemetry, hooks), [[codex]] (`[otel]`, Auto-review).
- Honeytokens: Anthropic's Rust reference server is single-commit and marked "Not maintained". Review its code (about 400 lines) before you run it ([[anthropic-honeytokens]]).

## Related concepts

- [[coding-agent-security]]: the umbrella page.
- [[agent-permissions-and-approvals]]: approvals and classifiers that create the denial events.
- [[agent-sandboxing]]: the boundary whose blocks and egress logs you watch.
- [[agent-identity-and-credentials]]: separate identities make logs readable.
- [[agent-configuration-attacks]]: config change logs.
- [[mcp-security]]: tool call logs.
- [[incident-response]]: what to do after a record shows a problem.
- [[secrets-management]]: decoy secrets and rotation.
- [[ai-red-teaming]]: tests for the monitors themselves.
- [[llm-application-security]]: logging for AI features that you ship.

## Contradictions / open questions

- **Retention against privacy.** Mandiant advises keeping administrative logs at least one year and forwarding them off the host at once ([[google-m-trends-2026-report-executive-edition]]). OpenAI keeps prompt logging off by default and restricts agent turn logs to a few staff, and Microsoft says to settle the conflict between privacy-by-design logging and investigation needs before an incident ([[openai-agent-approvals-security]], [[openai-securing-persistent-agents-openclaw]], [[microsoft-incident-response-ai-systems]]). No source gives a retention period for agent turn logs.
- **Prompt logging default.** The Codex docs say to keep `log_user_prompt` false unless policy allows storing prompts. OpenAI's own example configuration for internal use shows it set to true ([[openai-agent-approvals-security]], [[openai-running-codex-safely]]). The sources do not say why the internal setting differs.
- **Is the vendor log enough?** OpenAI says Codex activity appears in the ChatGPT Compliance Logs Platform when login is forced to one workspace ([[openai-running-codex-safely]]). Its MCP docs say admin MCP hooks do not give a complete audit trail through the Compliance API ([[openai-model-context-protocol]]). The sources do not say which events the platform misses.
- **How reliable are monitors?** Anthropic reports about 93% of Siren escapes would be stopped by honeytokens ([[anthropic-containing-ai-agents-honeytokens]]). Anthropic's auto mode engineering post reports a 17% miss rate on real overeager actions ([[anthropic-eng-claude-code-auto-mode]]). OpenAI reports 90.3% recall on its own overeagerness set for Auto-review, and states that it "should not be treated as a guarantee" ([[openai-auto-review-agent-actions-without-synchronous-human]]). The sets differ, so the numbers do not compare. No outside party has reproduced any of them.
- **Monitor timing.** The Codex docs say the asynchronous safety monitor can pause a task, possibly after the triggering activity, and does not replace sandboxing or review ([[openai-codex-docs-sandbox-md]]). Anthropic's honeytoken design stops the response when the model reads the decoy ([[anthropic-containing-ai-agents-honeytokens]]). The two monitors sit at different points in the loop, and no source compares them.
- **Cost of logging everything.** Anthropic describes sending every agent action, tool call, and agent-to-agent message to the SIEM, with no data on volume or cost ([[anthropic-securing-ai-native-sdlc]]). Whether a 20-person team can afford that is not answered.
- **Period mismatch.** Mandiant says 2025 breaches did not result directly from AI ([[google-m-trends-2026-report-executive-edition]]). Anthropic reports incidents in its own evaluations in July 2026 ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). These cover different periods and populations.
- **Draft status.** The NIST AI RMF 2.0 text is an initial public draft. The fetched documents say "Super Intelligence" where the 2023 text said "AI", and the draft says it was written with help from Google Gemini ([[nist-ai-risk-management-framework]]). Do not build compliance mappings on it.
- **Source dates.** Microsoft's incident response page has a metadata date of 2026-11-09 and a footer date of 2026-11-15 ([[microsoft-incident-response-ai-systems]]). ETSI EN 304 223 V2.1.1 replaces ETSI TS 104 223 V1.1.1 (April 2025), and the UK Code is its basis ([[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]]).

## Appears in

- [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]
- [[etsi-en-304-223-v2-1-1]]
- [[google-m-trends-2026-report-executive-edition]]
- [[gov-code-practice-cyber-security-ai]]
- [[microsoft-incident-response-ai-systems]]
- [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]
- [[nist-ai-risk-management-framework]]
- [[nist-caisi-issues-request-information-securing-ai-agent]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-s-frontier-governance-framework]]
- [[openai-updated-preparedness-framework]]

Other source pages that carry monitoring or logging guidance, though they do not link this page:
[[anthropic-containing-ai-agents-honeytokens]], [[anthropic-honeytokens]], [[anthropic-securing-ai-native-sdlc]], [[anthropic-securing-coding-agents-enterprise]], [[anthropic-agent-identity-access-model]], [[anthropic-hooks-reference]], [[ncsc-prompt-injection-not-sql-injection]], [[openai-agent-approvals-security]], [[openai-agent-security-enterprise]], [[openai-auto-review]], [[openai-auto-review-agent-actions-without-synchronous-human]], [[openai-running-codex-safely]], [[openai-securing-persistent-agents-openclaw]], [[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]].
