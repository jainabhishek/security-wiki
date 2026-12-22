# Secure by Design at Google — Christoph Kern, Google Security Engineering (raw capture)

> Source: https://research.google/pubs/secure-by-design-at-google/ (PDF: https://storage.googleapis.com/gweb-research2023-media/pubtools/7661.pdf)
> Publisher: Google Research / Google Security Engineering · Date: 2024-03-04 (PDF date; Google Research lists "2024")
> Captured: 2026-12-16 via `tools/fetch_text.py` (research page plus the 8-page whitepaper PDF; condensed). The research page holds only a one-line abstract, so the capture follows the PDF. Read in full.

Author: Christoph Kern (Google Security Engineering). Related paper: "Developer ecosystems for software safety", ACM Queue 22(1), Feb 2024.

## Thesis

- Security cannot be "bolted on" after design. A steady stream of vulnerabilities shows a gap between theory and practice.
- Key observation: the security posture of a product mostly emerges from the developer ecosystem (libraries, frameworks, tooling, production platforms). The ecosystem should hold responsibility for key security properties, not each engineer.

## Security as a design priority (extension cord analogy)

- A cable with a plug on both ends cannot be made safe by a later cover or a label. Safety must be in the design.
- Software differs: it changes all the time, so the risk of new defects never stops. Most items in the CWE Top 25 and the OWASP Top Ten are implementation defects (examples: use after free, cross-site scripting, SQL injection). They are easy to understand alone but hard to avoid when large teams change a large codebase.
- Secure default configurations: basic safety and security features belong in every version of a product and are on by default. What counts as default depends on risk and cost, and it shifts over time (backup cameras in cars are the example).

## Principles

- User-centric design: most incidents start with a human action or choice. Design products to keep users safe even when they err.
- Developers are users too. Many incidents start with a software engineer or SRE error. The potential for the error comes from the tools and processes, so tool designers carry responsibility.
- Think in invariants: properties that must hold no matter what. Examples given:
  - I1: all traffic over untrusted networks uses an approved protocol (TLS or ALTS).
  - I2: every request to every API method passes a well-defined authentication and authorization policy.
  - I3: for every call site of a SQL query API, the query string consists only of trustworthy snippets, and untrusted values go in as bound parameters.
  - I4: every pointer dereference is of a valid, allocated object of the right type.
  - Violations lead to: network attacker reads data (I1); authentication or authorization bypass (I2); SQL injection (I3); use after free (I4).
- Guidance such as "use prepared statements" plus review or pen testing is not enough for "for all call sites" invariants in large projects. Enforce them automatically.
- Design for understandability and assurance. Example: enforcing I2 by documentation and code review is brittle, because one forgotten check breaks it. A better design puts authentication and authorization in the application framework, with a declarative policy applied before request handlers run. To check the invariant, you then inspect the framework, not every handler.

## Users in three examples

- Non-technical end user (a link in email): browser, mail app, and OS should defend against malicious servers, network attackers, malicious downloads, and phishing. Google names context isolation between tabs, TLS everywhere, Chrome OS not running downloaded files as code, Android blocking installs from arbitrary sources by default, passkeys, 2-step verification, and security keys. Chrome hides the certificate-warning bypass behind obscure UI elements. Enterprise admins can impose stricter controls (require 2-step verification, block Safe Browsing overrides, block CA trust changes).
- Developer in a large C++ codebase: nobody can hold a full model of all memory allocations, so memory safety mistakes follow.
- SRE with many vendors' devices and manual playbooks: nobody can hold the deployment topology in mind.
- Conclusion drawn: "the problem is with the system", not the user.

## Safe developer ecosystems

- Coding guidelines, training, and partly effective vulnerability discovery after the fact do not substantially cut the remaining rate of memory safety and injection bugs. These weakness types sit high in industry rankings every year.
- Memory safety bugs (ranks 1, 4, and 7 in the "Stubborn Weaknesses in the CWE Top 25") are effectively prevented by memory-safe languages such as Java, Go, and Rust.
- Google reports that it has "all but eliminated" XSS and SQL injection (ranks 2 and 3) in web applications built on its premier internal frameworks.
- Safe Coding: structure the ecosystem to impose security invariants, through language design, library and component APIs, frameworks, or conformance checks. For XSS and SQL injection, Google uses data types whose type contracts capture the safety preconditions of risky APIs, so the type system enforces I3. If the code is not secure it does not compile. Cost: an initial migration investment "from modest to very significant"; Google reports maintenance is typically cost-effective and can be a net benefit.
- Safe Deployment: cloud platforms that enforce invariants in the control plane; Config-as-Code with conformance checks; Zero Touch Prod (every production change is made by trusted automation, prevalidated by trusted software, or made through an audited break-glass mechanism).
- Well-lit paths for application archetypes: opinionated frameworks assemble vetted components in vetted configurations, checked by conformance checks, for archetypes such as a web application with microservice backends and a SQL database.

## Conclusion

State safety objectives as invariants. Design developer ecosystems so every code change and every release upholds them, giving "continuous assurance at scale".
