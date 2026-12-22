# Defense at AI speed: Microsoft's new multi-model agentic security system tops leading industry benchmark (MDASH) — Microsoft Security Blog (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/05/12/defense-at-ai-speed-microsofts-new-multi-model-agentic-security-system-tops-leading-industry-benchmark/
> Publisher: Microsoft Security Blog (Taesoo Kim, VP Agentic Security) · Date: 2026-05-12
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read, 16 min post). Condensed paraphrase.

## Introduction (no heading)

- Microsoft's Autonomous Code Security (ACS) team built MDASH, a multi-model agentic scanning harness. It runs more than 100 specialized agents across an ensemble of frontier and distilled models to find, debate, and prove bugs.
- Results Microsoft reports: 16 new Windows vulnerabilities in the networking and authentication stack (four Critical remote code execution); 21 of 21 planted bugs found with zero false positives on a private test driver; 96% recall on five years of confirmed MSRC cases in `clfs.sys` and 100% in `tcpip.sys`; 88.45% on the public CyberGym benchmark (1,507 tasks), about five points above the next entry.
- MDASH is used by Microsoft security teams and a few customers in a limited private preview.

## AI-powered vulnerability discovery at hyper-scale

- Several ACS members came from Team Atlanta, the DARPA AI Cyber Challenge winner (the post calls the competition a $29.5 million challenge).
- Why Microsoft code is hard: a large proprietary surface (Windows, Hyper-V, Azure) not in model training data; DevSecOps at scale where noise is costly; high-value targets.
- Joint work of ACS, MORSE (Microsoft Offensive Research & Security Engineering), and WARP (Windows Attack Research and Protection).

## MDASH design

- Pipeline stages: Prepare (source, language-aware indices, attack surface and threat model from past commits); Scan (specialized auditor agents emit candidates with hypotheses and evidence); Validate (debater agents argue for and against reachability and exploitability); Dedupe (collapse equivalent findings, for example by patch); Prove (build and run triggering inputs, for example with ASan for C/C++).
- Three properties: an ensemble of diverse models (heavy frontier reasoner, distilled models as cheap debaters, a second separate frontier model as independent counterpoint; disagreement is a signal); specialized agents built from past CVEs and patches; end-to-end pipeline with plugins (kernel calling conventions, IRP rules, lock invariants, IPC trust boundaries, codec state machines; a custom code-analysis database or a CodeQL database).
- Model-agnostic stages: testing a new model is one configuration change.

## Evaluation on unseen code

- StorageDrive: private sample driver used in Microsoft interviews, with 21 injected bugs (kernel use-after-free, integer handling, IOCTL validation gaps, locking errors). All 21 found, zero false positives, default configuration.

## 12 May 2026 Patch Tuesday cohort

- 16 CVEs found with MDASH: 10 kernel-mode, 6 user-mode; most reachable from the network without credentials.
- Critical RCE: CVE-2026-33827 (`tcpip.sys`, IPv4 SSRR option, use-after-free), CVE-2026-33824 (`ikeext.dll`, IKEv2 SA_INIT plus fragment, double-free, LocalSystem), CVE-2026-41089 (`netlogon.dll`, CLDAP `User=` filter stack overflow), CVE-2026-41096 (`dnsapi.dll`, crafted UDP DNS response heap out-of-bounds).
- Other CVEs in the table: CVE-2026-40413, 40405, 40406, 35422, 32209, 35424, 35423, 40414, 40401, 40415, 33096, 40399.
- Deep dive CVE-2026-33827: `Ipv4pReceiveRoutingHeader` drops its only reference to a reference-counted Path object, then reuses the pointer in Strict Source and Record Route handling. Concurrent cleanup (path-cache scavenger, flush routines, interface garbage collection) can free it. Patched in April 2026 Patch Tuesday.
- Deep dive CVE-2026-33824: IKEEXT (runs as LocalSystem in `svchost.exe`) copies a receive context with a flat `memcpy` after fragment reassembly (RFC 7383 SKF). The copy shares one heap pointer, so teardown frees it twice. Two UDP packets to UDP/500, no race. Reachable on hosts with an IKEv2 responder policy (RRAS VPN, DirectAccess, Always-On VPN, connection security rules). Patched in April 2026.
- Why single-model scans missed these: the lifetime error is not local (control flow between release and use); the clue is a correct version of the same pattern elsewhere (cross-file comparison); the second bug spans six source files.

## How capable is MDASH

- Recall on historical MSRC cases (retrospective, internal code): `clfs.sys` 96% on 28 cases over five years; `tcpip.sys` 100% on 7 cases. Microsoft says these do not predict future find rates.
- A CLFS-specific proving plugin builds triggering log files from a candidate finding.
- CyberGym: 88.45% of 1,507 tasks (188 OSS-Fuzz projects), next entry 83.1%, with generally available models, level 1 configuration. Failure analysis of the other ~12%: of findings that hit the wrong code area, 82% came from tasks with vague descriptions lacking function or file names; some PoCs used libFuzzer format where the task needed honggfuzz format.

## What this means

- The harness does the work and the model is one input. Validation separates a finding from a fix. The system absorbs model upgrades. Ask of any AI vulnerability tool what it does with the model and what survives when the next model arrives.
