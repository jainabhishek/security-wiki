# Introducing Trusted Access for Cyber — OpenAI (raw capture)

> Source: https://openai.com/index/trusted-access-for-cyber/
> Publisher: OpenAI · Date: 2026-02-05
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (full page text, condensed).

Subtitle: OpenAI's approach to stronger baseline safeguards for all users, plus a pilot of trusted access to speed up defense. (The page also shows a banner pointing to the current cybersecurity solution.)

## Content

- GPT-5.3-Codex is, per OpenAI, its most cyber-capable frontier reasoning model so far. Models now work autonomously for hours or days. OpenAI says this can strengthen defense by speeding up vulnerability discovery and remediation, and can add risk.
- Pilot: Trusted Access for Cyber, an identity- and trust-based framework meant to put enhanced cyber capabilities in the right hands. OpenAI also commits $10 million in API credits to speed up cyber defense.
- Reasoning: OpenAI expects many cyber-capable models from several providers, open-weight ones included, soon. It wants its models to strengthen defense from the start.
- The dual-use problem: a request such as "find vulnerabilities in my code" can be patching and coordinated disclosure, or exploit hunting. Past restrictions created friction for good-faith work. The pilot aims to cut that friction and still stop malicious use.

## Mitigations and how to get access

- Baseline: the model is trained to refuse clearly malicious requests such as credential theft. Automated classifier-based monitors look for signals of suspicious cyber activity. Developers and security professionals may hit these mitigations while OpenAI calibrates its policies and classifiers.
- For high-risk cyber work:
  - Individuals verify identity at chatgpt.com/cyber.
  - Enterprises ask their OpenAI representative for trusted access for the whole team by default.
  - Teams that need even more capable or permissive models can apply to an invite-only program.
- Trusted users still follow the Usage Policies and Terms of Use. The approach targets prohibited behavior: data exfiltration, malware creation or deployment, destructive or unauthorized testing.
- OpenAI expects to change the approach based on what early participants teach it.

## Cybersecurity Grant Program

- $10 million in API credits for teams with a proven record of finding and fixing vulnerabilities in open source software and critical infrastructure.
