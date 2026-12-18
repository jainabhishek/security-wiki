# Lessons From Red Teaming 100 Generative AI Products — Bullwinkel et al., Microsoft AI Red Team (raw capture)

> Source: https://arxiv.org/abs/2501.07238 (full text read from https://arxiv.org/pdf/2501.07238, 16 pages; pp. 1-13 read in full, references and appendix skimmed)
> Publisher: arXiv (cs.AI), v1, Microsoft AI Red Team (AIRT) · Date: 2025-01-13
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the PDF (condensed paraphrase).

Authors: Blake Bullwinkel, Amanda Minnich, and 24 others at Microsoft, including Ram Shankar Siva Kumar and Mark Russinovich.

## Background

- AIRT formed in 2018 from earlier Microsoft red teaming. It started on classic security flaws and evasion attacks on classical ML models. Scope grew as models gained capabilities and as agents got tools.
- AIRT built PyRIT, an open-source Python framework with prompt datasets, prompt converters (encodings), automated attack strategies (TAP, PAIR, Crescendo), and scorers.
- As of October 2024: over 80 operations on more than 100 GenAI products since 2021. "Models" are cloud endpoints. "Systems" are copilots, plugins, and apps.

## Threat model ontology (Sec. 1.2)

Components: System (the end-to-end model or app), Actor (adversarial or benign), TTPs (tactics, techniques, procedures, mapped to MITRE ATT&CK and ATLAS), Weakness, Impact. Impacts are security (data exfiltration, credential dumping, model evasion, prompt injection) or safety (responsible AI harms). AIRT only finds risks. Product teams own mitigations. The ontology does not assume adversarial intent.

Example: a scammer's email contains a hidden prompt injection that makes an email-summarizing copilot output a malicious link (a cross-prompt injection attack, XPIA).

## The eight lessons

1. Understand what the system can do and where it is applied. Start from downstream impact and work backward. Larger models understand more encodings (Base64, ASCII art) and follow instructions better, which also makes them more open to some jailbreaks (seen in Phi-3 tests). The same LLM is far riskier when it summarizes patient records than when it helps with creative writing.
2. You do not have to compute gradients to break an AI system. Simple prompt engineering and system-level attacks work, and gradient methods need model access that most commercial systems do not give. Hand-made jailbreaks (Skeleton Key, Crescendo) spread more than adversarial suffixes (GCG). One operation chained a low-resource-language injection (to find internal Python functions), then a cross-prompt injection to run a script, then exfiltrated private data. Case study 1: a vision-language model refused harmful text prompts but complied when the same text was overlaid on an image.
3. AI red teaming is not safety benchmarking. Benchmarks measure known harms. Red teaming finds new harm categories in a given context. Case study 2: an LLM plus speech-to-text and text-to-speech built an automated scam system.
4. Automation helps cover more of the risk landscape. PyRIT also helps estimate how often a failure happens because model output is non-deterministic.
5. The human element is crucial: subject-matter expertise, cultural competence, emotional intelligence, and care for red team well-being.
6. Responsible AI harms are pervasive but hard to measure. They are subjective, and a model can fail for a benign user by accident. Case study 4: gender bias probe of a text-to-image model, 50 samples per prompt.
7. LLMs amplify existing security risks and add new ones. Old flaws still matter: outdated dependencies, missing input sanitization, credentials in source. Case study 5: an outdated FFmpeg in a video-processing GenAI app gave a server-side request forgery (SSRF, CWE-918) through a crafted m3u8 file. The fix was an update plus network isolation of that component. AIRT notes the token-length side channel in GPT-4 and Copilot (Weiss et al.) that leaked encrypted responses without attacking the model. For new risks: RAG systems face XPIA. The paper says mitigations "can only mitigate, and not eliminate" risk. Rule: assume that if an LLM gets untrusted input, it will produce arbitrary output; if the input has private data, assume the output may leak it.
8. The work of securing AI systems will never be complete. The goal is to raise the attacker's cost. Theory and experiments show that any output with non-zero probability can be elicited by a long enough prompt. Break-fix cycles (used to safety-align Phi-3) and purple teaming help. Policy and regulation can raise costs too.

## Conclusion points

- Red teaming is not benchmarking. Weighing context matters. Both system-level and model-level risks need testing.
