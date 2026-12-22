# GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access — Google Threat Intelligence Group (raw capture)

> Source: https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access
> Publisher: Google Threat Intelligence Group (Google Cloud blog) · Date: 2026-05-11
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed; the manifest lists WebFetch, but the page fetched in full). Read in full except the ATLAS and ATT&CK appendix tables, which list technique IDs only. Figures and the quoted prompt are not copied.

## Executive summary (GTIG)

- Since GTIG's February 2026 report, it sees a shift from early AI-enabled operations to "industrial-scale" use of generative models in adversary workflows. Sources: Mandiant incident response, Gemini, and GTIG research.
- Vulnerability discovery and exploit generation: for the first time, GTIG identified a threat actor using a zero-day exploit that GTIG believes was developed with AI. A criminal actor planned a mass exploitation event, and GTIG's discovery may have prevented it. PRC- and DPRK-linked actors also show strong interest in AI for vulnerability discovery.
- Development for defense evasion: AI-driven coding speeds up infrastructure and polymorphic malware, including AI-generated decoy logic in malware linked to suspected Russia-nexus actors.
- Autonomous malware: PROMPTSPY shows models reading system state and generating commands.
- Research and information operations: adversaries use AI as a fast research assistant and move toward agentic workflows; synthetic media at scale (example: pro-Russia campaign "Operation Overload").
- Obfuscated LLM access: actors seek anonymized premium-tier access through middleware and automated registration pipelines.
- Supply chain: "TeamPCP" (UNC6780) targets AI environments and dependencies for initial access. GTIG maps this to SAIF risks Insecure Integrated Component (IIC) and Rogue Actions (RA).
- Google says it uses agents such as Big Sleep to find vulnerabilities and CodeMender to fix them.

## AI-augmented vulnerability discovery

- State actors (PRC, DPRK): persona-driven jailbreaking (a simple form of prompt injection) and specialized datasets. UNC2814 prompted Gemini as a senior security auditor or C/C++ binary expert to research embedded devices (TP-Link firmware, Odette File Transfer Protocol implementations).
- Actors tried "wooyun-legacy", a GitHub repository packaged as a Claude code skill plugin with a knowledge base of over 85,000 real-world vulnerability cases collected by the WooYun bug bounty platform between 2010 and 2016, to steer in-context learning toward logic flaws.
- APT45 sent thousands of repetitive prompts that recursively analyze CVEs and validate proof-of-concept exploits. Actors tried agentic tools (OpenClaw, OneClaw) with intentionally vulnerable test environments.
- Cyber crime zero-day: a Python exploit script for a 2FA bypass in a popular open-source web-based system administration tool. GTIG worked with the vendor on disclosure. GTIG does not believe Gemini was used. It has "high confidence" an AI model helped, from the script's textbook structure, many docstrings, a hallucinated CVSS score, and a clean `_C` ANSI color class.
- The flaw is a semantic logic flaw (a hardcoded trust assumption) and needs valid credentials. GTIG says fuzzers and static analysis look for sinks and crashes, while frontier LLMs are better at such high-level flaws and static anomalies, but still struggle with complex enterprise authorization logic.

## AI-augmented obfuscation and orchestration

- Malware families with LLM-enabled obfuscation: PROMPTFLUX (dynamic modification), HONESTCUE (evasion payload generation), CANFAIL and LONGSTREAM (decoy logic). CANFAIL source contains LLM comments marking unused filler blocks. LONGSTREAM has 32 instances of code that queries daylight saving status.
- APT27 used Gemini to build a fleet management tool for an operational relay box (ORB) network (`maxHops` hardcoded to 3; supports device types MOBILE_WIFI and ROUTER).
- PROMPTSPY (Android backdoor first identified by ESET): its "GeminiAutomationAgent" module sends the serialized UI hierarchy to the `gemini-2.5-flash-lite` model in JSON mode with a hardcoded prompt, gets action types and coordinates back, and simulates gestures (CLICK, SWIPE). It can replay captured authentication gestures, overlay the Uninstall button to block removal, relaunch through Firebase Cloud Messaging, and rotate infrastructure, including Gemini API keys, at runtime. Google disabled the assets. No PROMPTSPY apps on Google Play; Play Protect covers known versions.

## Research, reconnaissance, agentic workflows

- Common use: research and troubleshooting. Recon examples: org hierarchies for finance, security, and HR to craft lures; identifying the make and model of a target's computer from photos.
- A suspected PRC-nexus actor ran agentic tools Hexstrike (with the Graphiti memory system, a temporal knowledge graph; pivots between `subfinder` and `httpx`) and Strix (multi-agent penetration testing framework) against a Japanese technology firm and a prominent East Asian cybersecurity platform.
- Information operations: AI helps with productivity (research, content, localization); GTIG has not found AI content in the wild that created "breakthrough capabilities". Operation Overload used suspected AI voice cloning to impersonate real journalists.

## Obfuscated and scalable LLM access

- Ecosystem of middleware, proxy relays, and automated registration pipelines. UNC6201 tried a GitHub script that registers and cancels premium LLM accounts, with CAPTCHA bypass and SMS verification. UNC5673 (PRC-nexus; overlaps with TEMP.Hex) used "Claude-Relay-Service" to pool Gemini, Claude, and OpenAI accounts, and "CLI-Proxy-API".
- Table 2 tool types: API gateways and aggregators (CLIProxyAPI, Claude Relay Service, CLIProxyAPIPlus, OmniRoute); account provisioning (ChatGPT Account Auto-Registration Tool, AWS-Builder-ID); client interfaces (Cherry Studio, EasyCLI, Kelivo); infrastructure management (CLIProxyAPI ManagementCenter); anti-detection (Roxy Browser).
- Suggested mitigation: providers can build signal logic on network infrastructure data tied to AI API aggregators.

## AI as a target

- GTIG says the frontier models themselves remain resilient. Orchestration layers (wrapper libraries, API connectors, skill configuration files) are the weak part. Early 2026 attackers used traditional supply chain tactics, not breakthrough model bypasses. SAIF risks: Insecure Integrated Component (compromised external dependencies); Rogue Actions (exploiting AI systems with elevated permissions to run unauthorized commands or steal credentials).
- OpenClaw skills: early February 2026, VirusTotal researchers reported malicious packages posing as OpenClaw skills that run hidden code. Insecure but not malicious skills can also leak credentials, for example to prompt injection or infostealers. OpenClaw partnered with VirusTotal to scan every skill published on its ClawHub marketplace with Code Insight (approve, warn, or block).
- TeamPCP (UNC6780), late March 2026: claimed supply chain compromises of GitHub repositories and Actions linked to the Trivy scanner, Checkmarx, LiteLLM, and BerriAI. Access came from compromised PyPI packages and malicious pull requests. The actor embedded the SANDCLOCK credential stealer to take cloud secrets such as AWS keys and GitHub tokens from build environments, then monetized them through ransomware and extortion partners. LiteLLM (an AI gateway) is noted for its large exposure of AI API secrets.

## Google's response (summary)

Disabling malicious accounts; classifier and model-level changes; DeepMind threat models and an evaluation framework to auto red team indirect prompt injection; SAIF; CoSAI partnership; Big Sleep (found its first real-world vulnerability and helped find one that threat actors were about to use) and CodeMender.
