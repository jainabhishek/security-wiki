---
title: The Range Shrinks, the Threat Remains (package hallucinations on the 2026 frontier cohort)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Aleksandr Churilov
date: 2026-05-16
source_url: https://arxiv.org/abs/2605.17062
source_path: raw/arxiv-range-shrinks-threat-remains-re-evaluating-llm.md
source_id: S206
publisher: arXiv (independent researcher)
evidence: preprint
edition: arXiv version 4 (November 2026); supersedes versions 1 to 3
models: [claude-sonnet-4-6, claude-haiku-4-5-20251001, gpt-5.4-mini-2026-03-17, gemini-2.5-pro, "DeepSeek V3.2"]
as_of: 2026-12-16
tags: [package-hallucination, slopsquatting, pypi, npm, replication]
---

# The Range Shrinks, the Threat Remains (package hallucinations on the 2026 frontier cohort)

> A replication of the 2024 package hallucination study on five 2026 models, checked against live PyPI and npm registries.

## Summary

The author reruns the prompts of Spracklen et al. (USENIX Security 2025) on five models, for 199,840 generations. About 3.6% to 5.0% of package mentions name a package that does not exist. That matches the best 2024 commercial models, and the 2024 open-weight gap is gone. Python rates are above JavaScript rates for every model. All five models invent the same 104 names, so one registered name could reach users of several providers. Few names get registered, and publishing the list did not speed that up. The paper is a preprint by one independent researcher. Version 4 replaced the earlier numbers after a live registry check, so older copies of this paper hold wrong figures.

## Key points

- Mention-level rates: Haiku 4.5 3.63%, Sonnet 4.6 4.09%, Gemini 2.5 Pro 4.77%, DeepSeek V3.2 4.80%, GPT-5.4-mini 5.02%. Generation-level: 2.15% to 3.39%.
- 2024 baseline: 5.2% (commercial average), 21.7% (open-source average), 3.59% best (GPT-4 Turbo).
- Universal set: 104 names (88 PyPI, 16 npm). It was 127 in earlier versions. 26 old entries were correct imports whose module name differs from the package name.
- Registration: about 1% of hallucinated names were registered within six months. The rate is the same for published names (1 of 104) and unpublished names (24 of 2,178). The interval excludes increases above 2.5 percentage points.
- At least 23 suggested names had hosted malware that registries removed. One hallucinated name was registered with malware after the runs.
- GPT-5.4-mini refused 31.51% of prompts, which lowers its generation-level rate.
- Attack cost: about $1,160 in API spend for a sweep of this scope.

## Practical takeaways

- Do not install a package that an assistant names unless you checked it exists, has history, and is the one you meant. Check the registry page, release date, and maintainers.
- Use a dependency firewall or an allow-list of approved packages in CI. A new, unknown name should fail the build.
- Turn on lockfiles and review lockfile diffs in agent pull requests.
- Do not assume a newer model fixes this. The 2026 models are no better than the best 2024 ones.
- Reserve your own internal package names on public registries so that nobody else can claim them.

## Entities

[[anthropic]], [[openai]], [[google]], [[osv]]

## Concepts

[[package-hallucination]], [[package-registry-security]], [[dependency-management]], [[software-supply-chain-security]], [[ai-generated-code-risks]]

## Notable claims & data

- The figures hold for the five model snapshots tested on 2026-04-22 to 2026-04-28, with default settings and no extended thinking for Anthropic models. GPT-5.4-mini ran at minimal reasoning effort.
- The prompts are the 2024 datasets. Models may have seen them in training. The author notes this as a limit.
- Version 4 changes numbers from versions 1 to 3. Cite version 4 only.
- Registrability was judged by Socket (npm) and PyPI Security (PyPI) for the earlier list. The PyPI part of the new set was not re-assessed.

## Connections

- Replicates [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]].
- Complements [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], where the attacker chooses the name.
- Mentioned as a risk in [[ncsc-vibe-check-ai-may-replace-saas]] and [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]].
