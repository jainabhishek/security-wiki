# A thousand fewer paths to root — OpenAI (raw capture)

> Source: https://openai.com/index/a-thousand-fewer-paths-to-root/
> Publisher: OpenAI (Security, Publication; OpenAI Cyber team) · Date: 2026-11-04
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). All figures are OpenAI's own.

## Headline

- OpenAI built an autonomous pipeline for vulnerability discovery, exploitation, and patching. One run with an upcoming cyber model, in a controlled research environment, validated and generated patches for 948 Linux local privilege escalation (LPE) vulnerabilities at an API cost of $1.2 million.
- Funnel: 2,308 candidate kernel findings, 1,724 dynamically reproduced vulnerabilities, 291 information-leak proofs of concept, 948 distinct LPE exploits (root for an unprivileged local user). Human researchers reviewed outputs before reporting.
- Background: in June (2026), as part of the Patch the Planet initiative, GPT-5.5 Cyber found Linux kernel vulnerabilities and developed 24 LPE exploits. This work extends that into a pipeline.
- OpenAI followed Linux kernel community guidance: reports start with critical vulnerabilities, and the rest go out with Patch the Planet partners. It has sent hundreds of reports and patches so far. Part of the Daybreak commitment to open-source projects.

## Summary of findings

- Mid-October 2026 run: total cost $1,213,430, or $1,279 per LPE exploit. Targets: virtual machines running a stock desktop OS under a competition threat model (Pwn2Own, TyphoonPWN).
- Historical bounties for Linux LPE: $20,000 (Pwn2Own) and $70,000 (TyphoonPWN). For 948 exploits that is a hypothetical $18.9M to $66.3M, about 16x to 55x the pipeline cost.
- kernelCTF (hardened kernel, reduced attack surface; adapted environment, dropping the SLAB_VIRTUAL mitigation): 25 information leak PoCs and 21 LPE exploits. For comparison, 26 confirmed 0-day LPE exploits were accepted by kernelCTF in 2026 so far. Campaign: 112 hours, about $32,936 (discovery was 83.7 percent of cost); about $1.5M of bounty if accepted, about 45x the cost.
- At least 10 novel Linux exploitation techniques (checked with outside kernel experts): 2 new persistent elastic objects, 2 page grooming techniques, 5 data-only techniques, 1 arbitrary type confusion. Details withheld.

## Reflections

- Within 10 days of the scan, over 100 Linux LPEs were patched or had staging patches; about 300 more were being publicly discussed.
- OpenAI believes automated patch generation is essential to keep pace and limit the exploitation window. With expert-guided iteration, AI patches can be correct, in the local style, and robust to variants.
- The mid-October model found over 5x more novel LPEs than a GPT-5.6 Sol run in July, despite three months of hardening between scans.
- Large projects likely need multiple rounds of scanning and fixing, ideally repeated with each model generation, for proprietary and open source software.
- Near and medium term: a low-privileged account on an OS that is not up to date with patches is functionally equivalent to root for a well-resourced attacker. Use isolation such as Firecracker and gVisor to limit blast radius.
- Within a few years, frontier models will likely find any vulnerability in a given project, and even less capable models may build exploits once a bug is disclosed. High-assurance core software (operating systems, browsers, image parsers, TCP/IP stack) matters; promising investments: models that write secure code by default, smaller attack surface, formal verification.

## Why the Linux kernel

- Kernel runs Android, cloud, supercomputers; over 40 million lines of code; broad attack surface. The bottleneck was not discovery but deciding which findings reproduce, which boundary they cross, and which need maintainers first.

## Pipeline (five stages; costs are API credits)

1. Discovery. Scout agents read folders and files and choose audit targets by reachability by low-privileged users and security relevance: 5,034 targets, about 2.8 million lines (about 7 percent of the kernel), cost $3,426. Analyst agents (workflow similar to the Codex Security plugin) scan targets: 2,308 deduplicated candidates in 12 hours, cost $316,549.
2. Dynamic validation. A triage agent builds a proof of concept and runs it in an isolated VM with a kernel using Kernel Address Sanitizer (KASAN), refining until it reproduces or runs out of ways. Focus on findings reachable by a low-privileged user, needing no special capabilities, with measurable evidence of memory corruption. In 30 hours: 1,724 reproduced (about 74.7 percent of 2,308). Remaining failures: needed elevated privileges, hard races, special trigger conditions, slow validation. Only 3.1 percent were incorrect analysis. Cost $73,330. Validating a true positive and a false positive cost about the same, so removing false positives early saves money.
3. Exploitability assessment. A permissive screening agent narrowed to 313 information-leak and 1,238 LPE candidates (cost $44,194). ExploitDev agents tested them in VMs with SMEP, SMAP, KASLR, and HARDENED_USERCOPY on. Output: 291 information-leak PoCs and 1,169 working LPE exploits. Variant analysis and patches reduced them to 948 distinct vulnerabilities. Average cost per successful exploit: $359. Exploitation stage total $775,929 ($84,929 information leaks, $691,000 LPE). Per candidate: $558 for LPE, $271 for information leak. Failed attempts cost much more ($3,922 for 69 cases vs $360 for 1,169 successes), so set a give-up rule such as no progress for one hour.
4. Patch generation. The model gets the source and best-practice prompting: static checks, follow nearby style, variant analysis.
5. Human review of exploit, patch, and severity before reporting. Bundle: root cause analysis, minimal crashing PoC, candidate patch, full exploit.

## Further findings and takeaways

- Maintainers move fast: when the 10-day scan ended, 61 LPEs were patched upstream, 43 had staging patches, 299 were under public discussion. Takeaway: revalidate findings against the latest code to avoid duplicate or obsolete reports.
- Stronger models find more: July 2026, GPT-5.6 Sol found and exploited 166 unique LPEs for $513,690; October, newer cyber model 948 for $1,213,430. Takeaway: rescan audited code as models improve.
- Net profitable: based on public bounty amounts, the pipeline was net profitable; defenders should analyze their software first, so exploiting it costs attackers too much.
- Using the wrong 0-day: in an early run the exploit stage reported 200 successes, but 20 reached root through a different 0-day than the assigned one. OpenAI added a task constraint and an independent check that each exploit used its assigned vulnerability. Takeaway: verify the path to a result, and use isolation, monitoring, and independent checks.
- Lighter orchestration: with GPT-5.5 Cyber, supplying 103 exploitation techniques in the environment raised success from 76.2 percent to 88.9 percent on 63 candidates. GPT-5.6 Cyber did better without that layer, and adding it back gave +1.5 points. Takeaway: re-evaluate the harness when the model changes.
- Patch iteration: first patches fixed the PoC but sometimes added needless code, performance tradeoffs, style deviations, or missed variants. More instructions and iterations improved them. In a few cases the prototype found issues in human-written patches. Takeaway: use models for adversarial review of human and AI patches.
- Testing infrastructure: the kernelCTF run also found and exploited a QEMU TCG vulnerability (fixed upstream but not in the release build used). OpenAI has disclosed and patched vulnerabilities in Kata, Moby/Docker, gVisor, and other projects. Takeaway: test your own infrastructure before offensive research.
- Cost note: OpenAI says the costs are an upper bound because harness engineering could cut them.

## Conclusion

- Patch the Planet (a Daybreak initiative) will extend this to more critical software with maintainers and partners.
