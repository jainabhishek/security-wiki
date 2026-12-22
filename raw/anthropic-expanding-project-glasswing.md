# Expanding Project Glasswing — Anthropic (raw capture)

> Source: https://www.anthropic.com/news/expanding-project-glasswing
> Publisher: Anthropic · Date: 2026-06-02
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

Category: Security. Topics: cybersecurity, partnerships, access, safeguards, open source, national security.

## The expansion

- Project Glasswing is Anthropic's effort to secure the world's most important software. In early April 2026 about 50 initial partners got access to Claude Mythos Preview. Anthropic says (earlier post) that they found more than 10,000 high- or critical-severity flaws.
- Anthropic now extends the program to approximately 150 new organizations. Each must meet Anthropic's security requirements before it gets access. They are based in more than 15 countries and cover industries that were thin in the first group: power, water, healthcare, communications, hardware. Many are vendors that maintain code that governments and others depend on.
- Common trait: a successful attack on their code could be catastrophic. For most partners Anthropic estimates a major attack could affect more than 100 million people.

## Purpose

- Anthropic expects cheap, fast AI models with strong cyber skill soon. It wants Glasswing to push institutions toward norms that fit this. It says that within 6 to 12 months many other AI companies will have "Mythos-class" models, and might release them without safeguards against misuse, so attacks could become more frequent and less predictable.
- Anthropic's role has two parts: help the industry adapt by safely giving wide access to better models, tools, and shared infrastructure; and shift its support from finding vulnerabilities to disclosing, fixing, and deploying patches.

## Supporting defenders

- Partners used Mythos Preview at large scale in the first weeks, shared practices, and worked with third parties to triage findings.
- Claude Security: a recently released product that uses the latest public frontier models, such as Claude Opus 4.8, to scan codebases and suggest patches. Anthropic also releases, on request to trusted security teams, the tools it built for Glasswing partners.
- Longer term: help the industry build initiatives, standards, and infrastructure for powerful cyber models.

## Patching

- The bottleneck is verifying, disclosing, and patching the many vulnerabilities these models surface. Many partners use Mythos Preview to write patches and for pre-release checks. Such models can also help with penetration testing, threat detection and response automation, and rebuilding legacy codebases in memory-safe languages.
- Anthropic is in talks with third parties to scale up review and patching of open-source vulnerabilities, and is working on ideas for making disclosure reports easier to triage and act on.

## Path ahead

- Hundreds of thousands of organizations, researchers, and maintainers will likely need advanced cyber capabilities. Anthropic is working to release Mythos-level capability in general access safely, which needs safeguards that, to its knowledge, no AI developer has yet built. Making safeguards both strong and precise is hard because cyber work has helpful and harmful uses.
- Meanwhile it plans further Glasswing expansion (essential infrastructure providers, maintainers of critical open-source software, safety testers; US and overseas) and a larger Cyber Verification Program that gives Mythos-class capability to more organizations for specific defense tasks.
- Future frontier releases will be increasingly high-stakes. Anthropic hopes Glasswing yields a lasting advantage for defenders.
