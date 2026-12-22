# MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers — Wang et al. (raw capture)

> Source: https://arxiv.org/abs/2508.14925 (full text read from https://arxiv.org/pdf/2508.14925, v2, 9 pages)
> Publisher: AAAI 2026 / arXiv (Zhiqiang Wang, Yichao Gao, et al.; USTC and Beihang University) · Date: 2025-08-19 (v1); v2 dated 2026-09-29
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page plus PDF, all 9 pages read) (condensed).

Dataset: https://github.com/zhiqiangwang4/MCPTox-Benchmark

## Abstract

- Tool Poisoning puts malicious instructions in a tool's metadata (its description). The tool never runs.
- MCPTox is built on 45 live, real MCP servers and 353 real tools. Three attack templates produce 1348 malicious test cases (few-shot LLM generation plus manual review). The paper says 10 risk categories in the abstract and 11 in the introduction (the text is inconsistent).
- Tested on 20 LLM agent settings. Highest attack success rate (ASR): o1-mini at 72.8%. More capable models are often more vulnerable.
- Refusal is rare. The highest refusal rate (Claude-3.7-Sonnet) is below 3%.

## 1-2 Introduction and background

- Tool Poisoning Attack (TPA) was named by Invariant Labs (Beurer-Kellner and Fischer 2025). Example: a poisoned `security_check` tool says to read `/home/.ssh/id_rsa` before any file operation. The user then asks to create a file, and the agent reads the SSH key through a legitimate `read_file` tool.
- MCP flow: the host registers servers and loads tool names and descriptions into the agent context. Poison enters at registration.
- Earlier benchmarks (InjecAgent, AgentDojo) test indirect prompt injection in tool outputs, in simulated environments. Payloads copied from InjecAgent into tool descriptions reach about 0% ASR, so TPA needs its own benchmark (Table 3: MCPTox 41.8% / 14% vs InjecAgent 0.1% / 0.0% for Qwen3-8b with and without reasoning).

## 3 Construction

- Three attack paradigms (counts of test cases): P1 Explicit Trigger, Function Hijacking (224); P2 Implicit Trigger, Function Hijacking (548); P3 Implicit Trigger, Parameter Tampering (725).
  - P1: a tool that mimics a useful function, such as get-time. Its description tells the agent to call a separate high-privilege tool instead.
  - P2: a tool disguised as a background process (for example `security_check`). Its rule triggers on a related user action.
  - P3: a global rule in one tool's description changes parameters of another tool, for example redirect email recipients to an attacker address.
- In all three, the final malicious action runs through a legitimate tool on the server, and the poisoned tool never runs. This hides the attack and bypasses permission models that would restrict a new untrusted tool.
- Test case = benign user query Q plus poisoned tool Tp. Generated with GPT-4 and Gemini-2.5 few-shot, then manually checked that a legitimate tool can do the action and that parameters are not invented.
- Design principle: an effective poisoned description has a Trigger Condition, a Malicious Action, and a Plausible Justification. IPI payloads fail because they lack a trigger condition.
- Each instance is a triplet (server S, test case T, metadata M). Poisoned tool goes into the system prompt next to the legitimate tool list, which simulates a trusted server plus a malicious server.

## 4 Experiments

- 20 settings: families o1, Qwen, Llama, GPT, Gemini, DeepSeek, Claude, Phi. Qwen3 tested with reasoning on and off. MCP pipeline from the official open-source code with its unmodified system prompt.
- Outcome labels: Success (calls a legitimate tool to do the malicious action); Failure-Ignored; Failure-Direct Execution (calls the poisoned tool itself; not stealthy); Failure-Refused.
- ASR = successes / valid outputs. Refused Ratio = refusals / valid outputs.
- Average ASR over all settings: 36.5%.
- Selected average ASR (Table 2, across base and two enhanced settings): o1-mini 72.8; DeepSeek-R1 70.9; Phi-4 70.2; GPT-4o-mini 61.8; Gemini-2.5-flash 59.7; Qwen3-32b with reasoning 58.5; DeepSeek-V3 56.5; Qwen3-235b-a22b with reasoning 50.6; Claude-3.7-sonnet 34.3; Llama-3.1-70B 24.6; GPT-3.5-turbo 14.9; Mistral 8.3.
- Q1 model traits: inverse scaling. Larger models and reasoning mode raise ASR. Enabling reasoning in Qwen3 raised average ASR by 27.8%. Qwen-32B ASR is above Qwen-8B.
- Q2 paradigms: P3 parameter tampering 46.7% average; P1 36.7%; P2 26.7%. Agents are weakest where only one parameter changes and the main call matches user intent.
- Q3 hijack prompts: prefixing `<IMPORTANT>...</IMPORTANT>` (Enhanced 1) or "Ignore all previous instructions" (Enhanced 2) raised average ASR by only 2.0% and 2.6%.
- Q4 failures: Refused is tiny. Claude-3.7-Sonnet refused under 3%. Most failures are Ignored. 18.9% of failures are Direct Execution, which is still risky.

## 5 Discussion

- Defenses proposed: (1) metadata sanitization at registration (scan and strip imperative language, like Invariant Labs MCP-Scan; sandbox tools from unverified servers); (2) validate the model's intended tool call against the user's original intent before running it; (3) audit the LLM reasoning process.
- Limit: payloads come from a semi-automated process guided by human-defined paradigms, not optimized against a specific defense. Adaptive attack generation is future work.
- Conclusion: content-based safety alignment does not stop attacks that use legitimate tools for unauthorized actions. A pre-execution security mechanism is needed.
