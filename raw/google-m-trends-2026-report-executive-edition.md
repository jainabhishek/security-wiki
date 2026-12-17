# M-Trends 2026 Report: Executive Edition — Mandiant (Google Cloud) (raw capture)

> Source: https://cloud.google.com/security/resources/m-trends-executive-edition
> Publisher: Mandiant / Google Cloud, with Google Threat Intelligence Group (GTIG) · Date: 2026 (month not shown on the page)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The fetch returned about 100,000 characters, which covered all report sections on the page; the rest was site navigation. The PDF edition was not read.

## Basis

- Data come from Mandiant Consulting investigations of targeted attack activity from 2025-01-01 to 2025-12-31, grounded in over 500,000 hours of incident work.

## AI

- GTIG sees adversaries use LLMs for personalized social engineering, malware that queries LLMs during execution (PROMPTFLUX, PROMPTSTEAL), and distillation attacks. Mandiant red teams add AI techniques.
- Mandiant says 2025 was not the year breaches were the direct result of AI. Most intrusions still stem from basic human and system failures.
- Example: the QUIETVAULT credential stealer checks machines for local AI command-line tools and runs fixed prompts to find configuration files and collect GitHub and NPM tokens.
- Advice: adopt Google's Secure AI Framework (SAIF), include prompt injection in red teaming, and use AI-powered defense.

## Key numbers

- Financially motivated clusters 41 percent of observed clusters in 2025 (55 percent in 2024). Espionage clusters 16 percent (8 percent).
- Initial infection vector: exploits 32 percent, for the sixth year in a row. Voice phishing 11 percent (second). Email phishing 6 percent (14 percent in 2024). In ransomware cases, prior compromise was the top vector at 30 percent.
- Detection source: internal 52 percent (43 percent in 2024), external notice 34 percent (43 percent), adversary notice 14 percent. For ransomware: adversary 44 percent, internal 41 percent, external 15 percent.
- Global median dwell time: 14 days (11 in 2024). Espionage and North Korean IT worker cases: median 122 days.
- Malware families: 36 percent backdoors, 11 percent downloaders, 10 percent ransomware, 10 percent droppers, 9 percent credential stealers. Cobalt Strike BEACON fell to fourth after five years first. Most seen: GOLDVEIN.JAVA downloader, then REDBIKE (Akira) ransomware.
- Most targeted industries: high tech, financial, business and professional services, healthcare. High tech passed financial services.
- Initial-access hand-off: median time to a secondary group fell from over 8 hours in 2022 to 22 seconds in 2025.
- BRICKSTORM backdoor cases averaged 393 days of dwell time, so 90-day log retention cannot find the initial access.

## Themes and Mandiant's advice

- Minor infection becomes ransomware: initial access partners pre-stage tools for the next group. Treat low-impact alerts (malvertising, fake browser updates) as urgent. Use a pre-approved tool baseline; correlate events; remediate before hands-on activity.
- Ransomware as recovery denial: attackers hit identity services, virtualization management, and backups. Treat identity as the perimeter (Privileged Identity Management, Conditional Access, MFA, Privileged Access Workstations, service principal audits). Isolate tier-0 control planes, separate them from Active Directory, keep offline or immutable copies of identity and backup catalogs, and use an isolated recovery environment.
- Multi-year intrusions: keep logs longer than 90 days; forward logs at once to protect them from wiping and timestomping; alert on log termination; hunt proactively; check that assets send expected telemetry.
- Virtualization: hypervisors often cannot run EDR; attackers clone virtual disks, encrypt datastores, and add backdoors in the hypervisor shell. Remove hypervisors and backup systems from the corporate AD domain; restrict management to a firewalled segment with phishing-resistant MFA; use immutable backups and test restores; forward hypervisor logs to the SIEM.
- Edge and core network devices: zero-day exploitation is accelerating; no EDR on appliances; attackers use native subshells and packet capture. Centralize logs and keep administrative logs at least one year; scan appliances and set patch ownership; prepare forensics playbooks (reboots destroy volatile evidence); find uncatalogued devices.
- Third-party SaaS: stolen long-lived OAuth tokens and session cookies bypass MFA; vendor breaches leak hardcoded keys and personal access tokens used to reach customers; help desks face vishing. Use SaaS posture management, central IdP, least-privilege API keys with no wildcards, JIT access, automatic secret rotation, short token and session lifetimes, no end-user consent to unverified apps, and vendor risk review.
