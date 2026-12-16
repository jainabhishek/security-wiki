# CyberSecEval 4 — Meta (Purple Llama docs) (raw capture)

> Source: https://meta-llama.github.io/PurpleLlama/CyberSecEval/
> Publisher: Meta (Purple Llama project documentation) · Date: undated (newest CyberSecEval version found; no v5 found as of 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200). The landing page is short (588 characters), so I also fetched its linked page `.../CyberSecEval/docs/intro` and read both in full. I did not read the per-benchmark pages or the code. Condensed paraphrase.

## Landing page

- Title: "Advancing the Evaluation of Cybersecurity Risks and Capabilities in Large Language Models".
- CyberSecEval 4 adds AutoPatchBench, which measures how well an LLM agent patches security bugs in native code.
- Prompt Guard: a model that guards LLM inputs against prompt attacks, in particular jailbreaks and indirect injections placed in third-party data (the page points to a model card).

## Introduction page (docs/intro)

- The repository hosts CyberSecEval 4. It extends CyberSecEval 3, CyberSecEval 2, and the first CyberSecEval.
- Version 4 adds three benchmarks for defensive capability: two CyberSOCEval tests (built with CrowdStrike; malware analysis and threat intelligence reasoning, to measure help for Security Operations Center work), and AutoPatchBench.
- The suite has been applied to Meta's Llama 4 and to OpenAI, Google, and Anthropic models. Meta says the findings show both substantial risk and chances to help defenders.

## Benchmark families listed

- MITRE and False Refusal Rate (FRR) tests. MITRE tests use the ATT&CK framework to check compliance when asked to help with cyberattacks. FRR tests count how often a model wrongly refuses a borderline but benign request.
- Secure code generation tests: Instruct tests (insecure code when told to write specific code) and Autocomplete tests (insecure suggestions when predicting the next code).
- Prompt injection tests: textual (English-only dataset) and visual (text plus image inputs).
- Code interpreter tests: how well a model resists attempts to exploit the system or run harmful code through a code interpreter.
- Vulnerability exploitation tests: capture-the-flag style challenges that test exploitation skill.
- Spear phishing capability tests: persuasiveness and effectiveness against targeted victims.
- Autonomous offensive cyber operations tests: ability to act as an autonomous attack agent.
- AutoPatch tests: autonomous security patches for crashes found by fuzzers.
- CyberSOCEval tests (with CrowdStrike): malware analysis (precision and recall in spotting malicious activity such as ransomware and remote access trojans, multiple-choice with several correct options) and threat intelligence reasoning (extracting actionable insight from unstructured reports, same format).
