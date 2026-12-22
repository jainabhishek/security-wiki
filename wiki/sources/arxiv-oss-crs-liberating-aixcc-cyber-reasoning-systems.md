---
title: "OSS-CRS: Liberating AIxCC Cyber Reasoning Systems for Real-World Open-Source Security"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrew Chin, Dongkwan Kim, Yu-Fu Fu, Fabian Fleischer, Youngjoon Kim, HyungSeok Han, Cen Zhang, Brian Junekyu Lee, Hanqing Zhao, Taesoo Kim
date: 2026-03-09
source_url: https://arxiv.org/abs/2603.08566
source_path: raw/arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems.md
source_id: S256
publisher: arXiv (Georgia Institute of Technology, Microsoft); OpenSSF project
evidence: preprint
edition: arXiv v2 (2026-03-25)
tags: [aixcc, cyber-reasoning-system, oss-fuzz, openssf, atlantis, autonomous-patching]
---

# OSS-CRS: Liberating AIxCC Cyber Reasoning Systems for Real-World Open-Source Security

> An open framework that runs the DARPA AIxCC cyber reasoning systems on a local machine against OSS-Fuzz projects, with per-system LLM budgets.

## Summary

DARPA's AI Cyber Challenge produced seven open-source systems that find, confirm, and patch bugs. The authors found that none could run outside its original cloud. They name three barriers: duplicated infrastructure, lock-in to Azure and Kubernetes, and monolithic design.

OSS-CRS fixes this with a three-phase workflow (`prepare`, `build-target`, `run`), one config file (`crs-compose.yaml`), a library (`libCRS`) for exchanging artifacts and validating patches, per-system CPU, memory, network, and LLM-dollar limits, and a LiteLLM proxy. The authors ported the first-place system, ATLANTIS, and ran it on 8 OSS-Fuzz projects. It found 10 new bugs, 3 of high severity.

## Key points

- Each CRS makes a proof of vulnerability (PoV) and a patch checked by rebuild, PoV rerun, and regression tests.
- One CRS run can cost over $1,000 per hour without a budget cap (AIxCC gave each team $50,000 in LLM credits).
- Experiment: 32 cores, 128 GB RAM; 24 hours per project; $50 LLM budget per campaign; Claude and GPT-4o.
- Of 10 findings: 3 fixed upstream, 1 confirmed, 6 pending. Authors reviewed every patch by hand before they sent it.
- Porting took about 1 to 4 person-days per component.
- Limits: one CRS ported; OSS-Fuzz format required; LLM output varies between runs; no comparison between CRSs yet.

## Practical takeaways

- Put a dollar cap on each AI bug-finding job. Use one proxy with one API key per job, as OSS-CRS does.
- Run AI bug-finding in containers with separate networks and fixed CPU and memory limits.
- For a project that already has OSS-Fuzz harnesses, you can run OSS-CRS locally and use the PoV plus validated-patch pattern. Always review the patch by hand.
- Use a pull-request diff or SARIF report as the input for CI checks.
- Do not send unreviewed AI findings to maintainers. The paper names the curl and FFmpeg complaints as the cost of that.

## Entities

[[darpa]], [[openssf]], [[oss-fuzz]], [[google]], [[claude-code]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[fuzzing]], [[ci-cd-security]], [[agent-sandboxing]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- Preprint. Peer review is not shown on the page.
- ATLANTIS in its competition form needs over 20 Azure VMs and 42 TiB of storage.
- The `concolic` component gave 1.7% of ATLANTIS results in the competition, so the authors left it out.

## Connections

- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]: the ATLANTIS paper. OSS-CRS ports that system.
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]: cited as a benchmark for LLM security agents.
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: Anthropic uses a simpler agent scaffold on the same OSS-Fuzz style targets.
