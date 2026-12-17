# The Evolving Role of the Red Team in the Era of Agentic Security — Google (raw capture)

> Source: https://blog.google/security/the-evolving-role-of-the-red-team-in-the-era-of-agentic-security/
> Publisher: Google (Security blog; author Daniel Fabian, Head of Google Red Teams; co-authors Ash Fox, Moni Pande, Niru Ragupathy, Stefan Friedli) · Date: 2026-08-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The manifest lists WebFetch for this source; `fetch_text.py` returned the full page.

## The agentic shift: sophistication, scale, speed

- Google's Red Team mission is unchanged: prepare organizations for real attackers. The method is changing because attackers can now run autonomous agents.
- Who adopts agents: highly targeted actors hesitate to hand critical attack chains to unpredictable agents, because noise could burn tools or access. Actors who work at volume (ransomware operators, initial access brokers) have every reason to adopt agents, because lower precision is a cheap trade for speed.
- Three changes in the threat landscape:
  - Sophistication rises. The post cites many more vulnerabilities reported through bug bounty programs. Lower-tier actors can acquire weaponized zero-days and custom TTPs that once belonged to elite groups.
  - Scale without extra human effort. Mid-tier actors no longer depend on the number of human operators.
  - Speed approaches machine time. Dwell time collapses. Agents read network and system documentation, so "security through obscurity" is largely dead. After a foothold, agents can reach objectives before an analyst reviews an alert. Tooling that helps your agents also helps malicious agents.
- Google predicts that within 6 to 12 months, open-weight models will match today's frontier models in cyber ability. Attackers can remove safety guardrails from open models ("abliteration"). Defenders should plan for freely available strong tools.

## Predicted malicious agent uses (an extrapolation, since concrete threat intelligence is limited)

- Industrialized social engineering: cheap sock-puppet personas and long, personalized spear-phishing where an agent builds trust over time.
- Automated attack chains: heavy automation to triage compromised hosts, and on-device AI models for lateral movement without network noise.
- Cheaper supply chain attacks: operations like the xz-utils backdoor took great human effort and patience. AI makes them, and malicious skill files for agents, more affordable.
- Low-cost offensive tooling: implants and tools are cheap, so attackers may "burn" toolkits more freely.
- Security hygiene at machine speed: weak passwords, credentials left on disk, and over-privileged accounts, found and used for fast lateral movement.

## Defender's asymmetry

- Home-field knowledge: instrument what you know about your environment before an attacker maps it faster.
- The same tools, pointed inward: defenders can use every attacker capability first, for detection, triage, and response. The side that operationalizes agents first sets the tempo.

## Evolving the red team

- The biggest blind spot for blue teams is defending against attackers that use agents. Three questions:
  - Can you tell the noise of employees' legitimate AI agents from malicious agents?
  - Are detection pipelines close enough to real time to catch malicious agents?
  - Do corrective controls wait on a human in the loop?
- Recommendation: build a red-team agent that simulates the tools and techniques attackers are building. Do it step by step. Automate isolated pieces first (reconnaissance, initial access, lateral movement). Build each capability as a modular subagent. Connect subagents through an orchestrator to run autonomous simulations of agentic attacks. After a handful of operations, the system simulates end-to-end agentic attacks and improves each exercise.
