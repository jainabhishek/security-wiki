# NIST AI 100-2 E2025: Adversarial Machine Learning, a Taxonomy and Terminology of Attacks and Mitigations — NIST (raw capture)

> Source: https://csrc.nist.gov/pubs/ai/100/2/e2025/final (landing page) and https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf (full PDF)
> Publisher: NIST (Trustworthy and Responsible AI) · Date: 2025-03 (final 2025-03-24)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the landing page and the PDF (condensed paraphrase).
> Pages read: the abstract and executive summary (pp. xii-xiii); the GenAI taxonomy intro and the agent description (Sec. 3.1.1); Sec. 3.3.3 (direct prompting mitigations); Sec. 3.4 to 3.6 (indirect injection, agents, benchmarks); Sec. 4.1 (challenges). The predictive AI sections (Sec. 2: evasion, poisoning, privacy) and the supply chain and glossary sections were skimmed only. The PDF has about 150 pages.

Authors: Apostol Vassilev (NIST), Alina Oprea (Northeastern), Alie Fordyce and Hyrum Anderson (Cisco), Xander Davies (UK AI Security Institute), Maia Hamin (US AI Safety Institute). Landing page notes: a corrected PDF was uploaded on 2025-04-01. A 2025-06-03 planning note says an error exists on page x and lists future updates. A related draft, SP 2400-102 E2026, exists.

## Abstract and executive summary (paraphrase)

- The report gives a taxonomy and terminology for adversarial machine learning (AML). It splits the field into predictive AI and generative AI (GenAI).
- Attacks are classified by: AI system type, stage of the ML life cycle, attacker goal (the system property they break), attacker capabilities and access, and attacker knowledge.
- It uses the concepts of security, resilience, and robustness from the NIST AI RMF. It makes no recommendation on acceptable risk, because that depends on the setting.
- It lists mitigations and states where they fall short. The goal is a common language for later standards and practice guides.

## 3.1 GenAI attack classification (selected)

- Four ways a GenAI system takes in data: (1) in-context instructions and system prompts; (2) runtime data from third parties (retrieval-augmented generation, RAG); (3) output handling, where output is used downstream; (4) agents.
- An agent iteratively processes LLM output, calls tools, and feeds results back as context. Adversarial inputs in that context can hijack the agent into attacker-chosen actions.

## 3.3.3 Mitigations for direct prompt injection

Across the deployment life cycle:
- Training: safety training in pre-training and post-training, adversarial training.
- Evaluation: automated vulnerability tests, expert red teaming, bug bounties. NIST warns that evaluations can understate risk from actors with more time or luck, and they capture one moment in time. Continuous evaluation after deployment helps.
- Deployment: prompt formatting (for example XML tags around user input); detecting and ending harmful interactions with classifier models (these can themselves be attacked and can fail in the same way as the main model); prompt stealing detection; input modification (paraphrase, retokenize); SmoothLLM (aggregate output over perturbed prompts, at cost and quality loss); monitoring and response (log, ban, fix); usage restrictions (limit parameters such as temperature or logit bias, limit queries).

## 3.4 Indirect prompt injection (NISTAML.015)

- Cause: GenAI models combine the data channel and the instruction channel. Attackers who control a resource that the system reads can inject prompts remotely. A third party mounts the attack, and often the primary user is the victim.
- Violations: availability (NISTAML.016): time-consuming tasks, disabling APIs, disruptive output such as homoglyphs or `<|endoftext|>`.
- Integrity (NISTAML.027): jailbreaks via resources, Neural Exec triggers, knowledge base poisoning (PoisonedRAG, Phantom), injection hiding (invisible text, multi-stage, Base64), self-propagating injections (email worms).
- Privacy: compromising connected resources (NISTAML.039), such as forwarding email to an attacker; exfiltrating via an attacker-controlled URL; leaking via markdown image rendering (NISTAML.036).
- Mitigations: training for hierarchical trust, task-specific fine-tuning, detection, input filtering of third-party data, spotlighting, telling the model to ignore instructions in untrusted data. NIST says current mitigations do not give full protection. Designers should assume injection is possible and use several LLMs with different permissions, or let models touch untrusted sources only through well-defined interfaces.

## 3.5 Security of agents

- An agent is a system that prompts a model iteratively, runs the chosen functions, and feeds results back. Agents may use web browsing, code interpreters, memory, and planning.
- Agents inherit direct and indirect injection risks. Because they act with tools, a hijack can run arbitrary code or exfiltrate data. NIST says agent-specific security research is still early.

## 3.6 Benchmarks named

JailbreakBench, AdvBench, HarmBench, StrongREJECT, AgentHarm, Do-Not-Answer, TrustLLM, AgentDojo (tool-output hijacking of agents), and the tools Garak and PyRIT.

## 4.1 Key challenges

- Trade-offs between accuracy, robustness, fairness, and explainability (Pareto front). Optimizing accuracy alone tends to lower robustness.
- Theoretical limits: no theoretically secure ML algorithms for many tasks, so mitigations are "ad hoc and fallible". Detecting adversarial examples is as hard as robust classification (Tramer).
- Evaluation of mitigations is hard to do rigorously.
