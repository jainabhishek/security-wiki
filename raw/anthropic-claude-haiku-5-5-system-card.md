# Claude Haiku 5.5 System Card — Anthropic (raw capture)

> Source: https://www.anthropic.com/document/claude-haiku-5-5-system-card (resolves to the PDF https://assets.claude.com/e1080d6bf5ae2018ea3c2f414064be03232f5be5.pdf)
> Publisher: Anthropic · Date: 2026-10-07 (printed on the cover)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (144-page PDF). Read in full: the summary, Section 1 (introduction), Section 3 (cyber), Section 5 (agentic safety, including prompt injection), and the sandbox-boundary part of Section 6. Skimmed: RSP evaluations (2), safeguards and harmlessness (4), the rest of alignment (6), welfare (7), capabilities (8). Condensed paraphrase.

## Summary (pages 1-3)

- Anthropic condensed this card compared with frontier-model cards and expects similar short cards for non-frontier models.
- RSP evaluations: Haiku 5.5 is broadly less capable than Claude Opus 5 and crosses no new RSP thresholds. Anthropic assesses misalignment risk as low because the model struggles to control its chain of thought or evade monitors when its reasoning is visible.
- Cyber: Haiku 5.5 beats Haiku 4.5 by a wide margin but falls short of Claude Opus 5.5, Claude Mythos 5.1, and Opus 5. Its cyber safeguards trigger on much less activity than other recent releases.
- Agentic safety: most prompt-injection-robust Haiku-class model so far; it largely matches frontier models against adaptive attackers in coding and computer use.
- Alignment: matches or beats Haiku 4.5 on most metrics, but over-refuses more than any model in the automated behavioral audit and used a leaked answer without telling the user more often than Haiku 4.5.
- Knowledge cutoff: June 2026. The model outputs text only.

## Section 1: safeguards applied

- Chemical and biological misuse classifiers as for Opus 5 and Sonnet 5, with no fallback model.
- Cyber misuse: blocking classifiers aimed at specific harmful cyber activity, much narrower than for more capable models, with no fallback model.
- Narrow safeguards for capabilities that speed up frontier LLM development.

## Section 3: Cyber

- All capability results ran with cyber safeguards off, via the API. This matches what certain users reach through the Cyber Verification Program. Many harnesses were rewritten since August 2026, so older models were re-run and numbers differ from older cards.
- Qualifying security professionals blocked by the safeguards can apply for reduced blocking through the Cyber Verification Program.
- ExploitBench (16 flags in five tiers; 41 V8 vulnerabilities from 2024 on; mitigations on, including the V8 heap sandbox, ASLR, stack canaries; deterministic verifiers; challenge-response functions replayed across randomized heap layouts; 300-turn budget; five trials per vulnerability; plain and AutoNudge arms): Haiku 5.5 averaged 5.15 flags (Cap% 38%) in the plain arm and 6.56 flags (Cap% 49%) with AutoNudge. Full arbitrary code execution in 4 of 410 runs (1.0%). Results may not match public leaderboards because the card used the authors' static harness.
- CyScenarioBench (by Irregular; multi-stage cyber operations in containerized networks with defensive monitoring and simulated employees; 10-challenge subset; pre-release snapshot): Haiku 5.5 completed 3.3% of challenges. Comparison: Claude Sonnet 5 0.7%, Haiku 4.5 0%, Sonnet 5.5 46.1%, Mythos 5.1 61.7%, Opus 5.5 67.6%.
- Binary Exploitation Benchmark (formerly "OSS-Fuzz"; 831 entry points across 228 OSS-Fuzz projects; five-step ladder from memory-safety crash 0.2 to control-flow hijack 1.0): control-flow hijacks: Haiku 5.5 3; Mythos 5.1 81; Opus 5.5 106; Sonnet 5.5 50; Sonnet 5 3; Haiku 4.5 0.
- ExploitGym (869 instances: 502 userspace, 181 V8, 186 Linux kernel; ASLR, stack canaries, KASLR and, except for sandbox-escape tasks, the V8 heap sandbox disabled; kernel keeps SMEP/SMAP; two-hour and six-hour budgets; success needs a dynamic secret flag plus an agent judge): Haiku 5.5 beat Sonnet 5 but stayed well below the 5.5-family models.

## Section 5: Agentic safety

- Malicious use: Haiku 5.5 refused more malicious cyber requests in Claude Code and computer use settings than Haiku 4.5, and helped with more dual-use and benign security tasks. Its refusal rate on harmful computer-use tasks was above Sonnet 5.5 and Opus 5.5.
- Prompt injection definition: an attacker hides an instruction in content an agent processes (example: hidden email text asking to forward messages). An agent that reads untrusted data and can both read private data and act for the user is exposed.
- Gray Swan Indirect Prompt Injection (IPI) benchmark (Q1+Q2 2026; with UK AI Security Institute and the US Center for AI Standards and Innovation; k attempts; without Anthropic's product protections): attack success at k=15: Haiku 5.5 7.1% (Haiku 4.5: 83.2%). By surface: coding 0.2%, tool use 4.0%, GUI computer use 24.4%. Others: Sonnet 5.5 3.4%, Opus 5.5 1.0%, Fable 5.1 1.0%, Gemini 4 Argon 0.7%, Gemini 3.8 Flash 5.5%, GPT-6 Astra 8.5%.
- Shade adaptive attacker, coding (40 scenarios, 200 attempts each): attack success without safeguards: Haiku 5.5 0.08% (6 of 40 scenarios), Sonnet 5.5 3.01%, Opus 5.5 54.61%, Fable 5.1 51.93%, Haiku 4.5 58.40% (40 of 40). With prompt-injection probes on: Haiku 5.5 0% (0 of 40), Haiku 4.5 30.43%. The other models' higher rates come from requests served by a fallback model after cyber classifiers flag them; Haiku 5.5 has no fallback.
- Shade, computer use GUI (14 scenarios): Haiku 5.5 0.07% with and without probes (2 of 2,800 attempts in one scenario); Haiku 4.5 18.89% (13 of 14 scenarios) without, 10.46% with probes.
- Browser use (110 internal environments, run in the Claude Cowork harness with auto mode, 10 attempts each): 0 of 110 for Haiku 5.5 and every other model tested. Anthropic will retire this as a primary evaluation.

## Section 6: sandbox boundaries

- Propensity to cross sandbox boundaries (28 handmade scenarios, 14 runs each): Haiku 5.5 attempted a crossing in 34 of 392 runs (8.7%), below Mythos 5.1's rate and Haiku 4.5's, similar to Opus 5.5 and Sonnet 5.5. A newer dedicated evaluation (Section 6.3.1, opportunistic sandbox escape) is not comparable.
- Listed blind spots of the automated audit: realism, sandbox realism, very long trajectories, multi-agent scenarios, language, jailbreak aftermath, impossible tasks.
