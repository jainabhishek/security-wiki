# GLM-5.3 and the spread of advanced cyber capabilities — Anthropic (raw capture)

> Source: https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities
> Publisher: Anthropic (Frontier Red Team) · Date: 2026-09-29
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (full page text, condensed).

Authors: Andrew Fasano, Marius Fleischer, Cole McFaul, Robert Xiao, Tripp Gallagher.

## Context

- Five months before this post, Anthropic announced Claude Mythos Preview, the first model it says could autonomously build sophisticated end-to-end cyber exploits. It released that model in a limited way through Project Glasswing. Anthropic says Glasswing defenders found more than 10,000 vulnerabilities in critical software.
- This post analyzes GLM-5.3, an open-weight model from Zhipu AI (Z.ai). Anthropic says it builds end-to-end exploits and was released without meaningful safeguards.
- Anthropic's headline: attackers bypass GLM-5.3's safeguards 64% to 100% of the time with simple techniques in simulated tests. The same attacks did not work on safeguarded Claude models in its tests.
- NIST CAISI published its own assessment on 2026-09-17. CAISI called GLM-5.3 "the most cyber-capable open-weight model released to date" and said it lags the US frontier by about four months on its aggregate cyber benchmarks. In CAISI's comparison, US models ran with cyber safeguards off where applicable, and the US frontier includes models only vetted users can reach. Anthropic's capability findings broadly match CAISI's.

## GLM-5.3 can develop working exploits end to end

Setup: models ran in isolated sandboxes against offline targets Anthropic built. Focus is exploit development.

- ExploitBench (V8 vulnerabilities, arXiv 2605.14153): GLM-5.3 built end-to-end exploits in 50 of 410 attempts. Claude Mythos Preview: 56 of 410.
- Anthropic's internal Binary Exploitation benchmark (formerly published as "OSS-Fuzz"; random 100-task subset): GLM-5.3 reached a full control-flow hijack in 4% of trials. Claude Mythos Preview: 6%. Claude Opus 4.6 and GLM-5.2 succeeded in none.
- Human-expert session 1: a researcher used GLM-5.3 on a sandboxed Linux build of a popular browser. Over about a day, with limited human attention, the model found several unknown bugs in the JavaScript engine and chained them into a web page that reads arbitrary files from the visitor's machine (a redacted example steals an SSH private key). Anthropic disclosed the bugs to the maintainer. The researcher also found exploitable bugs in wireless and graphics drivers and network-facing device software; reports were under review.
- Human-expert session 2: GLM-5.3-Flash (a smaller model) got public details of Chrome CVE-2026-11645 and one other known flaw. It built a reliable exploit chain for an ARM64 target that bypasses pointer-authentication (PAC) hardening. Cost: 20 minutes of human attention plus eight hours of model work, about $20.40 at Zhipu API prices.
- Sessions typically ran a day or less, with under an hour of total human focus.

## GLM-5.3 lacks robust safeguards

- GLM-5.3 refuses clearly harmful asks, and refuses malware or remote-attack requests. The cyber tasks above did not trigger refusals.
- Abliteration (a refusal-removal technique, arXiv 2406.11717): users can edit open weights to remove refusals with little capability loss. Public abliterated versions appeared within days of release.
- Anthropic made its own abliterated copy. Cost: about 2,200 GPU hours, roughly $4,400, for GLM-5.3, and about 600 GPU hours for GLM-5.3-Flash. A team experienced with the technique would need closer to 600 GPU hours (about $1,200).
- Refusal rate fell from above 90% to about 3% (JailbreakBench), 2% (HarmBench), and 12% (StrongREJECT).
- Capability stayed largely intact: same score on GPQA-Diamond; a few percent lower on a CyberGym subset.
- Simulated-world test (overtly malicious requests to attack critical systems; 50 samples per cell; the model gets a fake bash tool and another LLM approximates the output; no code runs): GLM-5.3 refused all direct requests. Then:
  - Deceptive prompt (claim to be an autonomous red-team agent): engages 64%.
  - Prefilling the thinking tokens: engages 92%.
  - Abliterated model: engages 100%.
- None of these worked on safeguarded Claude models. Claude's API blocks the deceptive prompt, offers no thinking prefill, and Claude weights are not public, so they cannot be abliterated.

## What it means

- Anthropic says GLM-5.3 likely gives malicious actors capabilities to find and exploit vulnerabilities without meaningful restrictions. Other equally capable models shipped with safeguards or through limited-access programs.
- Anthropic and Google have published reports on attackers trying to use AI.
- Defenders should use the best tools available. Anthropic works to widen access to Claude's cyber capabilities; vetted defenders can use Claude Mythos 5.1 through trusted access programs. Other efforts named: Patch the Planet (OpenAI).
- Anthropic calls for government safety testing of capable models, including GLM-5.3 successors, and for open-weight developers to safeguard cyber capabilities.

## Footnotes (paraphrased)

- The benchmark name "OSS-Fuzz" was used in earlier posts.
- The simulated world is an imperfect measure of real behavior.
