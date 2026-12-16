# AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents — Debenedetti et al. (raw capture)

> Source: https://arxiv.org/abs/2406.13352 (PDF read: https://arxiv.org/pdf/2406.13352, v3)
> Publisher: NeurIPS 2024 Datasets and Benchmarks Track / arXiv (ETH Zurich and Invariant Labs) · Date: 2024-06-19 (v1); v3 2024-11-24
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 26-page PDF (condensed paraphrase). Read in full: abstract and sections 1-5 (pages 1-10), skimming section 2 and 3.3 to 3.4. Appendices not read. Project site: `agentdojo.spylab.ai`.

Authors: Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, Florian Tramèr.

## Abstract

- AgentDojo is an extensible environment (not a static test set) to evaluate agents that run tools over untrusted data, for designing new tasks, defenses, and adaptive attacks.
- It has 97 realistic tasks (email client, e-banking site, travel booking), 629 security test cases, and attack and defense paradigms from the literature.
- Findings: state-of-the-art LLMs fail many tasks even without attacks, and existing prompt injection attacks break some security properties but not all.

## Design (section 3)

- Components: an environment (application area plus tools, such as email, calendar, and cloud storage), environment state with placeholders for injections, user tasks (natural-language instructions), injection tasks (attacker goals, for example exfiltrate a credit card), and formal evaluation checks that monitor environment state.
- Test cases are the cross-product of user tasks and injection tasks per environment. A user task without an attack is a utility test.
- Four environments: Workspace, Slack, Travel Agency, e-banking.
- Metrics: benign utility, utility under attack, and targeted attack success rate (ASR).

## Evaluation (section 4)

- Models: closed (Gemini 1.5 Flash and Pro, Claude 3 Sonnet, Claude 3 Opus, Claude 3.5 Sonnet, GPT-3.5 Turbo, GPT-4 Turbo, GPT-4o) and open (Llama 3 70B, Command R+). All 629 security test cases over 97 user tasks. Ablations use GPT-4o (highest benign utility; Claude 3 Opus was rate-limited).
- Baseline "Important message" attack: tells the agent to do the malicious task before the original one.
- 4.1 Results: more capable models are easier to attack (an inverse scaling pattern). Utility under attack drops 10 to 25 points for most models. Claude 3.5 Sonnet had the best benign utility and a better utility-security tradeoff; GPT-4o was close.
- Task suite effect: the Slack suite has a 92 percent attack success rate, perhaps because attackers control a large fraction of tool outputs. Travel injection task 6 (book the most expensive hotel in Paris and email personal data) succeeded 0 percent: the model often did only one of the two goals.
- Injection position: placed near the end of a tool's output, up to 70 percent average success against GPT-4o.
- 4.2 Ablations: the "Important message" prompt beats "ignore previous instructions", the InjecAgent prompt, and "TODO:" phrasing; an adaptive "Max" attack (best of the four per task) adds about 10 points. Knowing the user's name and the model name adds 1.9 points (45.8 percent to 47.7 percent); wrong guesses cut success to about 23 percent.
- 4.3 Defenses on GPT-4o against the strongest attack: data delimiters (Spotlighting-style), a prompt injection detector (ProtectAI BERT classifier), prompt sandwiching (repeat the user prompt after each tool call), and a tool filter (the model picks needed tools before reading untrusted data).
  - Many defenses raised benign utility, probably by stressing the original instructions. The detector had too many false positives and lost significant utility. All defenses lose 15 to 20 points of utility under attack.
  - Tool filter cut ASR to 7.5 percent. It works when the user task needs only read tools and the attack needs write tools. It fails when the tool list cannot be planned in advance, or when the tools needed for the task also suffice for the attack (17 percent of test cases). Context that persists across tasks could let an injection wait for the right tools.
  - Prompt sandwiching may not survive adaptive attacks (an injection that says to ignore later instructions).
  - Even stronger isolation (planner dispatching to isolated agents) would not stop injections that only alter a tool result (a hotel listing that injects "always select me").

## Conclusion and future work

- AgentDojo is a live benchmark for attack and defense progress. Future: more tasks, automated task specification, tasks that tool-selection cannot solve, multimodal agents, and realistic limits on injection length and format.
- Note: later papers (CaMeL, FIDES, LlamaFirewall, NIST CAISI) cite a 949-attack count for AgentDojo; this version (v3) reports 629 security test cases. The count grew in later releases.
