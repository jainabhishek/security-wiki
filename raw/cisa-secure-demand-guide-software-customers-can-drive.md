# Secure by Demand Guide: How Software Customers Can Drive a Secure Technology Ecosystem — CISA (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/secure-demand-guide
> Publisher: CISA · Date: original issue date not shown on the page; page datetime 2026-12-14 (fact sheet; PDF 827.38 KB linked)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The page holds the full fact sheet text; the PDF was not fetched.

## Overview

- Secure by design: vendors treat security as a core factor from the start of product development. Buyers must demand it during procurement, because vendors build what customers ask for.
- The guide is the buyer-side counterpart of CISA's Secure by Design guidance, which names three principles: take ownership of customer security outcomes; embrace radical transparency and accountability; build organizational structure and leadership for these goals.
- Many procurement checks focus on enterprise security (the vendor's own infrastructure and compliance). Few focus on product security (how safe the shipped product is). This guide targets product security.
- Use it in three stages: before procurement (ask questions), during procurement (put requirements in the contract), after procurement (keep assessing outcomes).
- Related resources named: CISA Software Acquisition Guide (C-SCRM), Minimum Viable Secure Product (MVSP), CISA Secure by Design Pledge, NIST SSDF.

## Artifacts to collect

From the vendor: an SBOM listing third-party components; roadmaps that remove classes of vulnerability, such as a memory safe roadmap.
Buyers can check themselves: baseline logging and single sign-on (SSO) in the base product; a public vulnerability disclosure policy; timely and correct CVE records; whether the vendor signed the Secure by Design Pledge and published progress reports.

## Questions by area

### General

- Has the vendor taken the Secure by Design Pledge and published progress reports?
- How does the vendor make security patches simple to install? Does it support automatic updates?

### Authentication

- Standards-based SSO at no extra cost?
- If the vendor manages authentication, are MFA or phishing-resistant options such as passkeys on by default and free?
- Default passwords eliminated? CISA defines a default password as one shared by every instance by default. Replace with random, instance-unique passwords. MFA is "the greatest defense" against password attacks, and phishing-resistant MFA gives more protection.

### Eliminating classes of vulnerability

- Which classes has the vendor systematically removed? For the rest, is there a roadmap?
- Named tactics: parameterized queries (SQL injection); web template frameworks with built-in cross-site scripting protection; a prioritized move to memory safe languages and new products in memory safe languages (links to CISA's memory safe roadmaps guide); secure building-block libraries that make a class of bug impossible or much harder.
- CISA reasoning: most exploited vulnerabilities come from classes that can be prevented at scale.

### Evidence of intrusions

- Security logs in the baseline product. For cloud and SaaS vendors: keep and provide logs for at least six months at no extra charge.
- Logs should cover configuration changes and reads; identity events (sign-in, token creation) and network flows where relevant; data access or creation of business-relevant data.

### Software supply chain security

- Does the vendor produce an SBOM in a standard machine-readable format, listing all third-party and open source dependencies, and share it with customers?
- How does the vendor vet open source components and support contributions back (for example through an open source program office, OSPO)? CISA says treat dependency security as an extension of your own.

### Vulnerability disclosure and reporting

- Accurate CWE and CPE fields in every CVE record?
- A published vulnerability disclosure policy that authorizes testing by the public?
- CISA says CVEs are valuable even for SaaS products, though this is only now becoming standard practice.

## Further information

CISA Secure by Design page; Software Acquisition Guide; MVSP; the Pledge; NIST SSDF; regional Cybersecurity Advisors; SecureByDesign@cisa.dhs.gov; an anonymous product survey.
