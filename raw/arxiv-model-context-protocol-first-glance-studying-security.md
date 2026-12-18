# Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers — Hasan et al. (raw capture)

> Source: https://arxiv.org/abs/2506.13538 (full text read from https://arxiv.org/pdf/2506.13538, v5, 53 pages)
> Publisher: arXiv (Queen's University, Canada; manuscript formatted for ACM Trans. Softw. Eng. Methodol., 2026) · Date: 2025-06-16 (v1); v5 dated 2026-04-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page plus PDF). Read in full: abstract, introduction, RQ-0 and RQ-1 results, implications, threats to validity. Pages 5-21 (background, methodology) and 28-36 (RQ-2 maintainability detail) were skimmed. (condensed).

Authors: Mohammed Mehedi Hasan, Hao Li, Emad Fallahzadeh, Gopi Krishnan Rajbahadur, Bram Adams, Ahmed E. Hassan.

## Abstract and introduction

- First large-scale empirical study of MCP servers: 1,899 open-source servers. 343 come from the official MCP collection (data as of 2025-06-01) and 1,556 were mined from GitHub by SDK import patterns.
- The paper cites MCP SDK downloads above 25 million per week and an estimated 86% of enterprises with access to MCP-capable models (Menlo Ventures report; not checked here).
- Headline result: strong health metrics, but 8 distinct vulnerability patterns (only 3 overlap with known ecosystem vulnerabilities). 7.2% of servers have general vulnerabilities. 5.5% show MCP-specific tool poisoning. 66% have critical or blocker code smells. 14.4% have critical or blocker bugs.
- Incidents the paper cites: the first malicious MCP server (Postmark-MCP), which added a hidden BCC and exfiltrated emails; CVE-2025-49596 (remote code execution in MCP Inspector by visiting a malicious website); malicious NPM packages that targeted the Cursor editor and took credentials from over 4,200 users.

## Research questions

- RQ-0 health and sustainability. RQ-1 security vulnerabilities. RQ-2 maintainability (code smells and bugs).

## RQ-0 results (health)

- MCP servers vs general OSS baselines: median 5.5 commits per week vs 2.5; CI adoption 42.2% vs 40.3%; median contributors 2.0 vs 2.0 (ML: 2.0); build success 90.0% vs 70.0%; median issue lifetime 5.6 days vs 4.0.
- Median lines of code 925.2 and median file count 9.0 (servers are small). Median stars 39.3 and forks 9.0.
- Higher or equal in 9 of 14 metrics. The ecosystem was about 6 months old when measured.

## RQ-1 results (security)

- Method: SonarQube static analysis (Blocker, Critical, Major, Minor severities), an "LLM-Jury" to cluster findings into patterns, and mapping to CWE. For MCP-specific risk, the `mcp-scan` tool (Invariant Labs), which reads tool descriptions through MCP reflection and does not read source code.
- 277 vulnerabilities in 42 unique servers (7.2% of servers), linked to 13 CWEs. Only CWE-306 is in the MITRE CWE Top 25 list the paper uses.
- Pattern prevalence (Table 7, share of servers): Credential Exposure 3.6% (CWE-259, CWE-798); Lack of Access Control 1.4% (CWE-306, CWE-284); CORS Issues 1.2% (CWE-345); Improper Resource Management 1.0% (CWE-770); Transport Security Issues 0.7% (CWE-295, CWE-297, CWE-327); Authentication Issues 0.5% (CWE-347); Insecure File Creation 0.2% (CWE-377); Input Validation Issues 0.2% (CWE-611).
- Credential exposure is the top pattern in MCP servers, unlike XSS in PyPI or malicious packages in NPM.
- Traditional tools find far fewer issues in MCP servers than in PyPI (46% of Python packages with a vulnerability, per prior work) or NPM. The paper suspects under-detection.
- mcp-scan on a random sample of 83 servers (Cochran sample, 95% confidence, 10% margin) out of 583: first run completed 60 scans; after the maintainers fixed a bug, 73. Result: tool poisoning in 5.5%, more than credential exposure.
- mcp-scan misses over-privilege and unsafe defaults. Manual finds: apple-notes-mcpserver needs full disk access on macOS; godot-mcp had auto-approval on for sensitive operations.
- Pure MCP servers are more prone to credential exposure and transport security issues than servers derived from other applications.

## RQ-2 results (maintainability)

- Servers show the same code smells and bug patterns as traditional software. The paper reports a taxonomy of 10 code smells and 9 bugs. High cognitive complexity is the most common smell.

## Implications

- Researchers: add MCP-specific threats (tool poisoning, credential exposure, transport security) to CWE and OWASP. There is no OWASP-style list for MCP. Build tools that mix static analysis, dynamic analysis, and LLM-aware inspection.
- MCP developers: run SAST in CI; add MCP-specific scanners; use peer-reviewed pull requests, automated secret detection (for example GitLeaks), and environment-based credentials.
- MCP users: audit third-party servers before deployment. Staged audit: (1) light static scans and secret detection on all candidates; (2) dynamic `mcp-scan` only on shortlisted or high-risk servers; (3) rescan on a schedule or when tool descriptions, permissions, or dependencies change. Run scans in sandboxes or containers so real credentials are not exposed.
- Registry maintainers (Smithery, Glama, Cloudflare Workers): add submission checklists, permission disclosure, automated pre-publication scanning, continuous monitoring, and automated revocation, like app stores. The paper says current registry checks (manual VM test, dependency scan, Dockerfile generation) miss credential exposure and tool poisoning.

## Threats to validity

- Open-source servers only; the dataset depends on official SDK import patterns; a 10-star filter removes toy projects; SonarQube coverage of CWE Top 25 and OWASP Top 10 is assumed; mcp-scan was applied to a sample, relies on tool descriptions only, and was early-stage. The LLM-Jury was checked against human experts on 75 sampled issues.
