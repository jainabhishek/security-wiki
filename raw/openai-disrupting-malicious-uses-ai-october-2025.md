# Disrupting malicious uses of AI: October 2025 — OpenAI (raw capture)

> Source: https://openai.com/global-affairs/disrupting-malicious-uses-of-ai-october-2025/ (landing page); report PDF: https://cdn.openai.com/threat-intelligence-reports/7d662b68-952f-4dfd-a2f2-fe55b041cc4a/disrupting-malicious-uses-of-ai-october-2025.pdf
> Pages read: the landing page and the 37-page PDF text. Executive summary and the three cyber cases (pages 3 to 17) read in full; scam, PRC, and covert-IO cases (pages 18 to 36) read only in part.
> Publisher: OpenAI (authors: Ben Nimmo, Kimo Bumanglag, Michael Flossman, Nathaniel Hartley, Jack Stubbs, Albert Zhang) · Date: 2025-10-07
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Executive summary

- OpenAI says that since February 2024 it has disrupted and reported over 40 networks that broke its usage policies.
- Trends it reports: threat actors build AI into old workflows, not new ones; they use several models (for example a Chinese-language cluster that used ChatGPT for phishing and malware help and researched automation with DeepSeek); they adapt (one scam network asked the model to remove em-dashes); PRC-linked accounts asked for work proposals for social media monitoring systems; and much activity sits in a "gray zone" of dual-use requests (translating, modifying code, building a site). OpenAI looks at behavior patterns, not single prompts.
- Cyber finding: the observed cyber activity matches known tradecraft. OpenAI found no evidence of new tactics or of novel offensive capability from its models. The models refused clearly malicious requests; actors asked for harmless-looking building blocks and likely joined them off platform.
- Scam finding: OpenAI estimates ChatGPT is used to identify scams up to three times more often than to run scams.

## Cyber case 1: Russian-speaking malware tooling (vibe-coded RAT)

- Accounts tied to Russian-speaking criminal groups (seen posting in a Telegram channel) tried to build and refine a remote-access trojan, credential stealers, and evasion features. One operator ran several accounts with proxy and ephemeral hosting.
- The model refused direct malicious requests. Actors asked for building blocks: converting executables to shellcode, in-memory loaders, parsing browser credentials, obfuscation and "crypter" padding, clipboard monitoring, simple exfiltration helpers (a Telegram bot uploader, archive-and-ship scripts), Win32/PE and DPAPI / AES-GCM cookie handling, Chrome DevTools Protocol automation.
- Outputs reported: in-memory execution and shellcode loaders; UAC, SmartScreen, and Mark-of-the-Web bypass attempts; app-bound decryption scaffolds; LevelDB wallet parsing; clipboard-replacement tools; RAT components with video and input emulation. OpenAI says its models were not used to run any tooling and it cannot verify off-platform activity.
- OpenAI maps activities to the "LLM ATT&CK" categories (payload crafting, anomaly-detection evasion, post-compromise activity, infrastructure profiling).
- Impact: accounts disabled, indicators shared; no novel capability beyond public resources; direct exploit and keylogger requests were refused.

## Cyber case 2: Korean-language operators

- A cluster of accounts used Korean to build malware and command-and-control (C2). Indicators overlap with a Trellix report on spear phishing of South Korean diplomatic missions, XenoRAT, and GitHub-based C2. OpenAI says this fits what is known about North Korean actors but it cannot attribute independently, and it blocks service from North Korea.
- Activity: Windows API hooking, reflective DLL loading, browser credential and cookie access (Chrome/Edge DPAPI), Korean phishing drafts themed on crypto, government, and finance, reCAPTCHA-clone pages, HTML obfuscation, experiments with cloud storage (pCloud, file.io, Google Drive direct links) and GitHub features (raw content, token handling), plus macOS Finder and Safari extension work.
- OpenAI found no evidence that the Trellix-reported binaries came from its models. Many requests were dual-use. Accounts disabled, indicators shared.

## Cyber case 3: "Phish and Scripts" (Chinese language; overlaps UTA0388 / UNK_DROPPITCH)

- Accounts overlap with groups tracked as UNK_DROPPITCH (Proofpoint) and UTA0388 (Volexity); at least one account email address was reportedly used to send phishing. Targets: Taiwan's semiconductor sector, US academia and think tanks, groups critical of the CCP.
- Two uses: multilingual phishing content (Chinese, English, Japanese), and tool and malware development. The code skill looked competent but unsophisticated: they discussed AES for C2 traffic but used a simple static key.
- Requests: Go and PowerShell snippets to list processes and kill by name; Go client-server code with AES-GCM and rekeying; a server console to send PowerShell over HTTPS or WebSocket; moving from `ws://` to `wss://`; disabling certificate checks in tests; CDN and TLS fronting; antivirus discovery; running nuclei and fscan scanners. The Go work overlaps with malware tracked as GOVERSHELL (Volexity) or HealthKick (Proofpoint).
- They also looked at automating mass phishing with DeepSeek. OpenAI cannot confirm they did it.
- Impact: accounts disabled; the actors sought speed and localization, not new capability.

## Other sections (listed, read in part)

- Scam operations from Cambodia, Myanmar, and Nigeria, ping-zing-sting pattern; people use ChatGPT to spot scams millions of times a month.
- PRC-linked abuses; recidivist influence activity "Stop News"; covert IO "Nine-emdash Line".
