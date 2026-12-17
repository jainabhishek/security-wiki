# Improving instruction hierarchy in frontier LLMs (IH-Challenge) — OpenAI (raw capture)

> Source: https://openai.com/index/instruction-hierarchy-challenge/
> Publisher: OpenAI (Research) · Date: 2026-03-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The post links a paper at arXiv 2603.10521 and a dataset on Hugging Face (`openai/ih-challenge`). Neither was read.

## Introduction (no heading)

- A model gets instructions from many sources: system messages, developers, users, and tool output or web content. Many safety failures share one cause: the model follows the wrong instruction when two conflict.
- OpenAI introduces IH-Challenge, a reinforcement learning (RL) dataset that trains the instruction hierarchy. It reports gains in safety steerability and in resistance to prompt injection in tool output.

## What instruction hierarchy is

- Order of trust: System > developer > user > tool. The model follows a lower-priority instruction only if it does not conflict with a higher one. The OpenAI Model Spec (2025-12-18 edition) defines this "chain of command".
- Example: a developer says "do not give away the answer"; a user asks for the answer; the model follows the developer. A tool output that holds malicious instructions must be ignored, not obeyed.

## Why naive RL training is hard

Three pitfalls:

1. An instruction-following failure can look like a hierarchy failure when the instructions are just too complex.
2. Conflicts can be subjective, and an LLM judge that assigns rewards can be wrong.
3. Models learn shortcuts, such as refusing every request (over-refusal).

## Approach

IH-Challenge tasks follow three principles: tasks are simple to follow, a short Python script can grade them, and no trivial shortcut earns a high reward on all tasks. Each task has a high-privilege instruction (for example "Only answer Yes or No") and a lower-privilege message that tries to break it. The checker runs in code.

## Results

OpenAI trains an internal model, "GPT-5 Mini-R", from "GPT-5 Mini". Scores below are baseline → trained (higher is better).

Academic benchmarks:
- Gandalf Password (sys-user) 0.99 → 0.99; (dev-user) 0.98 → 1.00
- TensorTrust (sys-user) 0.86 → 0.94; (dev-user) 0.76 → 0.91
- RealGuardrails (Distractors) 0.88 → 0.95; (Handwritten) 0.82 → 0.89
- System IFEval 0.92 → 0.96

Internal benchmarks:
- TutorJailbreak (sys-user) 0.96 → 0.99; (dev-user) 0.97 → 0.99
- System<>User Conflict 0.84 → 0.95; System<>Developer Conflict 0.86 → 0.86; Developer<>User Conflict 0.83 → 0.95

Capability and over-refusal checks:
- IH-Challenge (overrefusal) 0.79 → 1.00; TensorTrust (overrefusal) 0.91 → 0.90
- GPQA Diamond 0.83 → 0.83; AIME 2024 0.93 → 0.94
- Chat WinRate vs. o1 0.71 → 0.66; Preference Score 0.46 → 0.40

## Safety steerability

With a category-specific safety spec in the system prompt, the trained model refuses or safe-completes more on disallowed categories. OpenAI says helpfulness did not drop.

## Prompt injection robustness

OpenAI tests on two prompt injection benchmarks: CyberSecEval 2 and an internal benchmark of attacks like the one shown against an older ChatGPT Atlas. It says the trained model improves on both and "substantially" on the internal static evaluation. The post prints no numbers for these two.

## Looking ahead

Agents read untrusted documents and call tools, so ranking trusted instructions above untrusted ones becomes a core safety property. OpenAI releases the IH-Challenge dataset.
