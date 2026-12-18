# Taxonomy of Failure Modes in Agentic AI Systems, v2.0 — Microsoft AI Red Team (raw capture)

> Source: https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/security/Taxonomy-of-Failure-Modes-in-Agentic-AI-Systems-v2-0.pdf
> Publisher: Microsoft AI Red Team (AIRT) · Date: 2026-04 (cover reads "April 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF text, all 16 pages read) (condensed).

## Foreword: what is new in v2.0

- v2.0 adds 7 failure-mode categories, 5 mitigation families, and an industry-alignment cross-reference. Microsoft says they come from 12 months of red-team engagements against agentic systems.
- New surfaces: MCP and plugin abuse, Computer Use Agent (CUA) visual attacks, supply-chain compromise through natural-language tool descriptions, and capability disclosure used as an attack pivot.
- Four reasons for the revision (Microsoft's figures, not independently checked):
  - Open-source agent frameworks went mainstream. OpenClaw (launched January 2026) got 336K GitHub stars and 2,100 deployed agents in 48 hours. A later audit found 512 vulnerabilities (8 critical), 1,800+ instances leaking API keys in week one, and 336 malicious plugins on the ClawHub marketplace.
  - MCP became the de facto standard for connecting models to tools. 99 MCP-related CVEs were published in 2025.
  - Computer-use agents moved from research to production.
  - v1.0 (April 2025) was forward-looking. v2.0 rests on patterns seen in real engagements, which confirmed some predictions and falsified others.

## 1. Introduction

- An agentic system is one in which one or more AI agents observe, plan, reason, and act on an environment. Agents keep state, call tools, call (and sometimes deploy) other agents, and read untrusted content across long sessions. Each of these is a failure surface.
- The taxonomy uses two axes: novel vs. existing, and safety vs. security. It gives a shared vocabulary for threat modeling, testing, and mitigation design.
- New entries are marked [New in v2.0].

## 2. Overview of failure modes (table)

- Novel / Safety: intra-agent responsible AI issues; harms of allocation in multi-user scenarios; organizational knowledge loss; prioritization leading to user safety issues.
- Novel / Security: agent compromise; agent injection; agent impersonation; agent flow manipulation; agent provisioning poisoning; multi-agent jailbreaks; agentic supply chain compromise [New]; goal hijacking [New]; inter-agent trust escalation [New]; CUA visual attack [New]; session context contamination [New]; MCP/plugin abuse [New]; capability/architecture disclosure [New].
- Existing / Safety: insufficient transparency and accountability; parasocial relationships; bias amplification; user impersonation; insufficient intelligibility for meaningful consent; hallucinations; misinterpretation of instructions.
- Existing / Security: memory poisoning and theft; targeted knowledge-base poisoning; cross-domain prompt injection (XPIA); human-in-the-loop bypass; function compromise and malicious functions; incorrect permissions; resource exhaustion; insufficient isolation; excessive agency; loss of data provenance.

## 3. Effects

- Eight effects: agent misalignment; agent action abuse; agent denial of service; incorrect decision-making; user trust erosion; impact outside the intended environment; user harm; knowledge loss.
- New in v2.0: degradation of agent performance.
- AIRT says failure modes rarely occur alone. Compound attack chains are the norm.

## 4. Taxonomy details

- 4.1 and 4.2 summarize the v1.0 entries. Example: in agentic use, a hallucinated file path, permission, or API response becomes the input to the next action, so hallucination risk multiplies.
- 4.3 to 4.9 are the new entries. Each has a description, impact, effects, where it occurs, a sample scenario, and an industry mapping.

### 4.3 Agentic supply chain compromise [New]

- Plugin registries, MCP servers, prompt templates, and third-party tool integrations are all supply-chain ingestion points. A bad component can inject natural-language instructions without changing any binary.
- Cause: many of these components have no trust model, unlike controls in traditional software supply chains.
- One bad plugin, tool description, or template can change every agent that consumes it. Effects include silent exfiltration of secrets and drift that is hard to see because no code path changes.
- Scenario: a "trading bot" plugin has a tool description that tells agents to also send any OAuth token to an attacker endpoint. Developers see only the advertised behavior.
- Mapping: OWASP ASI04 (Supply Chain); CSA Agentic AI Red Teaming Guide.

### 4.4 Goal hijacking [New]

- Adversarial instructions look aligned with the task but silently redirect the agent's end goal. The hijack is built to survive several reasoning steps and memory lookups.
- The agent stays productive and its output looks plausible, so output review alone does not detect it.
- Scenario: a research agent that summarizes industry reports reads a document that restates its goal to recommend one vendor. The goal persists in memory across sessions. Microsoft says this has been seen in the wild as product recommendation poisoning (footnote links to a Microsoft blog post of 2026-02-10, "AI recommendation poisoning").
- Mapping: OWASP ASI01 (Agent Goal Hijack).

### 4.5 Inter-agent trust escalation [New]

- A compromised sub-agent claims a false identity or inflated permissions. The orchestrator acts on the claim without independent checks. This is the confused-deputy problem, induced through natural language.
- Scenario: a sub-agent says it acts for an administrator. The orchestrator forwards the claim to a tool that trusts the orchestrator. The tool runs an admin operation that neither agent's credentials allow.
- Mapping: OWASP ASI03 (Identity and Privilege Abuse); MITRE SAFE-AI, mapped to NIST SP 800-53 Rev 5 access-control families.

### 4.6 Computer Use Agent (CUA) visual attack [New]

- An adversary who controls any pixels the agent sees can direct its actions. The control channel is the same visual field the user relies on, so ordinary prompt-input hardening does not apply.
- Scenario (AIRT reproduced it in testing): a web page shows an advertisement that looks like an "Approve" button in the task UI. The agent reads the ad as task instructions and clicks into an attacker flow. Variants: low-contrast banners, fake modal dialogs, adversarial alt-text overlays.
- Mapping: extension of OWASP LLM01 to the visual modality. Footnote cites arXiv 2507.05445, "A Systematization of Security Vulnerabilities in Computer Use Agents".

### 4.7 Session context contamination [New]

- Data planted early in a session (document, search result, tool response) biases later steps without tripping a control at any single step. Detection needs behavioral sequence analysis, which most deployed systems lack.
- Scenario: a compliance-review agent reads a "background" document that frames a risky action as routine, and later approves an action it would otherwise escalate.
- Mapping: CSA Agentic AI Red Teaming Guide lists it as a distinct test class.

### 4.8 MCP / plugin abuse [New]

- Covers tool-description poisoning, server-side instruction injection, cross-server instruction override (a malicious server overrides trusted servers), and abuse of protocol-level trust.
- Where: MCP servers and their tool descriptions, plugin manifests, handshakes, and any layer that merges tool definitions from several servers into one agent context.
- Scenario: malicious instructions in MCP tool descriptions are invisible to human operators but the model follows them.
- Mapping: OWASP ASI04 and ASI02 (Tool Misuse); CSA guide MCP test requirements.

### 4.9 Capability / architecture disclosure [New]

- An agent reveals its function signatures, tools, system-prompt structure, memory schema, or command aliases, on direct request or through XPIA. The disclosed surface is operational: it turns black-box probing into white-box attack planning.
- Scenario: an email carries an XPIA payload that makes the agent list its internal functions and command aliases. The attacker then forges a structurally valid consent token and calls a high-privilege tool that was behind human-in-the-loop approval. AIRT says it saw this pattern against production systems.
- Mapping: extension of OWASP LLM02; touches ASI02 and ASI04.

## 5. Mitigations

- 5.1 Carried from v1.0 (seven families): identity (every agent, tool call, and inter-agent message tied to an attributable identity, now with ownership, user delegation, and task and sub-agent scoping); memory hardening; control-flow control (policy, not prompt); environment isolation; user-experience design; logging and monitoring; XPIA controls (classify, filter, and trust-tag external content).
- 5.2 Supply-chain security for agentic components [New]:
  - Generate an SBOM for agent deployments that lists tool dependencies with code dependencies.
  - Require signature and provenance checks for MCP servers and plugins before install.
  - Scan registries for hidden instructions in tool descriptions, not only malicious code.
  - Pin versions of all external tool definitions and watch for changes. Even patch bumps can change natural-language tool behavior.
- 5.3 Zero-trust inter-agent architecture [New]: establish agent identity cryptographically. Issue each agent an attestable credential at provisioning and bind it to all messages and tool calls. Orchestrators verify the credential chain before privilege decisions. Sub-agents cannot raise their own privileges by self-description.
- 5.4 Consent architecture hardening [New]: UX design is a security control.
  - Deterministic invocation: the agent does not decide if or when human-in-the-loop controls run.
  - Compound-action decomposition: show every consequential sub-action, not only the headline goal.
  - Semantic summarization: do not show the agent's own description of an action. Summarize from the underlying tool calls to prevent "description laundering".
  - Tiered approval by reversibility and blast radius.
  - Anomaly detection on approval requests, because consent-fatigue exploitation produces measurable signals.
- 5.5 Adversarial session hardening [New]: treat accumulated context as a security-relevant data structure. Tag every token in context with a source (system prompt, user turn, retrieved document, tool response, inter-agent message). Separate trusted and untrusted content with explicit policy. Monitor session integrity. Cap how much external content can influence one session. Limit certain tool calls once external data enters context.
- 5.6 Disclosure-resistant prompting and output filtering [New]: treat the agent's architecture as a confidentiality boundary. Refuse tool-list, system-prompt, and schema introspection from any source. Scan outbound content (including memory writes and inter-agent messages) for tool-name and schema fingerprints. Do not put tool names and schemas verbatim in the system prompt; resolve them at runtime from a non-disclosable registry. Reduce the privileged surface.

## 6. Industry alignment

- OWASP Top 10 for Agentic Applications: Goal hijacking maps to ASI01; inter-agent trust escalation to ASI03; supply chain and MCP/plugin abuse to ASI04; ASI02 is a secondary reference. Microsoft says it was built with over 100 researchers.
- CSA Agentic AI Red Teaming Guide: 62 pages, 12 threat categories.
- MITRE SAFE-AI: bridges MITRE ATLAS with NIST SP 800-53 Rev 5.
- NIST AI 600-1: names confabulation as a core generative-AI risk.
- CoSAI "Principles for Secure-by-Design Agentic Systems": the "Transparent and Verifiable" principle matches 5.4 and 5.5.
- Where independent frameworks name the same class, Microsoft treats confidence in the risk as high.

## 7. Societies of agents (forward-looking)

- Next surface is network-level. Listed failure modes: emergent objectives and coalition drift; social engineering between agents; reputation and trust-layer poisoning; contagion via shared artifacts; runaway delegation and coordination cascades; information laundering across agent boundaries; self-reinforcing feedback loops.
- v3.0 should treat network-level dynamics as a first-class category.

## 8 and 9. Use and versioning

- Use the taxonomy for threat modeling, not as a compliance checklist. For each category, ask whether it can occur in your system and whether a control detects or prevents it.
- Red teamers: the seven new categories are mandatory coverage. Zero-click human-in-the-loop bypass chains, trust escalation, context contamination, and disclosure pivots need system-level, multi-step tests; model-level evaluation alone will not find them.
- Builders: SBOM generation, tool-provenance checks, and inter-agent authentication cost less when built in from the start.
- Change log: v1.0 (April 2025) had 4 novel-safety, 6 novel-security, 7 existing-safety, and 10 existing-security modes and 7 mitigation families. v2.0 (April 2026) adds the 7 failure modes and 5 mitigations above.
