---
title: "Disrupting malicious uses of AI: October 2025 (OpenAI)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ben Nimmo, Kimo Bumanglag, Michael Flossman, Nathaniel Hartley, Jack Stubbs, Albert Zhang
date: 2025-10-07
source_url: https://openai.com/global-affairs/disrupting-malicious-uses-of-ai-october-2025/
source_path: raw/openai-disrupting-malicious-uses-ai-october-2025.md
source_id: S405
publisher: OpenAI
evidence: advisory
edition: October 2025 report (37-page PDF)
tags: [openai, threat-report, malware, phishing, c2, dprk, china, scams]
---

# Disrupting malicious uses of AI: October 2025 (OpenAI)

> OpenAI's October 2025 threat report. It contains three cyber cases in which actors asked ChatGPT for malware and phishing help, and OpenAI says they gained no new offensive capability.

## Summary

OpenAI reports it has disrupted over 40 networks since February 2024. The report's three cyber cases are a Russian-speaking malware developer, Korean-language operators with overlap to North Korean reporting, and a Chinese-language phishing group that overlaps UTA0388 and UNK_DROPPITCH. In each case the model refused direct malware requests, and actors asked for ordinary building blocks. OpenAI says it saw no new tactics and no new capability. OpenAI's own safeguards and accounts are the data source, so these are the vendor's findings. It could not check any off-platform activity. This capture read the executive summary and the cyber cases in full and the rest in part.

## Key points

- Trend: actors add AI to existing workflows and use more than one model (for example ChatGPT for phishing and malware, DeepSeek for automation research).
- Russian-speaking case: shellcode conversion, in-memory loaders, crypters, credential and cookie theft (DPAPI, AES-GCM), clipboard hijack, Telegram exfiltration helpers, RAT parts. The model refused direct exploit and keylogger requests.
- Korean-language case: API hooking, reflective DLL loading, Chrome/Edge credential extraction, crypto-themed phishing, reCAPTCHA clones, GitHub-based C2 overlap with a Trellix report. OpenAI makes no independent attribution.
- Chinese-language case: Go and PowerShell C2 with AES-GCM, `wss://` moves, disabled certificate checks in tests, nuclei and fscan use, multilingual phishing. The actor used a static AES key.
- OpenAI says: "no evidence" of novel offensive capability. The model sped up language, glue code, and iteration.
- OpenAI maps activity to "LLM ATT&CK" categories (it does not name the owner of that framework).
- Scam model: ping (contact), zing (emotion), sting (extract). OpenAI estimates ChatGPT helps spot scams up to three times as often as it is used for scams.

## Practical takeaways

- Expect phishing from AI-assisted actors to be fluent in the target's language. Do not rely on poor grammar as a signal.
- Watch for the behaviors in the cases: browser credential and cookie theft (DPAPI), in-memory loaders, and GitHub or cloud storage used for staging and C2. Add endpoint and egress detections for them.
- Protect browser-stored sessions: short session lifetimes, device-bound tokens, and no long-lived secrets in browsers (see [[secrets-management]]).
- Monitor developer-platform abuse: GitHub raw content and token handling appear in the Korean-language case. Review GitHub audit logs for odd token use.

## Entities

[[openai]], [[github]].

## Concepts

[[ai-cyber-capability-and-misuse]], [[incident-response]], [[secrets-management]], [[ai-red-teaming]].

## Notable claims & data

- "Over 40 networks" disrupted since February 2024 is OpenAI's count.
- OpenAI says its models gave no novel capability. The data is OpenAI's view of account activity. It cannot see use off its platform.
- The Korean-language case notes overlap with a Trellix report. OpenAI says it cannot attribute to a state by itself.
- Other vendors publish parallel threat reports; compare them in Connections.

## Connections

Earlier in the series than [[openai-disrupting-malicious-uses-ai-february-2026]]. Indexed by [[openai-disrupting-malicious-uses-ai]]. Parallel reports: [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]], [[anthropic-detecting-countering-misuse-ai-september-2026]], [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]], [[anthropic-mapping-ai-enabled-cyber-threats]].
