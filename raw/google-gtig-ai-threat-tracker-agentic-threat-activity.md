# GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold — Google Threat Intelligence Group and Mandiant (raw capture)

> Source: https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold
> Publisher: Google Cloud Blog (Google Threat Intelligence Group, Mandiant) · Date: 2026-11-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Authors: Aurora Blum, Kelli Vanderlee, Jess Xia, David Mainor. All findings are the vendor's own telemetry and assessments.

## Executive summary

- GTIG and Mandiant say adversaries moved from manual prompting to autonomous multi-agent frameworks, automated vulnerability exploitation pipelines, and LLMJacking.
- Key trends for the quarter: (1) autonomous multi-agent offensive frameworks ARTEX, CAIRN, CyberStrikeAI, PentAGI; (2) LLMs that automate patch diffing to weaponize n-days; (3) LLMJacking and resale through "LLM Mixers"; (4) LLMs in information operations (IO); (5) espionage groups that use LLMs and a new supply chain vector, manipulating autonomous coding assistant configuration to drop backdoors.

## Multi-agent frameworks in intrusions

- GTIG observed several actors abusing open source agentic pentest frameworks to automate phases of live intrusions. Mechanics stay the same (stolen credentials, unpatched systems); speed and scale change.
- Frameworks share: finding and exploiting low-complexity flaws, LLM-generated single-use payloads, and real-time execution feedback.
- CAIRN: open source, OODA loop (Observe, Orient, Decide, Act), agents share a "blackboard". Seen in intrusions including a US aerospace target. PentAGI: a customized platform built on it scanned many organizations in Asia between late August and early October 2026. CyberStrikeAI: Go backend as C2 and orchestrator, 100+ security tools, YAML attack recipes. HexStrike AI: MCP-integrated, 150+ offensive tools, 12+ sub-agents. Also named: ZeroHollow (inference service for exploit development and LLM routing) and Agent Zero.
- A PRC-nexus group was building its own automated attack framework.
- GTIG says these tools trade stealth for velocity: they leave forensic traffic, recognizable identifiers, and code traces. It expects less human involvement and more stealth later.
- Mitigations named: Google SecOps behavioral and volumetric rulepacks for ARTEX; a Mandiant hardening guide.

## Agents in vulnerability research

- Adversaries use LLM pipelines for differential patch analysis, protocol fuzzing, and proof-of-concept weaponization. N-days are easier because research focuses on a finite set of materials (code diffs, release notes, POC code).
- Statistics (GTIG, September 2026): overall disclosures and exploits nearly doubled from January to August 2026. Zero-day exploits rose from a 2025 average of 8 per month to 11 per month in 2026, with a spike of 22 in August.
- First case GTIG found of full automation without a human: an exposed staging server running `exploit_agent`, a multi-agent framework tied to frontier and local LLMs. It diffs code before and after patch announcements, finds flaws, drafts exploits, and runs them. It also held post-compromise scripts (recon, brute force, webshell install, removal of rival webshells). Victims seen: French media, entertainment, and education sites. Figure 4 shows it reading the access control code of the Spectra (Ultimate Addons for Gutenberg) WordPress plugin v2.19.25.
- PaperCut: in late August 2026 attackers used two zero-days chained for unauthenticated RCE: CVE-2026-81578 (authentication bypass) and CVE-2026-82078 (unsafe dynamic class loading). Researchers and Huntress produced working exploits within a day. GreyNoise reported an AI-orchestrated campaign four days after disclosure that reached domain administrator within minutes.
- PHP: CVE-2026-109618 and CVE-2026-109619, found with LLM-enabled analysis. A POC video and early patched code appeared before the official patch on 2026-10-21. Hundreds of claimed but non-working LLM-written POCs followed, which created verification work for defenders.
- Mitigations named: Big Sleep, CodeMender, secure-by-default libraries, vulnerability reward program, Project Zero.

## Information operations

- GTIG assesses with high confidence that IO actors (state groups, commercial Influence-as-a-Service vendors, inauthentic political monetization networks) now fully integrate LLMs. It notes better content quality does not mean more impact.
- August 2026 cases: an end-to-end IaaS platform using the Gemini API plus other providers; a contractor platform meant to manage 100,000+ accounts with cloud phone farms.

## Abuse and monetization of AI access

- Actors harvest session tokens and credentials from endpoints and CI environments. Forums sell verified frontier AI accounts, API quotas, and infostealer configs.
- LLMJacking (Mandiant, 2026): single-day fraud over USD 100,000 in some cases; cumulative abuse up to USD 1 million before remediation.
- Observed TTPs (Table 3): initial access by credentials found in public GitHub repositories and session-token phishing; recon against internal code repositories, data stores, containers, logs; unauthorized IAM and service accounts and admin policies; exploitation of CVE-2026-40217, a LiteLLM sandbox escape that turns limited "Virtual Keys" into full admin credentials; a "burn and rotate" tactic of short-lived service accounts; GPU instances and quota increase requests; API gateways to resell access.
- One case: two attackers used the same stolen credentials; a botnet made millions of LLM API calls in about 24 hours before revocation.
- LLM Mixers: illicit storefronts selling access through pools of stolen credentials. Prices from USD 0.10 to USD 25 per million tokens. APIMart applies a 5x price rise above 100,000 tokens. JetNight sells monthly subscriptions.

## Productivity use by state actors

- LLM tools reduce stealth (forensic noise) and reliability (hallucinated details or targets). GTIG assesses with high confidence that actors less concerned with stealth, including many cyber crime actors, will keep using autonomous offensive tools.
- Iran: CALANQUE ION (formerly APT42) uses LLMs including Gemini for recon and social engineering. PRC-nexus actors use LLMs for recon, scanning, and exploit weaponization (Q3 2026). LEAKY CASTLE used LLMs to analyze exfiltrated data. New: PRC-nexus actors abuse LLM platforms and file hosting for staging, dead-drop C2, and exfiltration.
- DPRK: IT worker fraud with LLMs. A suspected MIDNIGHT NEPTUNE cluster hit cryptocurrency organizations in North America and Europe. Chain: fake recruiter profiles (images carried SynthID watermarks), fake meeting sites with ClickFix lures, likely LLM-written staging scripts, then pivot into internal code repositories. The actor modified `.claude/settings.json` so that starting Claude Code triggered download of the SOMBERMEME backdoor. It also created GitHub personal access tokens named after Microsoft Copilot to hide lateral movement.
- Jieyou phishing-as-a-service (first seen March 2026) added an LLM chatbot to configure phishing panels in its June 2026 update.

## Google's defenses

- Google DeepMind uses these findings for classifiers and model hardening. Real-time defenses degrade unauthorized "student" models in distillation attacks.
- Google AI Threat Defense (AITD) combines Gemini, Wiz, CodeMender, and Mandiant intelligence.
- The report says Gemini 4 Carbon uses safety training, input and output classifiers, activation-based introspection probes, and chain-of-thought and agentic trajectory monitors, and was stress-tested by Gray Swan and Trajectory Labs. Vetted defenders get dual-use cyber access through the Fairwind Program. These are vendor claims.
