# Agents are your newest insiders. Security must move at their speed. — Microsoft Security Blog (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/
> Publisher: Microsoft Security Blog (Nadim Abdo, Corporate Vice President, Identity and Network Access) · Date: 2026-10-19
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the manifest said WebFetch, but the script returned the full text; whole post read; condensed paraphrase). A page note says Microsoft Perception became generally available (Ignite 2026 post of 2026-11-17).

## Thesis

- Agents help write code, research, analyze revenue, and process expenses, and they need access to company data, tools, and other agents. That access brings insider risk. The post says agents are not inherently malicious, but they can make mistakes, be manipulated, or be compromised, and they can run continuously at machine speed.
- The post cites Satya Nadella: separate the supply of intelligence from authority over it. Do not ask a model to be its own security authority. Controls on access, actions, and whether to keep running must sit outside the model. Quote (under 15 words): "enables us to trust the model least".
- Principle: surround non-deterministic intelligence with deterministic controls, independent evidence, and containment boundaries. Assume an agent can fail or be compromised.

## Four continuous responsibilities

1. Know which agents exist, who owns them, why, and what they do.
2. Contain what each agent can access and do before it acts.
3. Protect the data, tools, runtime, and systems in the agent's path.
4. Adapt protection as behavior, context, and risk change.

Worked example: an expense-approval agent that reads submissions, checks policy, and approves routine reimbursements. It should not inherit the sponsoring employee's permissions. On a prompt injection or an out-of-task action, the system responds in proportion: keep reads, block writes, narrow resources, require provable human approval, or isolate and stop it.

## Know and identify

- Microsoft's discovery extends to 35 more types of local agents, 60 supported local agents in total, including Claude Code, OpenAI Codex, and GitHub Copilot. They go into one registry.
- Every agent gets a first-class identity, distinct from its user. Microsoft Entra Agent ID adds identity types for local and previously unknown agents found by sensors. Identity anchors attribution, ownership, lifecycle, risk, permissions, and policy.

## Contain

- Runtime: run the model and harness in a controlled environment, such as Microsoft Execution Container (MXC), with policy-controlled resource access and an enforcement boundary outside the agent's reach. A compromised agent should not be able to disable the controls watching it.
- Action space: an agent should not call any tool, API, MCP server, resource, or agent it can find. Local, network, and data controls must mediate those paths and understand content sensitivity and provenance, including whether untrusted data may be steering the agent.
- Least privilege: an agent starts with no authority and gets only what the approved task needs, for as long as it needs. New "Dynamic Permissions": organization policy sets the outer boundary (an agent cannot obtain authority its user lacks); permissions are task-scoped, time-bound, and removed when the task ends; high-impact actions can need verified human approval.

## Adapt

- Dynamic Agent Risk: a continuous risk value from identity, data, endpoint, cloud, network, runtime, and agent activity signals, including configuration, reachable resources, potential impact, and drift from intent.
- Dynamic Conditional Access: extends Entra Conditional Access to agents. Graduated responses: reduce permissions, keep reads and block writes, narrow data and resources, restrict network paths, shorten or revoke time-bound access, require provable human approval, isolate the runtime, or stop.
- Guardian Agents and Playbooks in Project Perception: agents that investigate and contain at machine speed, inside boundaries that people set (policy, approval boundaries, delegation rules).
- A quote from Terrell Cox (Deputy CISO) says Microsoft already operates with hundreds of thousands of agents as "Customer Zero".
- Model transparency: chain-of-thought and other model-level signals feed risk scoring, but the model cannot be its own security boundary.

## Closing

- Goal: systems that stay secure even when the model is not. Models supply intelligence; people and organizations keep authority; independent controls establish identity, limit privilege, protect data, preserve evidence, and contain unsafe action.
