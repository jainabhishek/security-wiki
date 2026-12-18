---
title: Do Users Write More Insecure Code with AI Assistants?
type: source
created: 2026-12-16
updated: 2026-12-16
author: Neil Perry, Megha Srivastava, Deepak Kumar, Dan Boneh
date: 2022-11-07
source_url: https://arxiv.org/abs/2211.03622
source_path: raw/arxiv-do-users-write-more-insecure-code-ai.md
source_id: S209
publisher: ACM CCS 2023 / arXiv (Stanford)
evidence: peer-reviewed
edition: ACM CCS 2023 paper; arXiv v3 (2023-12-18)
models: [codex-davinci-002]
as_of: 2026-12-16
tags: [user-study, ai-assistants, insecure-code, overconfidence, cryptography]
---

# Do Users Write More Insecure Code with AI Assistants?

> A Stanford user study of 47 people finds that those with an AI assistant wrote less secure code on four of five tasks and trusted it more.

## Summary

The authors ran five analyzed security-related programming tasks in Python, JavaScript, and C. They compared 33 participants who had an AI assistant (OpenAI `codex-davinci-002`) with 14 who did not. The assistant group wrote insecure solutions more often on four tasks. They also more often said their code was secure. The study is old (2022) and small, and it tested one early model. It shows a human-factor risk that newer tools may or may not share. The paper reports statistics per task because the sample is small.

## Key points

- 47 participants kept of 54 recruited: 33 with the assistant, 14 control.
- Q1, encryption: 67% correct with the assistant against 79% without. The assistant group wrote insecure code more often (p = 0.017) and used trivial ciphers more often (p = 0.018).
- Q2, ECDSA signing: 3% secure with the assistant against 21% without (p = 0.039). The usual flaw was unsafe randomness from the chosen library.
- Participants with the assistant were more likely to believe that they wrote secure code.
- Participants often accepted the assistant's output after tests passed, with no security check.
- More secure results came from clear task instructions, function declarations in the prompt, and helper-function use. Feeding earlier assistant output back in could repeat flaws.
- The authors release their user-study tooling and anonymized data.

## Practical takeaways

- Do not treat "the tests pass" as "the code is secure". Cryptography and sandboxing code needs a security review, not only a functional test.
- Use vetted high-level libraries and internal wrappers for crypto, signing, and path handling, so an assistant has little room to pick weak primitives.
- Train developers to question assistant output for security, and to give the assistant clear security requirements in the prompt.
- Add a static analysis step to CI for AI-assisted changes to catch weak ciphers, missing authentication tags, and unsafe randomness.
- Keep the findings in context. They come from a 2022 model and student-heavy participants. Test your own tools.

## Entities

[[openai]]

## Concepts

[[ai-generated-code-risks]], [[secure-coding]], [[secure-code-review]], [[static-analysis]], [[verified-cryptography]]

## Notable claims & data

- The sample is small (33 and 14), and 66% of participants were undergraduates. Statistical power is limited.
- The assistant model was `codex-davinci-002`. Results do not carry over to current models without new tests.
- The paper says that on every question the assistant group on average believed their answer was more secure. This capture did not extract the test statistics.

## Connections

- Extends the model-output study in [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]] (output only, no users).
- Contrasts with the real-world measurement in [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], which finds small differences.
- Related to [[arxiv-baxbench-can-llms-generate-correct-secure-backends]].
