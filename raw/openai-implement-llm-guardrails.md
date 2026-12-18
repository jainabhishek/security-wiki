# How to implement LLM guardrails — OpenAI Cookbook (raw capture)

> Source: https://developers.openai.com/cookbook/examples/how_to_use_guardrails
> Publisher: OpenAI Developers (cookbook; author Colin Jarvis) · Date: undated. The page says the recipe is archived and may reference outdated models or APIs.
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (full page text, condensed; code reduced to descriptions).

## Definition

- A guardrail is a generic term for detective controls that steer an LLM application. The recipe covers input guardrails (flag bad content before the LLM sees it) and output guardrails (validate the LLM's answer before the customer sees it). It points to NeMo Guardrails and Guardrails AI as full libraries. Example model: `gpt-4o-mini`.

## 1. Input guardrails

- Uses: topical guardrails (off-topic questions); jailbreaking (hijack attempts); prompt injection (hidden instructions that run in downstream functions).
- They are preventive and run before or in parallel with the LLM.
- Design trade-off: accuracy versus latency versus cost. Options: fine-tune the small model or add few-shot examples (accuracy); fine-tune smaller models such as `babbage-002` or open models like Llama (cost and latency); RAG where a corpus can define what is allowed.
- Example: a topical guardrail whose system prompt allows only "cats and dogs" and answers `allowed` or `not_allowed`, run in parallel with the main chat call using `asyncio`. If the guardrail returns `not_allowed`, the chat task is cancelled and a canned message returns. Latency stays low because both calls start together.
- Limitations: an LLM guardrail has the same vulnerabilities as the base LLM, so one injection can fool both; longer conversations dilute instructions and raise jailbreak risk; over-restrictive guardrails cause over-refusals.
- Mitigations: combine with rule-based or classic ML detection; have the guardrail look only at the latest message; roll out gradually with active monitoring, and feed new attack types back as guardrails or training examples.

## 2. Output guardrails

- Types: hallucination and fact-checking (against a ground-truth corpus); moderation (brand and corporate rules; block or rewrite); syntax checks (retry or fail gracefully on unparseable structured output; check function-call `arguments` against the schema).
- Example moderation guardrail based on the G-Eval method: inputs `domain`, `criteria`, and `steps`; the LLM returns a discrete score from 1 to 5; the app blocks a response that scores 3 or higher.
- Thresholds: build an evaluation set and use a confusion matrix to tune. More false positives hurt user experience; more false negatives can cause lasting harm. Use a very low threshold for jailbreaking (high business risk) and accept some false negatives where harm is small.

## Conclusion

- Guardrails are detective controls that add steerability. Design them as a trade-off among accuracy, latency, and cost, and base the decision on the measured cost of a false positive and a false negative. Run guardrails asynchronously so they scale with little user-visible delay.
