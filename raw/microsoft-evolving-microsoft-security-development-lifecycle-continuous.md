# Evolving Microsoft Security Development Lifecycle (SDL): How continuous SDL can help you build more secure software — Microsoft Security Blog (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2024/03/07/evolving-microsoft-security-development-lifecycle-sdl-how-continuous-sdl-can-help-you-build-more-secure-software/
> Publisher: Microsoft (Security Blog; authors David Ornstein and Tony Rice) · Date: 2024-03-07 (4 min read)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The manifest says the earlier curl got HTTP 403; `fetch_text.py` returned the full post. The linked white paper "Building the next generation of the Microsoft Security Development Lifecycle (SDL)" was not read.

## Content

- The post announces a white paper on the next generation of the Microsoft SDL. The SDL is 20 years old. It grew from the Trustworthy Computing initiative. Its aim is unchanged: build security and privacy into technology from the start and keep vulnerabilities from reaching customers.
- What changed: cloud, Agile, and CI/CD pipelines ship software faster. The supply chain is more complex and vulnerable. AI and quantum computing add new risks and chances. SDL is now a pillar of the Microsoft Secure Future Initiative (announced 2023-11-02).

## Continuous SDL

- Microsoft measures security state more often, throughout the life cycle, because services ship daily or several times a day.
- Data-driven method: automate measurement where possible. Data comes from several sources, including CodeQL. A compliance engine uses the data to trigger actions. Some SDL controls may never be fully automated.
- Microsoft reports results from CodeQL pilot deployments: 92% of action items were addressed and resolved in a timely way, and CodeQL onboarding rose 77% among pilot services. (A vendor claim; no baseline or sample size.)
- Transparent, traceable evidence: after Executive Order 14028, Microsoft added a requirement to generate SBOMs. It now builds evidence storage into tools. The compliance engine stores data and telemetry as evidence, so a "requirement met" decision points to its data. Output is an interconnected "graph" that links signals from developer activity and tool outputs.
- Modernized practices: in 2023, six new requirements were added, six were retired, and 19 got major updates. Investments named: new threat modeling capabilities, faster adoption of memory-safe languages, and open source and software supply chain security. Microsoft says it measures and monitors open source code repositories so vulnerabilities are found and fixed continuously. It adds responsible AI to the SDL, uses AI in its security tools to help developers find and fix vulnerabilities, and built an AI Red Team.

## Stated benefits

- Peace of mind for customers, best practices for other developers (Microsoft shares SDL guidance), and preparation for post-quantum cryptography, AI security, and memory-safe languages.
