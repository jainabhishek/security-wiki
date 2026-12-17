# Project Glasswing: An initial update — Anthropic (raw capture)

> Source: https://www.anthropic.com/news/glasswing-initial-update (manifest lists the research URL anthropic.com/research/glasswing-initial-update, which the page text links)
> Publisher: Anthropic · Date: 2026-05-22
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

## Headline

- About one month after launch, Anthropic and about 50 partners used Claude Mythos Preview to find more than 10,000 high- or critical-severity vulnerabilities in systemically important software. Anthropic says the limit is now how fast people can verify, disclose, and patch them, not how fast they can find them.

## Disclosure stance

- Industry convention: disclose 90 days after discovery, or about 45 days after a patch exists if that comes first. Anthropic's CVD policy follows it. So disclosed bugs lag the model's real ability. Anthropic gives examples and aggregate numbers until patches are widely deployed.

## Evidence from partners and testers

- Most partners found hundreds of high- or critical-severity bugs each. Several report a more than tenfold rise in bug-finding rate. Cloudflare reports 2,000 bugs (400 high or critical) in critical-path systems, with a false positive rate its team rates better than human testers.
- UK AI Security Institute: Mythos Preview is the first model to solve both of its cyber ranges end to end.
- Mozilla: 271 vulnerabilities found and fixed in Firefox 150 while testing Mythos Preview, over ten times the number found in Firefox 148 with Claude Opus 4.6.
- XBOW: a "significant step up" on its web exploit benchmark.
- ExploitBench and ExploitGym (academic exploit-development benchmarks that Anthropic supported) show Mythos Preview as the strongest performer.
- Patch volume is rising: the latest Palo Alto Networks release had over five times as many patches as usual; Microsoft says patch counts will keep trending larger; Oracle fixes vulnerabilities several times faster.
- At a partner bank, Mythos Preview helped detect and stop a fraudulent $1.5 million wire transfer.

## Open-source scan

- Anthropic scanned over 1,000 open-source projects. Mythos Preview estimates 6,202 high- or critical-severity vulnerabilities out of 23,019 in total.
- 1,752 of the 6,202 were assessed by one of six independent security research firms (or Anthropic in a few cases). 90.6% (1,587) were valid true positives. 62.4% (1,094) were confirmed high or critical. At these post-triage rates Anthropic projects nearly 3,900 high- or critical-severity bugs in open source.
- wolfSSL example: Mythos Preview built an exploit to forge certificates (CVE-2026-5194, patched).
- A dashboard at red.anthropic.com/2026/cvd shows the disclosure funnel, with a steep drop-off at each step because of human effort.
- Triage: reproduce, re-assess severity, check for existing fixes, write a detailed report. Maintainers face a deluge of low-quality AI reports. Some are capacity constrained and asked Anthropic to slow disclosures. A high- or critical-severity bug takes on average two weeks to patch.
- On maintainer request Anthropic sometimes discloses without assessment: 1,129 unvetted bugs reported, 175 estimated high or critical.
- Disclosed to maintainers: an estimated 530 high or critical. A further 827 confirmed ones are waiting to be disclosed. 75 of the 530 are patched, 65 with public advisories. Reasons for the low patch count: early in the 90-day window; patches without advisories are undercounted; and the real overload of the ecosystem.

## Advice

- Developers: shorten patch cycles, ship security fixes quickly, make updates easy to install, and be persistent with users on vulnerable versions.
- Network defenders: shorten patch testing and deployment time. Rely on critical controls from NIST and the UK NCSC (hardened default configuration, multi-factor authentication, comprehensive logs for detection and response).
- Models like Mythos Preview will soon be more widely available. Interim risk: bugs are found fast and patched slowly.

## Tools released

- Claude Security in public beta for Claude Enterprise customers. In three weeks Claude Opus 4.7 patched over 2,100 vulnerabilities through it (faster than open-source fixing, because enterprises fix their own code).
- Cyber Verification Program: security professionals doing vulnerability research, penetration testing, and red-teaming can use models without certain misuse safeguards.
- On request to qualifying security teams: skills built by Anthropic and partners, a harness that maps a codebase, spins up scanning subagents, triages, and writes reports, and a threat model builder.
- Cisco open-sourced its Foundry Security Spec for building a similar evaluation system.

## Ecosystem

- Partnership with OpenSSF's Alpha-Omega project to help maintainers triage reports. Support for ExploitBench and ExploitGym, an External Researcher Access Program, Claude for Open Source, and a commitment to scan any open-source package Anthropic adopts.

## Next

- No company has safeguards strong enough to release Mythos-class models safely, so Anthropic has not released one publicly. Next: expand Glasswing with critical partners, including US and allied governments, and a general release once stronger safeguards exist.
