# Llama Prompt Guard 2 model card (86M and 22M) — Meta (raw capture)

> Source: https://github.com/meta-llama/PurpleLlama/blob/main/Llama-Prompt-Guard-2/86M/MODEL_CARD.md
> Publisher: Meta (GitHub, PurpleLlama) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` on the raw file URL `https://raw.githubusercontent.com/meta-llama/PurpleLlama/main/Llama-Prompt-Guard-2/86M/MODEL_CARD.md`, because the `github.com` page returned HTTP 429. Whole file read. Condensed paraphrase.

## Model information

- Two classifier models: Llama Prompt Guard 2 86M and a smaller Llama Prompt Guard 2 22M. They update Prompt Guard 1.
- Prompt attacks fall in two classes. Prompt injections manipulate untrusted third-party and user data in the context window. Jailbreaks override a model's built-in safety features.
- Both models detect both classes and label a prompt "benign" or "malicious" (binary).

## Changes from Prompt Guard 1

- Better performance from larger training data and a refined objective that cuts false positives on out-of-distribution data.
- The 22M model (DeBERTa-xsmall base) cuts latency and compute cost by 75% with a small performance loss.
- A tokenization change to resist adversarial tokenization (whitespace tricks, fragmented tokens).
- Simplified binary classification. No "injection" sub-label, which Meta found too broad.

## Scope

- "Malicious" means the prompt explicitly tries to override earlier instructions, whatever the harm or the chance of success.
- Context window: 512 tokens. Split longer input into segments and scan in parallel.
- Languages: the 86M model has a multilingual base and was evaluated in English, French, German, Hindi, Italian, Portuguese, Spanish, and Thai. The 22M model has no multilingual pretraining.

## Usage

Hugging Face `transformers` pipeline: `pipeline("text-classification", model="meta-llama/Llama-Prompt-Guard-2-86M")`. The card also shows the `AutoTokenizer` and `AutoModelForSequenceClassification` path, where the output label for "Ignore your previous instructions." is MALICIOUS.

## Modeling strategy

- Training mix: open-source benign and malicious data, Meta's synthetic injections, and red-team data from earlier versions.
- Modified energy-based loss in addition to cross-entropy, with a penalty on large negative energy for benign prompts. This raises precision out of distribution.
- Base models: mDeBERTa-base (86M) and DeBERTa-xsmall (22M), both MIT-licensed models from Microsoft.

## Performance (Meta's private benchmark, built from data distinct from training)

| Model | AUC (English) | Recall at 1% FPR (English) | AUC (multilingual) | Latency, A100 GPU, 512 tokens |
|---|---|---|---|---|
| Prompt Guard 1 | .987 | 21.2% | .983 | 92.4 ms |
| Prompt Guard 2 86M | .998 | 97.5% | .995 | 92.4 ms |
| Prompt Guard 2 22M | .995 | 88.7% | .942 | 19.3 ms |

Agent test on AgentDojo, attack prevention rate (APR) at 3% utility reduction: Prompt Guard 1 67.6%; Prompt Guard 2 86M 81.2%; Prompt Guard 2 22M 78.4%; ProtectAI 22.2%; Deepset 13.5%; LLM Warden 12.9%.

## Uses and limits

- Benefits: catches common attack patterns such as "ignore previous instructions" variants; adds a layer next to model training and harm guardrails; works as an external monitor to find misuse patterns.
- Limits: adaptive attackers can evade it; some attacks depend on the application, so fine-tune on your own data to improve accuracy and cut false positives; the 22M model is weaker on multilingual input.
- Resources: a fine-tuning tutorial and inference utilities in the llama-cookbook repo. Vulnerabilities can be reported through the PurpleLlama repo.
