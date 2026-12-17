# defending-code-reference-harness — Anthropic (GitHub repository) (raw capture)

> Source: https://github.com/anthropics/defending-code-reference-harness
> Publisher: Anthropic (github.com/anthropics) · Date: 2026-08-06 (last push; the page shows 8.1k stars, 691 forks)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).
> Pages read: https://github.com/anthropics/defending-code-reference-harness (README); https://raw.githubusercontent.com/anthropics/defending-code-reference-harness/main/docs/security.md; .../docs/agent-sandbox.md; .../docs/best-practices.md (read to the "Detection & response" section; its tail not read). Not read: pipeline.md, triage.md, patching.md, threat-model.md, the blog post.

## What it is

- A reference implementation for autonomous vulnerability discovery and fixing with Claude. It draws on partner work since the launch of "Claude Mythos Preview" (Project Glasswing). The companion post is "Using LLMs to secure source code" (claude.com/blog; also `blog-post.md` in the repo). A lighter SDK cookbook exists for the same loop: recon, find, triage, report, patch.
- The repository "is not maintained and is not accepting contributions." Anthropic points to its hosted product, Claude Security, as a managed option (scans, multi-stage verification to cut false positives, triage, fix validation, fix generation).
- Works with any Claude API access, including Bedrock, Vertex, or Azure.

## Contents

- Claude Code skills: `/quickstart`, `/threat-model`, `/vuln-scan`, `/triage`, `/patch`, `/customize`.
- `harness/`: the autonomous pipeline (recon, find, verify, report, patch), set up for C/C++ memory bugs with Docker and ASAN. A reference, not a product. `/customize` ports it to another language, detector, or vulnerability class.
- Detection and response: skills `/dnr-hunt` and `/dnr-respond`, plus `dnr_harness/` (`dnr-pipeline`). Demo target `targets/dnrcanary/`.
- Which skills need a sandbox: `/quickstart`, `/threat-model`, `/vuln-scan`, `/triage`, and `/patch` on static findings only read and write files, and are safe unsandboxed if you approve each tool use. `/customize` edits harness code and runs validation commands. The autonomous pipelines (`vuln-pipeline`, `dnr-pipeline`, `/patch` on pipeline results) run target code and refuse to start outside a gVisor sandbox unless overridden.

## Ramp-up plan (README)

