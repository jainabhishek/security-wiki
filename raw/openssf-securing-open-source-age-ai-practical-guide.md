# Securing Open Source in the Age of AI: A Practical Guide — OpenSSF and CNCF (raw capture)

> Source: https://openssf.org/resources/securing-open-source-in-the-age-of-ai-a-practical-guide/
> Publisher: OpenSSF and CNCF (Linux Foundation) · Date: Version 1.0, May 2026 (listed 2026-05-15)
> Authors: Chris Aniszczyk (CNCF), David A. Wheeler (OpenSSF), Christopher "CRob" Robinson (OpenSSF)
> Captured: 2026-12-22 with `tools/pdftext.swift` from the 20-page PDF (all pages read; condensed paraphrase). The publisher gives the PDF through a download form. The repository owner filled in the form and supplied the file. The PDF is not in this repository.

## Executive summary (p. 2)

- Three audiences: maintainers who receive AI-made contributions and reports, security engineers and researchers who use AI tools, and the wider community.
- Main claim: AI does not change the fundamentals (least privilege, small attack surface, coordinated disclosure, proactive security engineering). It changes the speed of attacks, reports, and fixes.

## Introduction (p. 3)

- Early AI reports were mostly "AI Slop". A few months into 2026 the authors saw a marked improvement in report quality. They give no figures.
- The advice comes from maintainers, security engineers, and other stakeholders.

## The realities of LLMs (p. 5-7)

- Frozen in time: a model knows its training data. It needs extra context to use newer facts.
- Duplicate reports: many people scan the same code with the same tools at the same time, so projects receive more duplicates. The authors expect AI to help with triage and deduplication. Maintainers need access to the tools, time to learn them, and time to act on findings.
- Severity: no third party can rate your risk, because it does not know your controls, configuration, or adjacent systems. External ratings, from people or AI, are often too high. Review each report in your own context.
- Data and prompt quality: models learned from good and bad code. Effective use needs more expertise, not less. Pair prompts with evaluation, repeatable test prompts, regression tests, and measured outcomes such as fewer false positives and shorter time to triage.
- Costs: subscriptions, tokens, infrastructure, and energy. Few guardrails stop a user from spending a whole budget on one task. A smaller model that fits the task is cheaper. Sometimes no AI is the better choice.

## Maintainers' guide: set up the project (p. 8-9)

- Security policy: publish how to report defects and how you handle them (`SECURITY.md` or similar). Consider a private channel.
- Reporting guidelines: state your position on AI-made content. Say what an acceptable report needs: a private proof of concept, the affected code section, how to exploit it, and possibly a proposed patch.
- AI policy: consider a policy that is easy to find and that lists what AI content you refuse. The guide points to the Kubernetes policy as an example.
- Threat model: document intended use, acceptable deployments, and known concerns. Use the four questions, STRIDE, or tooling. Name the configurations that are forbidden or not of concern, so you can decline reports that need root access or a configuration you warn against.

## Maintainers' guide: use AI for security (p. 9-11)

- Context matters most. Give the tool specific, focused data. MCP and RAG are not guardrails by default.
- A persona prompt alone is not enough. The guide cites studies (catherinetony2024, connordilgren2025) in which a persona prompt alone gave less secure results, and says that this may not hold for the newest models.
- Skills: add focused material such as the OWASP Top 10, MITRE ATT&CK, and the OpenSSF Concise Guides.
- Hosted or local models: large public models are shared, and some use your data for training. Open or small models on your own hardware keep data inside your trust boundary, with fewer advanced features.
- Named tools: MLSecOps Practical Guide, OSS-CRS (OpenSSF with AIxCC teams), Kusari Inspector (free for qualifying projects), OpenSSF Personas, and the Secure Agentic Framework (SAF).
- Formula: good prompt, good context (code and scan results), and good model give good results.

## Things to watch out for (p. 11-13)

- Hallucinated code, and advice to install old, vulnerable dependencies as the secure choice.
- Slopsquatting: models from different providers suggest the same non-existent packages with surprising consistency. Attackers register those names. The guide gives no rate and names no incident.
- Check model output before you merge it.
- Forks: the authors expect more downstream forks, partly because of EU Cyber Resilience Act deadlines and fines. A fork costs parity work and confuses users about which project is current. Help upstream before you fork.
- Malicious packages and models: check origin. Signing, including model signing, helps only when someone verifies the signature. Pair it with attestations such as SLSA.
- Free courses: LFEL1012 (Secure AI/ML-Driven Software Development) and LFD121 (Developing Secure Software).

## Researchers' guide: disclosure with AI (p. 14-16)

- One vulnerability report can take a developer 1 to 8 hours to review. The guide gives no source for the range.
- Follow the project's reporting rules. Learn the right people and format first.
- Give the project a proof of concept or proof of vulnerability in private. Do not publish it before a fix is out.
- Include a proposed patch where possible: "Fixes are more important than findings." Reports in volume with no proof and no patch add work.
- Provide test cases, so the defect does not return.
- Expect that someone else already found the bug.
- Say whether and how you used AI. Be brief and clear. Respect a project that refuses AI-made code or analysis.

## Where we all go from here (p. 17-18)

- The authors point to Project Glasswing and to AIxCC teams that donate their systems as open source.
- They worry about a split between projects that can pay for these tools and projects that cannot.
- Organizations still do not update fast enough. The authors advise least privilege, minimal images, rebuild and redeploy, and default deny.
- An OpenSSF working group is writing down practices for AI use in disclosure, and a survey is open.
