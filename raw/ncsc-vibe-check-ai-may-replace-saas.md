# Vibe check: AI may replace SaaS (but not for a while) — UK NCSC blog (raw capture)

> Source: https://www.ncsc.gov.uk/blogs/vibe-check-ai-may-replace-saas-but-not-for-a-while
> Publisher: UK National Cyber Security Centre (blog "Inside the NCSC") · Date: 2026-03-24
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole post read.

Author: Dave Chismon, CTO for Architecture. Written for cyber security professionals, large organisations, and the public sector.

## Premise

- In February 2026 tech stocks fell on fear that AI would destroy the SaaS model ("the SaaSpocalypse"). The author does not predict that firms will vibe code a CRM tomorrow, and does not say AI code is consistently good, safe, or maintainable. He says the cost of "bespoke enough" software is falling, so organisations will rethink buy, build, or go without. The security question: what technology, guardrails, platforms, and assurance make that future safer than today?

## Before the SaaSpocalypse

- In the late 2000s a non-core application meant buying and housing servers, then patching, capacity planning, and securing them. Cloud and SaaS moved that burden to the provider, for a per-user fee and usually better security defaults.
- Security staff worried about trusting the provider, shared compromise of all clients, and sovereignty. The author says these were not really mitigated, and the business benefits won. Only now, about 20 years on, are firms revisiting them (for example confidential computing).

## SaaS is not perfect

- Cost adds up. Vendors with double-digit growth targets split features into pricing tiers, and security features such as logging, monitoring, single sign-on, and multi-factor authentication often sit in costly enterprise tiers.
- No SaaS product fits every customer, so customers adapt their processes to the nearest affordable product.

## The promise of vibe coding

- "Vibe coding" means using AI to write code, often without human review. Experienced developers report big productivity gains and whole stacks in an afternoon. Code is far from perfect today. People with no technical background get code that is often unreliable or hard to maintain. Managers worry about quality, maintainability, and the developer career pipeline.
- Example: a startup got a SaaS renewal quote at twice the price and had an engineering lead vibe code a replacement of the core functions in a couple of hours. Large organisations also use AI for internal tools.
- Maturity models cited: Dan Shapiro's five levels ("spicy autocomplete to dark factory") and Steve Yegge's "Gas Town". The author says spread will follow three axes: service complexity, service importance, and the organisation's risk aversion.
- He says there are many issues today: poor code, "horrific security", slopsquatting, and new attack types. He still expects broad migration along those axes. The advice "all AI code must be reviewed by a human" is already "creaking at the seams". Over 5 years, AI-written code that no human has reviewed will be common in production.

## Getting security a seat at the table

Nobody yet knows what is needed to make the vibe-coded future safer. Obvious safeguards: models that write secure code by default; confidence in model provenance (not built to insert flaws); AI to review human and AI code. Open questions:
- How to use deterministic architecture (rules and code, not one AI limiting another) to limit what code can do, even if the code is malicious, compromised, or unsafe.
- What hosting platforms for AI-generated services enforce these controls even when the code is poor.
- How to use AI for hygiene (documentation, test cases, fuzzing, living threat models) for all software.
One large organisation that embraced vibe coding already gives even its smallest projects test coverage, automated security testing, and documentation comparable to critical software. AI could also keep URL allow-lists, refactor for readability, and rewrite critical components in a framework with secure defaults or in a memory-safe language. The author sees a possible future where AI code is more locked down than the best on-prem or SaaS product.

## The vibe future?

Some ideas can be developed now, for example using AI to harden hosting or code of a legacy, even end-of-life, critical application. Small, risk-tolerant firms already replace simple non-core SaaS. Larger, risk-averse firms build single-team tools. In 5 to 10 years the SaaS that survive will have a moat (critical function, regulation, hard to rebuild, or cross-customer data). IaaS and PaaS are less likely to be affected. The post does not advise anyone to start vibe coding, and says current risks exceed most organisations' tolerance. The author's call: security staff should understand the risks and explore the opportunities now, and should not try to block it as some tried with cloud.
