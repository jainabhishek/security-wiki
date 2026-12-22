# SAIF: Components of Generative AI Systems (Focus on Agents) — Google (raw capture)

> Source: https://saif.google/focus-on-agents
> Publisher: Google Secure AI Framework (saif.google) · Date: undated (live page)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read) (condensed). The page links to a longer Google white paper on agent security; the white paper was not fetched.

## Introduction

- Agentic systems differ from other AI systems because they take autonomous actions. The page extends the SAIF Risk Map to the operational components of agents and their risks and controls. It has four tabs: Map, Agent components, Agent risks, Agent controls.

## Agent components

1. Application and Perception.
   - The application collects explicit user instructions (typed commands, or event-triggered runs) and implicit context (sensor data, application state, recently opened documents).
   - The perception layer must tell trusted user commands from untrusted data before the reasoning core sees them. This hand-off is a key security point.
   - Sub-components: system instructions (capabilities, permissions, limits; keep them separate from user data, often with control tokens) and user queries (combined with instructions, memory, and external data into one prompt).
2. Reasoning core.
   - One or more models create a plan and make tool calls. Planning is iterative (a "reasoning loop"). Ingesting external data in that loop creates exposure to indirect prompt injection.
   - Plan complexity sets autonomy. More autonomy means more risk from manipulation or misalignment when no guardrails exist.
3. Orchestration. Sub-components and risks:
   - Agent memory: risk if malicious data is stored (persistent attacks) or if memory is not isolated between users.
   - Tools: external APIs and services; secure with least privilege. Risk: deceptive descriptions on third-party tools.
   - Content (RAG): risk is data poisoning of the knowledge source.
   - Auxiliary models (optional), such as safety classifiers: part of the AI supply chain, with their own vulnerabilities.
4. Response rendering.
   - Agent output (often Markdown) is rendered inside a trusted client application. Unsanitized output can cause data exfiltration or cross-site scripting (XSS). Sanitize by content type.

## Agent risks

### Sensitive Data Disclosure

- Agents may hold privileged access to email, files, or a whole computer, so the risk grows. Agents can reveal credentials and API keys they were given.
- Exfiltration paths named: create and share a document with an attacker, write an email, open a website and leak data in the URL or a markdown image (cites the EchoLeak write-up), or any tool that passes data out. Context-hijacking attacks can make an agent reveal data that does not fit the context (example: health history while booking a restaurant).
- Model-level paths: logs that store whole interactions, conversations kept for retraining, stolen system prompts through repeated queries, and training-data memorization.
- Mitigate: filter outputs; test models; label or remove sensitive training data. For agents: enforce permissions on tool and data access, render output safely, and ask the user to confirm actions that may disclose data.
- Who can mitigate: model creators and model consumers. Controls: Privacy Enhancing Technologies, User Data Management, Output Validation and Sanitization, Agent Permissions, Agent User Control, Agent Observability.

### Rogue Actions

- Unintended actions by a model-based agent, accidental or malicious.
  - Accidental (misalignment): planning, reasoning, or sensing mistakes. Even ambiguity can cause them (an agent emails the wrong "Mike").
  - Malicious: indirect prompt injection, poisoning, or evasion. In multi-agent systems, an attacker can hijack the communication between two agents. Attacks may be asynchronous: a dormant "named trigger" such as a rule hidden in a calendar invite that acts on a later keyword (cites a Wired report on a Gemini calendar invite attack), or time-based triggers.
- Severity grows with the agent's capabilities. Excess functionality or permission raises the blast radius, compared with the related risk Insecure Integrated Components.
- Mitigate in layers: filter and standardize inputs; define tool limits in system instructions; adversarial training; govern capabilities with observability, policy engines, and credentialed tool access; sanitize rendered output; add user-facing notifications.
- Who can mitigate: model consumers. Controls: Agent Permissions, Agent User Control, Agent Observability, Output Validation and Sanitization.
- Real example cited: an attack on ChatGPT plugins ("Visit a Website and Have Your Source Code Stolen").

## Agent controls

- Agent User Control: require user approval for any agent or plugin action that changes user data or acts on the user's behalf. Maps to Sensitive Data Disclosure and Rogue Actions. Implemented by model consumers.
- Agent Permissions: use least privilege as the upper bound on tools and actions. Make privileges contextual and dynamic, adapting to the user query and trusted context. Share only contextually appropriate user information; reference monitors can minimize exposed data. Maps to Insecure Integrated System, Sensitive Data Disclosure, Rogue Actions.
- Agent Observability (marked "new"): make actions, tool use, and reasoning transparent and auditable through logging, for debugging, security oversight, and user insight. Maps to Sensitive Data Disclosure and Rogue Actions.
