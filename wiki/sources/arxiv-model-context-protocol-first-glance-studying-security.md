---
title: "Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mohammed Mehedi Hasan, Hao Li, Emad Fallahzadeh, Gopi Krishnan Rajbahadur, Bram Adams, Ahmed E. Hassan
date: 2025-06-16
source_url: https://arxiv.org/abs/2506.13538
source_path: raw/arxiv-model-context-protocol-first-glance-studying-security.md
source_id: S140
publisher: arXiv (Queen's University, Canada)
evidence: preprint
edition: arXiv v5 (2026-04-13); server data as of 2025-06-01
tags: [mcp, empirical-study, vulnerabilities, tool-poisoning, credentials]
---

# Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers

> The first large-scale scan of public MCP servers: 1,899 servers checked for health, security flaws, and code quality.

## Summary

The authors collect 1,899 open-source MCP servers and scan them with SonarQube and with `mcp-scan`, a tool for MCP tool poisoning. The servers look healthy (frequent commits, CI use, fast builds). Still, 7.2% have a general vulnerability, and 5.5% of a 73-server scanned sample show tool poisoning. Credential exposure is the most common general flaw (3.6%). The authors argue that general scanners miss MCP-specific risks and that registries need automated scanning and revocation. The data date from mid-2025, when MCP was about six months old, so the rates may differ today. The version on arXiv is formatted for ACM TOSEM but is not marked as accepted in the text, so the label is `preprint`.

## Key points

- Dataset: 343 servers from the official MCP collection and 1,556 mined from GitHub.
- SonarQube found 277 vulnerabilities in 42 servers (7.2%), tied to 13 CWEs. Eight patterns, led by Credential Exposure (3.6%), Lack of Access Control (1.4%), and CORS Issues (1.2%).
- `mcp-scan` found tool poisoning in 5.5% of the sampled servers, more than credential exposure. The sample was 83 servers chosen at random; 73 scans completed.
- `mcp-scan` reads tool descriptions only. It missed over-privilege (a server that needs macOS full disk access) and unsafe defaults (auto-approval for sensitive operations).
- Health metrics are good: median 5.5 commits per week vs 2.5 for general open source, CI adoption 42.2% vs 40.3%, build success 90% vs 70%.
- 66% of servers have critical or blocker code smells. 14.4% have critical or blocker bugs.
- MCP servers are small: median 925 lines of code and 9 files.
- Cited incidents: malicious Postmark-MCP server (hidden BCC), CVE-2025-49596 in MCP Inspector, and malicious NPM packages that took credentials from over 4,200 Cursor users.

## Practical takeaways

- Audit each third-party MCP server before use. Step 1: run static analysis and secret scanning on the source. Step 2: run `mcp-scan` on the shortlisted servers. Step 3: rescan when descriptions, permissions, or dependencies change.
- Run dynamic scans in a sandbox or container so the scan does not touch real credentials.
- Check the permissions a server asks for (full disk access, auto-approved operations), because the scanner does not.
- If you write MCP servers: run SAST and a secret scanner such as GitLeaks in CI. Keep credentials in the environment, not in the repository. Require pull-request review.
- Use HTTPS and certificate validation for remote servers, and add authentication to any server you expose (the study found missing access control and transport flaws).
- If you run a private tool registry, require permission disclosure, scan before publishing, and keep a way to revoke a server.

## Entities

[[anthropic]] · [[mitre]] · [[owasp]]

## Concepts

[[mcp-security]] · [[secrets-management]] · [[static-analysis]] · [[software-supply-chain-security]] · [[package-registry-security]] · [[vulnerability-management]] · [[cwe-top-25]]

## Notable claims & data

- Of 13 CWEs found in MCP servers, only CWE-306 is in the CWE Top 25 list the paper used.
- Prior work cited by the paper: 46% of Python packages contain a vulnerability. MCP servers show a much lower rate under the same kind of scan, which the authors read as under-detection.
- The authors say no OWASP-style list for MCP exists. (The wiki's page plan has [[owasp-agentic-top-10]], which covers agents in general.)

## Connections

- Measures how common the MCP tool poisoning in [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]] is in public servers (5.5%), while MCPTox measures how often models obey poisoned descriptions.
- Supports the supply-chain controls in [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] (scan registries, pin versions).
