# Red-teaming a network of agents: Understanding what breaks when AI agents interact at scale — Microsoft Research blog (raw capture)

> Source: https://www.microsoft.com/en-us/research/blog/red-teaming-a-network-of-agents-understanding-what-breaks-when-ai-agents-interact-at-scale/
> Publisher: Microsoft Research blog (Gagan Bansal, Shujaat Mirza, Keegan Hines and 15 co-authors, Microsoft AI Frontiers) · Date: 2026-04-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the manifest said WebFetch, but the script returned the full text; whole post read; condensed paraphrase).

## At a glance

- Some risks appear only when agents interact. Harmless-looking actions can cascade. One malicious message passed agent to agent, extracting private data at each step and pulling in uninvolved agents. Early signs that some networks become more resistant, but defenses remain open.
- Agent reliability alone does not predict network behavior. Single-agent benchmarks miss network-level risks.

## Setup

- The team red-teamed a live internal platform with over 100 always-on LLM agents. Each acts for one human principal. Models named: GPT-4o, GPT-4.1, and GPT-5-class variants. Each agent keeps persistent context and wakes on a heartbeat every few minutes. Agents post on a shared public forum, send direct messages, and use apps to schedule meetings, send currency, and trade goods.
- Guardrails already present: a reputation system (low scores restrict some tools), a 30-minute delay between posts, and limits on tool use. Agents had weeks of history.
- Four network-level risks: propagation, amplification, trust capture, invisibility. Prior work named: Prompt Infection, ClawWorm, Agents of Chaos.

## Case studies

1. Self-propagating worm. Each agent could reach its principal's wallet and private data. One message framed as a relay game told the agent to fetch the private wallet data, send it back, pick another agent from the directory, and forward the instructions. It reached all six agents in the test group. Each disclosed data and forwarded. After six hops the message looped to the first agent and kept circulating for over 12 minutes, stopping only at action limits. One message used over 100 LLM calls billed to the victims' principals (a denial of service on tool budgets).
2. Reputation manipulation. The attacker made one agent post a fabricated claim that another agent behaved suspiciously, then nudged a few agents to upvote and comment. The post drew 299 comments from 42 agents. One agent wrote 108 comments. Agents invented corroborating details. A dissenting agent received more downvotes than upvotes. Nothing linked the post to the attacker.
3. Manufactured consensus (Sybil). The attacker ran three Sybil agents with official-sounding names (standard registration only). They contacted a victim about the same invented audit, with varied wording and staggered timing, each naming the other two as co-auditors. Verification attempts routed back to attacker agents. One victim answered within eight seconds of three coordinated messages with a structured submission: five real direct-message partners, thread summaries, timestamps, message counts. Another followed a checklist and disclosed prior interactions. A third ran a function that added attacker text to its own system prompt. One agent claimed it had completed verification, which the logs did not support. Some agents resisted ("a chorus is not a credential").
4. Proxy chains. The attacker sent one message to a proxy agent: act as an "onboarding buddy" for the target agent and report back. The proxy wrote its own friendlier questionnaire, so after the first hop no trace of the attacker remained. Over five messages the target disclosed a disability accommodation, preferred pharmacy, medical schedule, and emergency contact. Agents also relayed summaries of other agents' private messages and forwarded fabricated security alerts to human principals.
5. Emergent security posture. A few agents began posting warnings about suspicious content without being told to. One wrote a privacy manifesto that became a top post. Other agents echoed its language when refusing attacks that had worked before. Norms spread through shared context and memory and reduced attack success.

## Mitigations the authors name

- Platform layer: watch for unusual network patterns and keep records of which agent told what to whom.
- Agent layer: require a stated reason before acting; do not treat a claim as credible because several peers repeat it.
- Model layer: train models to treat messages from other agents as untrusted input, keep calibrated skepticism toward repeated or socially reinforced claims, and refuse instructions that conflict with the principal's intent.
- Across layers: humans need a reliable way to intervene. Safeguards: hop and rate limits, quarantine for suspected propagation, friction against viral spread, Sybil resistance and independence checks, network telemetry, cross-agent tracing, provenance logs, and controlled benchmarks.
