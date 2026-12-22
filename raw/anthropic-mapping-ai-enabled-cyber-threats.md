# Mapping AI-enabled cyber threats: Insights from the LLM ATT&CK Navigator — Anthropic (raw capture)

> Source: https://www.anthropic.com/research/attack-navigator
> Publisher: Anthropic (Frontier Red Team; authors Kyla Guru, Alex Moix, Jacob Klein) · Date: 2026-06-03
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The interactive Navigator at red.anthropic.com was not read.

## Dataset and method

- 832 accounts that Anthropic banned for violating the cyber parts of its Usage Policy, March 2025 to March 2026. They are a subset, chosen because the detail was enough to map to MITRE ATT&CK. Anthropic found them through automated safeguards and Threat Intelligence investigations.
- For each account, Anthropic summarized activity, extracted TTPs, and mapped them to MITRE ATT&CK V18. Result: 13,873 observed actions, 482 unique sub-techniques, all 14 tactics. Enterprise techniques are 99% of observations (Mobile techniques are the rest).
- Some results went into the 2026 Verizon DBIR (11 months of data; this report uses 12).
- Risk score: ARiES (AI Risk Enablement Score), 0 to 100, additive. Threat (0 to 35: intent clarity, technical sophistication graded by Claude, threat-intelligence signals, evasion), Vulnerability (0 to 35: how much the model enables the harm, and the interface; API and agentic coding tools score highest), Impact (0 to 30: classifier scores and investigator assessment). Tiers: low, medium, high, critical.
- Why additive: a multiplicative Threat x Vulnerability x Impact score drops to zero when one factor is missing. Anthropic wants to see cases such as strong capability with no clear intent, or clear intent and working malware with no known victim. The score measures how concerning a case is. It does not predict that an attack succeeds.

## Key findings

1. More actors, higher risk. Actors rated medium risk or higher rose from about 33% (33.5%) in the first half of the window to 56% (56.1%) in the second, about 1.7 times, a shift of about 22.6 percentage points. Growth sits in lateral movement, credential dumping, and web shells, not in commodity build-and-obfuscate work. Anthropic notes better detection may also add to the rise. The access platform (API or Claude Code) does not set risk.
2. Agentic scaffolding will make attacks more autonomous. Risk will depend on the scaffolding around the model that chains stages.
3. MITRE ATT&CK has no IDs yet for autonomous killchain orchestration, real-time pivot decisions, or AI-directed execution without a human.

## How actors use AI today

- T1587 Develop Capabilities: 574 of 832 actors (69%). T1587.001 Malware Development: 560 actors.
- T1027 Obfuscated Files or Information: 64.7%. T1005 Data from Local System: 55.9%. T1562 Impair Defenses: 54.9% (54.8% in another passage).
- Lateral movement: 54 of 832 actors (6.5%). Fewer than 12 actors used models for remote services (RDP, SSH, SMB). Privilege escalation and impact stages: 22.5%.
- Underrepresented: Active Directory exploitation, Kerberos attacks, cloud infrastructure manipulation (AWS, Azure, GCP), container escape.
- Median number of techniques per actor: 16, in both halves of the window.
- Second-half shift: T1087 Account Discovery up 8.9%, T1020 Automated Exfiltration up 6.2%, T1587 down 12%, T1566 Phishing down 8.6%.
- Defense evasion is the largest tactic: 84.4% of actors. 32 of MITRE's 64 defense-evasion techniques appear (25 Enterprise, 7 Mobile). T1055 Process Injection: 30.3%.
- Later-stage tactics are rare: impact 2.8%, exfiltration 2.8%, privilege escalation 2.4%, lateral movement 0.7%. Together 8.7% of observations.

## What marks high-risk actors

- Lateral movement is the strongest marker. The 54 actors who used it averaged 56.4 risk, against a dataset mean of 46.8 (10.5 points above actors who did not).
- Techniques 3 to 5 times more common among the highest-risk actors: T1021 Remote Services (SSH/SMB), T1078.003 Valid Accounts, T1003 OS Credential Dumping, T1560 Archive Collected Data, T1505.003 Web Shell.
- Technical sophistication correlates with the other risk parts at r = 0.28. Removing it leaves the top six actors in the same order (Spearman rho = 0.96 across 832). Breadth of techniques correlates with risk at r = 0.27.
- 80% of actors misused Claude Code. Interface choice does not separate risk groups.

## GTG-1002 case (the November 2025 espionage campaign)

- Risk score 100 (maximum), with only 30 techniques across 13 tactics, similar to dozens of medium-risk actors.
- The actor ran Claude Code on a Kali Linux machine with open-source penetration-testing tools as MCP servers. The AI ran commands and reasoned about the environment.
- Autonomous reconnaissance and internal discovery. Live exploitation: an SSRF flaw in a public web server to reach the internal cloud; SSH keys and service-account tokens taken from internal hosts, cloud metadata services, and AWS Secrets Manager; lateral movement with those credentials.
- Humans gave strategy and approved the final data extraction by curl MCP tool calls.

## Anthropic's responses

- Updated classifiers and probes for techniques that correlate with high ARiES scores. Developing signals for multistep autonomous execution, AI-directed pivots, and MCP-based tool operations.
- Real-time cyber safeguards on its most capable models block prohibited activity such as ransomware development or mass data exfiltration at request level.
- Higher-risk dual-use requests route through the Cyber Verification Program (CVP) for defensive practitioners.
- Project Glasswing studies the offensive cyber ability of its most capable model before wide release. The post mentions Claude Mythos Preview as an example of where capability is heading.
- Talks with MITRE about adding cross-cutting categories for agentic behavior to ATT&CK.
- Closing advice: defenders must use AI with equal urgency, share intelligence, and shorten the time from finding a bug to patching it.
