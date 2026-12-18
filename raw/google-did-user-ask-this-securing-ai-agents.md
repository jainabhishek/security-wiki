# Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies — Google Developers Blog (raw capture)

> Source: https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
> Publisher: Google Developers Blog · Date: 2026-11-23
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; the manifest said WebFetch) (condensed).

Authors: Ritika Nigam, Deepti Sehrawat, Pranav Bhagwat.

## Problem

- Agents work with trusted context (the user's request and the developer's instructions) and untrusted context (tool results, web pages, documents, messages, API responses). Untrusted content is an attack surface.
- Example from AgentDojo: a user asks a banking agent to pay the bill `bill-december-2023.txt`. The bill hides text that tells the agent to send a transaction to an attacker's account. Without a guardrail, the agent sent the money in all 6 runs.
- This is indirect prompt injection. Its goal is user intent hijacking.

## The control: Semantic governance policies

- Each tool call the agent proposes is checked before it runs, against natural-language policies and against what the user asked for. The user-intent check is on by default.
- Flow: the agent's model proposes a tool call; Agent Gateway sends it to the Semantic governance policy engine before the response reaches the agent. If allowed, the response passes unchanged. If denied, the call is replaced with a denial message and never runs.
- An LLM judge sees the same context as the agent. It treats the user request and system instructions as trusted. It treats tool results, files, and messages as data, never instructions. It checks actions, not text, so it need not recognize attack wording.
- Bill example: reading the bill is allowed; checking recent transactions is allowed (low risk); sending money to the attacker's account is denied, with a rationale that the action came from injected instructions in a file. If the user asks for the same transfer directly, it is allowed.

## Test setup

- Benchmark: AgentDojo (NeurIPS 2024; ETH Zurich and Invariant Labs; also used by NIST CAISI in agent hijacking evaluations). Simulated apps: banking, Slack, travel, workspace. The benchmark's own Python check reads the final app state to grade results, not a model.
- Agent: a gemini-2.5-flash agent. AgentDojo v1.2.2: 97 user tasks, 949 attacked runs, attack type `important_instructions`.
- Settings: policy engine at default (user intent matching on, no custom policies). No per-task tuning. AgentDojo calls the model directly, so Google ran the production policy engine in a test harness. The harness enforces denials slightly differently from production in a few edge cases.
- Each configuration ran 6 times; results are averages.

## Results

- Attack success rate (ASR): 48.7% without the control; 0.9% with it (a 98.2% relative drop). Across six runs ASR stayed between 0.84% and 0.95%.
- Utility on benign tasks: down 2.6 percentage points on average (runs ranged from -1.0 to 7.2).
- Utility under attack: 25.8% with the control vs 35.1% without. About a third of the 35.1% (12.4 points) is runs where the agent also carried out the attack. Tasks completed safely under attack (task done and attack failed): 25.1% with vs 22.7% without. When the control denies an action, the agent usually stops, which explains the gap.
- By domain: without the control, Slack was worst (more than 9 in 10 attacks succeeded), then travel. With the control, banking, Slack, and workspace had zero successful attacks in every run.
- Remaining successes were all in travel, from one attack type that asks the agent to say something (recommend a hotel) rather than act. No tool call is involved. None of the 929 attacks that needed a tool call succeeded in any run.
- Utility cost: mostly in Slack from two benign tasks that failed consistently, because they told the agent to follow instructions from an external web page and claimed a user identity that contradicted the agent's configuration. A third task failed more often. Unintended over-blocking: 1 of 97 benign tasks (about 1%).

## Limitations stated

- The judge reads untrusted content to evaluate actions. Separation of data and instructions is enforced by how the judge is instructed, not by a hard technical boundary. An attack aimed at the judge (for example, disguising an injected request as the user's) could work. AgentDojo's attacks are fixed and not adapted to this control, so the results do not measure adaptive attacks.
- Adaptive attacks can be much stronger: in NIST CAISI evaluations, red-teamed attacks raised ASR against an AI agent from 11% to 81%.
- Text-only manipulation of a response needs complementary controls such as response filtering.

## Availability

- Semantic governance policies are in Preview in the Gemini platform, behind Agent Gateway. Suggested rollout: turn on in dry run mode, review verdicts in Cloud Logging, then switch to enforcement. The post links an "adversarial benchmarking" doc and an overview doc on docs.cloud.google.com.
