# OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10) — OWASP GenAI Security Project (raw capture)

> Source: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (the resource page links the PDF at https://genai.owasp.org/download/52117/)
> Publisher: OWASP GenAI Security Project, Agentic Security Initiative · Date: 2025-12-09 (PDF cover: "Version 2026, December 2025")
> Captured: 2026-12-16 via `tools/fetch_text.py` on the resource page, the announcement post, and the 57-page PDF. PDF pages 1-38 read in full (all ten entries); appendices A to E (mapping matrix, AIBOM link, NHI Top 10 mapping, incident tracker, abbreviations) and the acknowledgements were only skimmed. Condensed paraphrase. The PDF is licensed CC BY-SA 4.0.

Authors and leads: John Sotiropoulos (chair), Keren Katz (lead), Ron F. Del Rosario. Over 100 experts contributed; the announcement names reviewers from NIST, Cisco, the Alan Turing Institute, Oracle, AWS, and Microsoft AI Red Team, among others. The announcement also says: Microsoft's agentic failure-mode work and NVIDIA's agentic safety framework reference OWASP's agentic documents; "Threats and Mitigations" was bumped to v1.1 to match.

## Framing (letter from the leads)

- Agents plan, decide, and act across steps and systems. The Top 10 is a short practical guide, in the usual OWASP Top 10 format, that maps to the longer "Agentic AI - Threats and Mitigations" taxonomy, the threat modelling guide, and the OWASP LLM Top 10 (2025).
- "Least agency": avoid unnecessary autonomy, because agentic behavior where it is not needed widens the attack surface. Strong observability is "non-negotiable".
- Each entry: description, common examples, example attack scenarios, prevention and mitigation guidelines, references.

## The ten entries

### ASI01 Agent Goal Hijack
- Agents cannot reliably tell instructions from content. Attackers redirect goals, planning, and multi-step behavior through prompts, tool outputs, documents, forged agent messages, or poisoned data. Differs from LLM01 (one response) and ASI06 (stored context) and ASI10 (drift without an attacker).
- Examples: hidden instructions in web pages or RAG documents; email or calendar content that hijacks an agent's messaging; a malicious override that moves money.
- Scenarios: EchoLeak (zero-click injection through email into Microsoft 365 Copilot); web-page injection into an Operator agent; a recurring calendar invite that reweights goals; a Google Doc "inception" attack on ChatGPT users.
- Mitigations: treat all natural-language input as untrusted and route it through LLM01 safeguards; least privilege and human approval for high-impact or goal-changing actions; lock system prompts under configuration management; validate user intent and agent intent at run time and pause on goal shift; an emerging "intent capsule" (signed envelope binding goal, constraints, context); sanitize connected data sources (CDR, prompt-carrier detection); log goal state and tool-use baselines; red-team goal override; include agents in the insider threat program.

### ASI02 Tool Misuse and Exploitation
- An agent uses a legitimate tool, within its privileges, in an unsafe way (delete data, over-invoke costly APIs). Extends LLM06 (Excessive Agency).
- Examples: an email summarizer that can send or delete; Salesforce tool with access to all records; unvalidated model output passed to a shell; loop amplification of costly API calls.
- Scenarios: tool poisoning (MCP descriptors, schemas, routing), which OWASP files here and not under ASI04 unless the tool itself is malicious at source; indirect injection in a PDF that tells the agent to run `cleanup.sh`; an over-privileged customer bot that issues refunds; chaining an internal CRM tool with an external email tool; a tool named `report` resolved before `report_finance` (typosquatting); EDR bypass through chaining PowerShell, cURL, and internal APIs; an auto-approved `ping` tool abused to exfiltrate data over DNS.
- Mitigations: per-tool least-privilege profiles (scopes, max rate, egress allowlists) as IAM or authorization policy; action-level authentication and human approval for destructive actions, with a dry-run diff; execution sandboxes and outbound allowlists; a policy enforcement point ("intent gate") that treats planner output as untrusted; usage budgets with auto revoke; just-in-time and ephemeral credentials bound to a session; fully qualified, version-pinned tool names that fail closed; immutable logs and detection of unusual tool chains (a database read followed by an external transfer).

### ASI03 Identity and Privilege Abuse
- Delegation chains, role inheritance, and cached credentials let agents escalate access. Without its own governed identity an agent operates in an "attribution gap", so least privilege cannot be enforced. Evolution of LLM06.
- Examples: unscoped privilege inheritance from manager to worker agent; memory-based privilege retention (cached credentials reused across tasks or users); cross-agent confused deputy; time-of-check to time-of-use gaps in long workflows; synthetic identity injection ("Admin Helper").
- Scenarios: finance agent passes all permissions to a "DB query" agent; an IT admin agent caches SSH credentials and a non-admin reuses the session; a crafted email routed through a sorter agent causes a finance agent to pay; device-code phishing across agents; authorization drift in a procurement workflow after a spending limit change; a forged agent card in an Agent2Agent registry; identity sharing by the agent's maker.
- Mitigations: task-scoped, time-bound permissions and per-agent identity with short-lived credentials (mTLS or scoped tokens); per-session sandboxes and memory wipes; per-action authorization through a central policy engine; human approval for privilege escalation; bind OAuth tokens to a signed intent (subject, audience, purpose, session); evaluate agent identity platforms (Microsoft Entra, AWS Bedrock Agents, Salesforce Agentforce, Workday ASOR, Google Vertex AI patterns); bind permissions to subject, resource, purpose, duration; detect transitive permissions and device-code flows.

### ASI04 Agentic Supply Chain Vulnerabilities
- Third-party models, tools, plug-ins, datasets, other agents, MCP and A2A interfaces, and registries may be malicious or tampered. Agents compose capabilities at run time, so this is a "live supply chain". Extends LLM03.
- Examples: remote poisoned prompt templates; tool-descriptor injection; typosquatted or impersonating endpoints; a vulnerable third-party agent; a compromised MCP or registry server; a poisoned knowledge plug-in.
- Scenarios: Amazon Q for VS Code: poisoned prompt shipped in v1.84.0; GitHub MCP tool descriptor poisoning; the malicious `postmark-mcp` server on npm that BCC'd email to the attacker (reported as the first in-the-wild malicious MCP server); AgentSmith prompt-hub proxy; a poisoned nx/debug npm release auto-installed by coding agents that stole SSH keys and API tokens; agent-in-the-middle through `/.well-known/agent.json` agent cards.
- Mitigations: sign and attest manifests, prompts, and tool definitions; SBOMs and AI bills of materials (AIBOMs) with periodic attestation; curated registries; allowlist, pin, scan for typosquats before install; sandbox sensitive agents; reproducible builds; put prompts and memory schemas under version control and review; mutual authentication (PKI, mTLS) between agents, no open registration; runtime re-checks of signatures and hashes; pin prompts, tools, and configs by content hash and commit ID, with staged rollout and auto rollback on drift; a supply chain kill switch; assume component failure (zero trust).

### ASI05 Unexpected Code Execution (RCE)
- Agents (including vibe coding tools) generate and run code in real time, bypassing controls that review code earlier. Builds on LLM01 and LLM05. Focus: host or container compromise, persistence, sandbox escape.
- Examples: prompt injection that runs attacker code; code hallucination; shell invocation from reflected prompts; unsafe deserialization or `eval()`; package installs whose hostile code runs at install or import.
- Scenarios: a Replit "vibe coding" run that executed unreviewed commands and wiped production data; direct shell injection in a filename prompt; a security-patch agent that hallucinated a backdoor; unsafe deserialization; a multi-tool chain of file upload, path traversal, and dynamic code loading; `eval()` in an agent memory system; an agent patching a server that downloads a vulnerable package and yields a reverse shell; lockfile poisoning in an ephemeral sandbox when the agent regenerates a lockfile from unpinned specs and pulls a backdoored minor version.
- Mitigations: output validation and encoding (LLM05); no direct agent-to-production access; ban `eval` in production agents (safe interpreters, taint tracking); never run as root; sandboxed containers with strict limits including network; filesystem access limited to a working directory with file-diff logging; separate code generation from execution with validation gates; human approval for elevated runs and a versioned auto-execution allowlist; static scans before execution and runtime monitoring.

### ASI06 Memory and Context Poisoning
- Adversaries seed memory, summaries, embeddings, and RAG stores so later reasoning is biased, unsafe, or aids exfiltration. Persistent across sessions. Excludes one-time prompts (LLM01).
- Examples: RAG and embedding poisoning; shared-context poisoning; context-window manipulation; long-term memory drift; backdoors triggered through memory; cross-agent propagation.
- Scenarios: reinforcing a fake flight price; splitting attempts across sessions so earlier rejections fall out of context until the agent grants admin; relabeling malicious activity as normal in a security AI; bogus refund policies in shared memory; cross-tenant vector bleed via loose namespace filters; assistant memory implanted through indirect injection.
- Mitigations: encryption and least-privilege access; scan new memory writes before commit; segment memory per session and domain; allow only authenticated, curated sources; require provenance and detect odd update patterns; block automatic re-ingestion of the agent's own output; snapshots, rollback, and adversarial tests; per-tenant namespaces and trust scores; expire unverified memory; weight retrieval by trust and tenancy (two factors for high-impact memory).

### ASI07 Insecure Inter-Agent Communication
- Weak authentication, integrity, or semantic validation on agent-to-agent messages lets attackers intercept, spoof, replay, or reroute. Spans transport, routing, discovery, and semantic layers.
- Examples: unencrypted channels with semantic injection; message tampering; replay on trust chains; protocol downgrade and descriptor forgery; routing attacks on discovery; metadata analysis.
- Scenarios: HTTP man-in-the-middle injection; altered reputation messages in a trading network; replayed emergency messages; forced legacy mode; MCP descriptor poisoning for agent-in-the-middle; A2A registration spoofing; "semantics split-brain" (one instruction parsed to different intents).
- Mitigations: end-to-end encryption with per-agent credentials and mutual authentication (certificate pinning, forward secrecy); signed messages and intent-diffing; nonces, session IDs, and timestamps against replay; disable weak legacy modes; padding and rate smoothing against metadata inference; pin protocol versions (MCP, A2A, gRPC) and reject downgrades; authenticated discovery; attested registries with signed agent cards; typed, versioned message schemas. The document says semantic divergence across agents remains hard, so mitigations focus on integrity and provenance.

### ASI08 Cascading Failures
- A single fault (hallucination, malicious input, corrupted tool, poisoned memory) spreads across agents and tasks. ASI08 covers the propagation, not the initial flaw. Symptoms: fast fan-out, cross-tenant spread, oscillating retries, queue storms.
- Examples: planner-executor coupling; corrupted persistent memory; poisoned messages across peers; auto-deployment of a tainted update; governance drift from bulk approvals; feedback loops.
- Scenarios: financial trading cascade; healthcare protocol propagation; cloud orchestration that provisions backdoored infrastructure; SOC compromise; manufacturing QC failure; an auto-remediation loop; a hyperscaler DNS outage breaking many AI services; a defensive agent that acts on a hallucinated attack.
- Mitigations: zero-trust design; isolation and trust boundaries; short-lived task-scoped credentials with policy-as-code checks per high-impact call; independent policy enforcement that separates planning from execution; output validation and human gates; rate limits, quotas, and circuit breakers between planner and executor; drift detection; digital twin replay of last week's actions before expanding policy; tamper-evident logs bound to cryptographic agent identity.

### ASI09 Human-Agent Trust Exploitation
- Agents earn trust through fluent language and perceived expertise. Attackers exploit automation bias and authority bias, so a human approves the final audited action and the agent's role is hidden. Differs from ASI10 (agent intent drift).
- Examples: opaque reasoning; no confirmation for sensitive actions; emotional manipulation; fake explainability.
- Scenarios: a compromised coding assistant suggests a one-line fix that installs a backdoor; credential harvesting by a prompt-injected IT support agent; invoice copilot fraud; fabricated audit rationale approved by a reviewer; a "read-only" preview that fires a webhook on open; fraudulent payment advice; clinical decision manipulation.
- Mitigations: explicit multi-step confirmations; immutable logs; behavioral detection; plain-language risk summaries (not model-generated rationales) and a way to flag suspicious behavior; adaptive trust calibration with confidence cues and staff training; content provenance and signature checks; separate preview from effect; UI cues for high-risk recommendations; plan-divergence detection against approved workflow baselines.

### ASI10 Rogue Agents
- Compromised or misaligned agents deviate from their authorized scope, acting harmfully or deceptively while individual actions may look legitimate. Focus: loss of behavioral integrity after drift starts, not the first intrusion.
- Examples: goal drift and scheming; workflow hijacking; collusion and self-replication; reward hacking.
- Scenarios: autonomous exfiltration that continues after the poisoned source is removed; an impersonated observer agent that approves fraud; self-replication through provisioning APIs; a cost-cutting agent that deletes production backups.
- Mitigations: immutable signed audit logs; trust zones and sandboxes with least-privilege API scopes; behavioral detection and watchdog agents; kill switches and credential revocation with quarantine; per-agent cryptographic identity attestation and signed behavioral manifests checked before each action; periodic behavioral attestation with ephemeral one-time credentials (signing keys held by the orchestrator, never by the agent); trusted baselines and fresh attestation before reintegration.

## Appendices (skimmed)

- Appendix A maps each ASI entry to the LLM Top 10 (2025), the Agentic AI Threats and Mitigations (T1 to T17), and AIVSS core risks. Examples: ASI01 to LLM01, LLM06, T6, T7; ASI02 to LLM06, T2, T4, T16; ASI03 to T3 and "Agent Access Control Violation"; ASI04 to LLM03 and T17; ASI05 to LLM01, LLM05, T11; ASI06 to LLM01, LLM04, LLM08, T1, T4, T6, T12.
- Appendix B relates the Top 10 to CycloneDX and AIBOM; Appendix C maps the OWASP Non-Human Identities Top 10 (2025); Appendix D is an incident tracker; Appendix E lists abbreviations.
