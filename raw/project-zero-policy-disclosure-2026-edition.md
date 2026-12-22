# Policy and Disclosure: 2026 Edition — Google Project Zero (raw capture)

> Source: https://projectzero.google/2026/11/disclosure-policy.html
> Publisher: Google Project Zero (author Natalie Silvanovich) · Date: 2026-11-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 7,400 characters; whole page). The manifest listed WebFetch; this capture used `fetch_text.py` instead. Condensed paraphrase.

## Why the policy changes

- Since 2021, Project Zero has used a "90 + 30" policy: 90 days for the vendor to fix, plus 30 days "soak time" for patch rollout.
- Project Zero says AI-assisted discovery and exploitation make that timeline "clearly insufficient":
  - LLMs let attackers find and exploit bugs faster, and raise the chance that several parties find the same bug.
  - LLMs shorten the time to reverse a patch into an exploit. Project Zero calls zero patch-to-exploit time "a reasonable, though imperfect" model. So patch soak time no longer has meaning and gives a false sense of secrecy.
  - "Patch gap" (time between a fix and the user's install) must shrink too.
  - Project Zero now finds several vulnerabilities a week in targets where it once found a few a year. Parts of the policy that need vendor agreement (is it fixed; does a grace period apply) are becoming unmanageable.
- Goals of the new policy: faster remediation; smaller patch gap; a policy that both sides can automate.

## The new policy: "Full X"

- Vulnerabilities are disclosed X days after the report to the vendor.
- Now (2026-11-13): "Full 90". From 2027-02-02: "Full 60". From 2028-01-03: "Full 30".
- Removed: most special cases, including the grace period and the variant policy.
- Remaining exceptions: (1) vulnerabilities actively exploited in the wild, handled under Google's application security vulnerability disclosure policy; (2) public vulnerabilities, where Project Zero may publish details at its discretion; (3) vendor request, where Project Zero publishes if the vendor asks.

## Why reduce time gradually

- Vendors that Project Zero asked feared that a sudden change would expose unfixed bugs while vendors improve their processes.
- Two more concerns: an aggressive deadline could push vendors to prioritize reported bugs over more severe ones; a deadline vendors cannot meet could lead them to stop trying.
- Project Zero chose a schedule that is "challenging but realistic".

## Severity, hardware, and fix checks

- Severity: Project Zero reports only bugs of substantial severity and shown impact. It says severity does not change how likely attackers are to find a bug, only its impact, so severity is not used to decide disclosure.
- The policy assumes high-quality reports (reproducible, readable, reachable, with shown impact). Vendors may treat low-quality reports differently.
- Hardware: no policy exception by default. Project Zero has granted rare exceptions (Spectre and Meltdown) and will again.
- Fix verification: Project Zero will still track whether bugs are fixed and say when they are not, but it will not use that as a decision point in the policy.