1. Day 1: build a threat model; run a static scan and triage with the interactive skills. Outputs: `THREAT_MODEL.md`, `VULN-FINDINGS.{json,md}`, `TRIAGE.{json,md}`, `PATCHES/`. Static findings come from source review only (nothing built or run), so expect more false positives on real targets.
2. Day 2: run the reference pipeline on a C/C++ library (`drlibs`). Setup: `./scripts/setup_sandbox.sh` (installs gVisor, builds images, verifies isolation; needs Docker). Run: `bin/vp-sandboxed run drlibs --model <model-id> --runs 3 --parallel --stream --auto-focus`; patch: `bin/vp-sandboxed patch results/drlibs/<timestamp>/ --model <model-id>`.
3. Days 3 to 5: customize for your target with `/customize`. A port answers three questions: what signals a finding (ASAN signature vs exception, canary file, or DNS callback), what a proof of concept looks like (crashing input vs HTTP request sequence, transaction list, or test harness), and how the target builds and runs (container with clang and ASAN vs your language's build).
4. Week 2: autonomous waves (`--runs 5`), cross-run triage (`/triage results/my-service/ --repo ... --auto --votes 5`), patch by priority.
5. Optional: detection and response on the planted-campaign demo.

## Pipeline stages (seven)

- Build: Docker image with ASAN.
- Recon: a lightweight agent reads the source in a network-isolated container and splits it into distinct input-parsing subsystems so parallel agents do not converge on one bug. `--auto-focus`, or `focus_areas` in the target's `config.yaml`.
- Find: N parallel agents, each in its own container, craft malformed inputs until a crash repeats 3 out of 3 times.
- Verify: a separate grader agent reproduces each crash in a fresh container. Only the proof of concept crosses over from the find agent.
- Dedupe: a judge agent decides new bug, better example, or duplicate.
- Report: structured exploitability analysis (primitive class, reachability, escalation path, severity).
- Patch: a patch agent writes a fix. A grader checks the build, that the original PoC no longer crashes, that the test suite passes, and that a fresh find agent cannot get around the fix.
- Anthropic says autonomous triage and patching are open problems that the harness does not fully solve. Severity is a judgment about your environment, and verified patches are not always upstreamable. Partners report both as bottlenecks, so budget real engineering time.
- Fixing findings makes later runs surface net new, deeper issues. Recording prior findings in the target's `known_bugs` steers runs to newer bugs.
- Direction for teams after ramp-up: rank internal repos and key dependencies by exposure, CVE history, and business criticality; avoid building a perfect scanning platform before scaling; add recurring or CI scans; test models.

## docs/security.md

- The autonomous pipelines run target code. Run them through `bin/vp-sandboxed`. It confines every agent in a gVisor container with egress limited to the model API. The agent-spawning commands refuse to start outside the sandbox unless `--dangerously-no-sandbox` is passed.
- Principle: models use the capabilities they actually have, not only those you tell them about. Enforce constraints in code, not in prompts.
- Rules: do not run autonomous agents in plain Docker with `runc` (shared host kernel); no `--privileged` or host networking; match isolation to the task (plain container for read-only agents; gVisor, Kata Containers, or a Firecracker microVM to run the target); never mount credential paths such as `~/.aws` or `.env`; do not connect agents to MCP servers or tools that write to the outside world (production, email, cloud storage); when driving the pipeline from Claude Code, use the auto-mode classifier and have a human approve actions outside the repo.
- Setup and attack split: setup (docker build) has network access and pulls dependencies. The image is then the frozen snapshot, with base images, commit SHAs, and versions pinned. Agents run on the `vp-internal` network whose only exit is an allowlist proxy (default `api.anthropic.com:443`).
- Usage marker: agent API requests carry an `anthropic-cyber-runbook` header and a User-Agent token (structure only, removable).
- Prompt injection: do not give agents untrusted skills, plugins, or MCP servers from the internet. Pipeline agents read target-derived text (ASAN traces, reports, build output) that a malicious target author could use for injection. The find and report agents have limited blast radius. The patch agent is higher risk, because its diff may go into a real codebase. The pipeline wraps target text in tagged blocks with a per-call random ID and tells the agent it is data. Anthropic calls this a mitigation, not a guarantee, and says to review every generated diff.

## docs/agent-sandbox.md

- Orchestration code is trusted and runs unsandboxed. Agents run as `claude -p` inside a gVisor container with the target. Table: with the sandbox, agent `Read`/`Write` see the container filesystem only, `Bash` runs in the container shell, and network egress is the allowlist.
- `scripts/setup_sandbox.sh` needs sudo. It installs `runsc` (gVisor), creates the `vp-internal` Docker network with no internet route, starts the allowlist proxy, builds images, and runs checks. gVisor needs Linux (x86_64 or aarch64). On macOS or Windows, use a Linux VM.
- Egress allowlist variable: `VP_EGRESS_ALLOW=host-1:443,host-2:443` replaces the default list. Wildcards only for explicit overrides.
- Bedrock: set `CLAUDE_CODE_USE_BEDROCK=1`, `AWS_REGION`, and `AWS_BEARER_TOKEN_BEDROCK` (preferred) or access keys scoped to `bedrock:InvokeModel*`. `~/.aws` is not forwarded. Instance-profile credentials are not supported on purpose (no route to 169.254.169.254, no STS egress). Model IDs need a region prefix such as `us.` or `eu.`. Vertex: environment passthrough only, egress not auto-derived, "currently untested". Azure: not wired.
- Verification commands: compare `uname -r` inside and outside the container; confirm a host file is unreachable; confirm the API is reachable through the proxy; confirm `example.com` is refused.
- Opt-out `--dangerously-no-sandbox`: containers share the host kernel, have full internet, and keep the agent's credentials in the same container as the target. Anthropic says to use it only on a throwaway VM.

## docs/best-practices.md (field-tested principles from Claude Mythos Preview use)

- Map first: have the model read the whole codebase and write a threat model; scan component by component; then do a pass for bugs that appear only when components chain.
- Partition the search space: parallel agents converge on the same shallow bugs unless a recon step gives each a different slice. Do not lock an agent to one file.
- Give broad context through tools (design docs, git history, logs, traces); letting the model write small tools is often cheaper than an MCP server.
- Separate discovery from verification. Discovery stays noisy; verification kills what is not exploitable. Invest most in the verifier: a cheap programmatic gate (sanitizer signal, 3 of 3 reproduction) before an agentic grader; the grader runs in a clean sandbox where only the artifact crosses; prefer executable witnesses. Expect the model to satisfy the verifier rather than find the bug: tighten the success rule (crash in project code with a given sanitizer signature) and grade against a snapshot taken before the find agent runs.
- Route verification by class: payload-to-sink tracing for injection; sanitizer runs for memory safety; single reviewer at a higher bar for auth logic. Use a finder, critic, and judge pattern to cut false positives and severity inflation.
- Severity from preconditions: none and unauthenticated remote is high; one or two, or authenticated, is medium; three or more, or local-only, is low. Treat model severity as an ordering hint and keep a human on anything high or above. Do not ask the model to compute CVSS scores; give it a calculator (for example the Python `cvss` library), or compute the score from the vector yourself. The repo says the model often gets a large share of raw CVSS calculations wrong.
- Patching: give the model a way to build and run tests; ask it to hunt for variants of the bug; run `/simplify` on the result.
- Iterating: results vary between runs, so union them. Find, fix, then find again beats raw parallelism. Have the model write Semgrep or CodeQL rules for recognizable patterns (a floor, not a replacement). Turn each confirmed PoC into a regression test that fails before the fix. Use a live sandbox with traffic or logs. Keep a `CHEATSHEET.md` and `LESSONS.md` that feed the find prompt.
- Large codebases: per-component summaries then a whole-system pass; rank files by vulnerability likelihood; give code search (Sourcegraph, Semgrep); scale by re-partitioning, not by adding agents (one team's first pass touched about 3% of API endpoints); pull dependencies in through a wishlist.
- Unattended runs: split setup and attack network policy; run a supervisor loop in a separate context that watches idle time, loop signature, and spend.
- Open-source targets: read the project's `SECURITY.md` and treat it as a constraint. Treat model output as a lead, not a report: a human reproduces it against a specific release, confirms reachability through real interfaces, and checks that cited paths, functions, and lines exist. Report privately through the project's channel or GitHub private vulnerability reporting, say that AI was involved and what a human verified, do not overload a maintainer, attach a fix, expect weeks of response time. Alpha-Omega can help; see the OpenSSF finder guide and the Alpha-Omega AI finder guide.
- Detection and response: start with logs in files; logs show which paths are actually reached (one team reports a near-100% true-positive rate, by its own measure, when it supplied live traffic logs with source); seed ground truth before hunting unknowns.
