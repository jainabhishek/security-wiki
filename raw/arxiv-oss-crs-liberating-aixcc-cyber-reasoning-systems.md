# OSS-CRS: Liberating AIxCC Cyber Reasoning Systems for Real-World Open-Source Security — Chin et al. (raw capture)

> Source: https://arxiv.org/abs/2603.08566 (full text read from https://arxiv.org/pdf/2603.08566, v2)
> Publisher: arXiv (cs.CR); authors Andrew Chin, Dongkwan Kim, Yu-Fu Fu, Fabian Fleischer, Youngjoon Kim, HyungSeok Han, Cen Zhang, Brian Junekyu Lee, Hanqing Zhao, Taesoo Kim (Georgia Institute of Technology, Microsoft) · Date: 2026-03-09 (v1); v2 2026-03-25
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the PDF (10 pages read; the ethics and reference pages skimmed). Condensed paraphrase. Project page: https://github.com/ossf/oss-crs (OpenSSF project).

## Abstract

DARPA's AI Cyber Challenge (AIxCC) produced seven cyber reasoning systems (CRSs) that find, confirm, and patch bugs. All seven are open source but hard to reuse outside their teams, because each depends on the competition cloud, which no longer exists. OSS-CRS is an open, locally deployable framework that runs and combines CRS techniques against real open-source projects, with budget-aware resource management. The authors ported the first-place system (ATLANTIS) and found 10 previously unknown bugs (3 high severity) in 8 OSS-Fuzz projects.

## 1. Introduction

- AI-written vulnerability reports burden maintainers. The curl project ended its bug bounty after AI submissions overwhelmed reviewers. FFmpeg maintainers called Google's patch-less reports "CVE slop". In both cases automation stops at discovery.
- Each AIxCC CRS confirms a bug with a proof of vulnerability (PoV) and writes a patch validated against that PoV.
- Three deployment barriers, from reading all seven finalist codebases: (1) infrastructure duplication, (2) cloud lock-in (Azure and Kubernetes), (3) monolithic design. ATLANTIS needs over 20 Azure virtual machines.
- OSS-CRS uses the OSS-Fuzz project format as its target interface, so any integrated CRS can target over 1,000 OSS-Fuzz projects.

## 2. Background

- A CRS finds a bug (PoV: an input that triggers a crash or sanitizer violation), then fixes it (rebuild, rerun the PoV, run tests). Inputs: a source tree, a commit diff, a SARIF report, or a seed corpus.
- Practical settings: CI/CD (submit a pull-request diff, get a PoV or "no bug"), practitioners (turn static-analysis findings into validated patches under a spending cap), research (run several CRSs on the same inputs).
- LLM cost: AIxCC gave each team $50,000 in LLM credits. Without budget controls one CRS run can cost over $1,000 per hour.
- Table 1 (finalists): ATLANTIS (9+ components, Terraform and Kubernetes, Kafka/PostgreSQL/Redis; not local, not composable); BUTTERCUP (14+); ROBODUCK (1); FUZZINGBRAIN (4); ARTIPHISHELL (53); BUGBUSTER (16); LACROSSE (3+). Five of seven use LiteLLM as the LLM gateway. None is composable. Only four have a post-competition local mode.
- Barrier 2 detail: ATLANTIS needs 20+ Azure VMs, 42 TiB of cloud storage, and Azure SDK calls to scale node pools.
- Barrier 3 detail: techniques differ (LLM input mutation and hybrid fuzzing, LLM-first PoV generation, grammar fuzzing, multi-agent patching, ensembles of LLM strategies), but no CRS exposes component interfaces.

## 3. System design

- OSS-CRS is a platform, not a CRS. Three-phase lifecycle: `prepare` (build CRS images), `build-target` (compile the target), `run` (launch all CRS containers). One configuration file, `crs-compose.yaml`, sets CRSs, resources, and LLM settings.
- Targeted analysis: a code diff (delta analysis, directed fuzzing), or bug candidates as SARIF reports.
- `libCRS` is a Python library injected into every CRS container. Commands: `submit-build-output`, `register-shared-dir`, `register-submit-dir`, `register-fetch-dir`, `submit`, `fetch`, `apply-patch-build`, `run-pov`, `run-test`. A builder sidecar restores a snapshot of the compiled target, applies a patch diff, and rebuilds incrementally. Its cost counts against the CRS allocation.
- Resource control: `cpuset` pinning and `mem_limit` through Docker cgroups; per-CRS `llm_budget` in US dollars; one Docker network per CRS; CRSs exchange data only through files; a flat Docker design instead of Docker-in-Docker.
- LLM service: a LiteLLM proxy with one OpenAI-compatible endpoint, model aliases (for example `claude-sonnet`), and one API key per CRS with its own budget. The proxy rejects requests over budget.
- An exchange sidecar deduplicates and syncs artifacts (seeds, PoVs, patches, bug candidates) across CRSs.

## 4 and 5. Porting and results

- Ported ATLANTIS-MULTILANG, ATLANTIS-JAVA (Jazzer), and ATLANTIS-C (libAFL). Dropped Kubernetes, merged three LiteLLM proxies into one, dropped concolic execution (it contributed 1.7% of results in the competition). Authors also wrote CLAUDECODE, a CRS that patches crashes found by other CRSs.
- Setup: 8 OSS-Fuzz projects in C/C++ and Java (3 kLoC to 1,960 kLoC), not cherry-picked. One machine with 32 cores and 128 GB RAM, Ubuntu 22.04, Docker 27. 16 cores and 64 GB per campaign, 24 hours per project, $50 LLM budget per campaign (Claude and GPT-4o).
- Results: 10 previously unknown bugs, 3 high severity. Status at writing: 3 fixed upstream, 1 confirmed, 6 pending. Most are memory-safety bugs in C. Others include CWE-476, CWE-674, CWE-681.
- Patches: the LLM writes a minimal unified diff from the crash trace and root-cause analysis. `libCRS` validates it (rebuild, rerun PoV, run tests). The authors reviewed every patch by hand before submitting it.
- Disclosure used GitHub Security Advisories and direct email. Details wait 30 days after a fix.

## 6. Discussion and limits

- Porting effort: about 3 person-days (MULTILANG), over 4 (ATLANTIS-C), about 1 each (ATLANTIS-JAVA, CLAUDECODE).
- Limits: one CRS ported; targets must fit the OSS-Fuzz format (build script, container, at least one fuzz harness); LLM non-determinism, so results reflect specific models and prompts; results show feasibility, not a comparison of CRSs.
- Roadmap: cross-CRS technique analysis, a CRS benchmark suite (like FuzzBench for fuzzers), broader targets.
- Ethics: dual-use risk is acknowledged. All runs used isolated local containers. Bugs went to maintainers first.
