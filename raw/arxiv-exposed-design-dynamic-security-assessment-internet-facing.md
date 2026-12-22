# Exposed by Design: A Dynamic Security Assessment of Internet-Facing MCP Servers at Scale — Padilla (raw capture)

> Source: https://arxiv.org/abs/2608.00150
> Publisher: arXiv (cs.CR; author Nicolas Padilla, CobaltoSec, independent researcher) · Date: submitted 2026-07-31 (v1, 13 pages)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the PDF https://arxiv.org/pdf/2608.00150 (all 13 pages read; condensed paraphrase).

## Abstract
- MCP launched November 2024; over 21,000 server instances were detectable (Censys snapshot, May 2026). This is the first dynamic behavioral assessment of internet-facing MCP servers.
- Method: passive discovery across 11 sources (crt.sh, HuggingFace, GitHub, npm, Smithery, PyPI, Censys, FOFA, Shodan, glama.ai, pulsemcp.com), then active testing with Corvus (34 test modules, 10 MCP-specific vulnerability classes).
- Four measurement runs in July 2026: 640 production MCP servers confirmed, 414 dynamically audited, 68 reportable vulnerabilities.
- 91.8% of audited servers (380 of 414) lack OAuth. 687 tool instances expose shell execution with no access control. 41.6% of confirmed servers (193 of 464) vanished between Run 3 (2026-07-21) and Run 4 (2026-07-24).

## MCP Security Top 10 (MST-10) taxonomy used
MCP01 Tool Poisoning; MCP02 Insufficient Access Control; MCP03 Prompt Injection via Tool Output; MCP04 Resource URI Manipulation / SSRF; MCP05 Schema Bypass; MCP06 Command Injection; MCP07 Sensitive Data Exposure; MCP08 Authentication Deficiencies; MCP09 Denial of Service (not tested, for ethical reasons); MCP10 Supply Chain.
- Corvus: 13 static and 21 dynamic modules; Streamable HTTP and legacy SSE; SARIF 2.1.0 output; open source. Discovery tool is called Petrel.

## Results
- Candidate pool: 3,485 URLs (Run 2, July 18) to about 4,110 by late July. Raw confirmations per run: 72, 140, 464, 296 (972 total, 640 unique).
- Table V (servers affected, max severity): Authentication Deficiencies MCP08 380 HIGH; Tool Poisoning MCP01 47 CRITICAL; Command Injection MCP06 38 CRITICAL; SSRF MCP04 29 CRITICAL; Resource URI Manipulation MCP04 24 HIGH; Schema Bypass MCP05 31 MEDIUM; Token Exposure MCP07 18 HIGH; Protocol Fuzzing Acceptance MCP05 52 MEDIUM; Prompt Injection MCP03 22 HIGH; Supply Chain Indicators MCP10 14 MEDIUM. Counts may overlap.
- Authentication types seen: none, static bearer tokens (often predictable or empty), API keys in headers, OAuth 2.0. Most servers were none or static bearer.
- 687 tool instances advertise shell primitives (names like `bash_execute`, `run_command`, `exec`) reachable through `tools/call` with no credential. (The text counts them over the 640 confirmed pool in one place and the broader confirmed set in another.)
- 68 findings filed as GitHub Security Advisories: 19 public, 49 under a 90-day embargo, with a Tier-A batch due October 2026.
- Case studies: (1) SQL injection in lectorium-corpus-mcp (GHSA-m8qh-p8m5-8c48, CRITICAL), payload `' OR 1=1 --`, patched. (2) SSRF to cloud metadata in epwforge (GHSA-r9fx-qwmc-rvx3, HIGH): `fetch_url` tool, 11.9 s response against `http://169.254.169.254/latest/meta-data/` versus 0.3 s baseline; fixed with a domain allowlist. (3) Prompt template injection in frootai (GHSA-5h8f-r9g8-5w5p, HIGH): user input interpolated into the system prompt; patched by escaping delimiters.
- Churn: 41 CRITICAL servers in Run 3, 9 (22%) gone in Run 4. Disappearance does not prove a fix. Likely cause: servers run as CI artifacts, serverless functions, or per-session containers.

## Discussion
- The author calls the authentication gap structural: MCP began with stdio, where the OS isolates processes. HTTP came later with no enforced authentication default. The `npx @modelcontextprotocol/create-server` path yields an unauthenticated HTTP server. Compared to early Elasticsearch and Redis, and to Mirai-era IoT.
- Recommendations: SDKs enforce OAuth 2.1 by default for HTTP; the specification should require an explicit opt-out; registries show authentication posture as metadata; hosting platforms scan for unauthenticated shell-capable tools.

## Limitations (author's)
- HTTP only, no stdio. 640 servers is a lower bound. 414 of 640 (64.7%) fully tested, with unknown selection bias. Heuristic detection (timing, response differences); no precision or recall measured; the 68 findings were manually verified by one author. Single researcher; findings may not replicate because of churn.
