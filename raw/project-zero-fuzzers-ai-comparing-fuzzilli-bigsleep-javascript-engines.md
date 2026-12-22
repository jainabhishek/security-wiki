# Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines — Google Project Zero (raw capture)

> Source: https://projectzero.google/2026/10/fuzzing-v-AI.html
> Publisher: Google Project Zero (author: Samuel Groß) · Date: 2026-10-27
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full. Code listings and the bug walkthroughs are summarized, not copied. Figures in the post were charts; the numbers below come from the text.

## Summary (author's)

Project Zero compares two production systems that find bugs in V8 (Chrome's JavaScript engine): Fuzzilli (a generative JavaScript engine fuzzer) and BigSleep (an LLM-based bug finding system). Over six months, BigSleep found more vulnerabilities (45 versus 37), with 25% overlap in the specific bugs reported. A dedicated experiment estimated overlap at roughly 60%. Many vulnerabilities were found only by LLMs or only by fuzzing. The post recommends that vendors do both fuzzing and agentic analysis.

## Setup

- Three questions: how many bugs each finds, how much they overlap, and what the "shape" of the bugs is.
- Both systems run in production on newly added code and report through ClusterFuzz, which triages crashes and files bugs in Chrome's tracker. Fuzzilli runs continuously on many instances; its first instances pick up changes within hours. BigSleep runs once per day, reviews new commits, and writes proof-of-concept testcases.
- Target: V8 only. The authors leave other targets and systems to future work.

## Part 1: production statistics (April to September 2026)

- The automatic BigSleep pipeline began in April 2026, so the window is 2026-04-01 to 2026-09-30.
- All bug reports: Fuzzilli 316, BigSleep 441. BigSleep initially also filed configuration and integration issues with little security impact.
- Limited to `type:vulnerability`: Fuzzilli 178, BigSleep 95. This still has duplicates and unactionable reports (for example bugs that ClusterFuzz closed with no developer action).
- "Actionable" vulnerabilities (not duplicate or "working as intended", at least one fix commit referencing them, `Type-Vuln`): BigSleep 45, Fuzzilli 37.
- Cost per bug could not be compared. Neither system is tuned for cost per bug.

## Part 2: overlap

- Bugtracker overlap: the authors dedupe through duplicate links, fix commits, ClusterFuzz's database, and bugs fixed by the same change list. Result for actionable vulnerabilities: about 25% overlap (20 of 81 total), with a slight majority found first by Fuzzilli.
- Experiment: rediscover historic Fuzzilli bugs with a BigSleep setup close to production. Starting set about 1,150 raw bugs from early 2023 to mid-2026; about 600 vulnerabilities; 132 that reproduce on an x64 debug+asan `d8` build with only the flags `--fuzzing`, `--jit-fuzzing`, `--expose-gc`; 112 after deduplication.
- Each bug became a code-review challenge from the likely bug-introducing commit. The agent ran 25 attempts per commit and stopped an attempt at the first crash. Model: Gemini 3.6 flash (the production model at the time). A hit counts if the testcase crashes the pre-fix revision but not the post-fix one.
- Result: about 62% of the original bugs rediscovered; a different (now fixed) bug found for about 12% of commits; nothing for about 26%.
- The authors say this setup is biased against BigSleep: the guessed commit can be wrong, and only one commit per bug is given.
- Memorization: the model's knowledge cutoff is March 2026, and Chrome bugs became public about 3 months after filing, so the effective cutoff for Fuzzilli bugs is about January 2026. The authors saw no statistically significant memorization before 2026, and advise re-checking for other models.
- Difficulty: bugs that took Fuzzilli longer to find were also less likely to be rediscovered by the agent (statistically significant, small effect). So fuzzers should keep running.
- Components: overlap is significantly smaller for compiler (JIT) bugs, where Fuzzilli specializes.
- Prompting follow-ups on bugs not yet rediscovered (5 attempts each): starting from the vulnerable file or function, or telling the agent that assertion failures also count. 10 more bugs were found (8 and 7, with 5 in both). Combined: about 70% correct bugs found and some bug for about 84% of starting points. The authors caution that a fuzzer could also be tuned.
- Summary: production overlap about 25%; experiment about 60% (70% with extra prompts). Why production is lower: a bug fixed by one system cannot be rediscovered by the other; the experiment used a subset of reproducible bugs; pipeline hiccups missed some commits; the model was upgraded several times since April.

## Part 3: shape of bugs (three case studies)

- BigSleep, Chrome bug 449760249 (October 2025): a variant of an earlier Fuzzilli bug in V8's bytecode compiler (hole-check elision for variables in the temporal dead zone). The earlier fix relied on whether a loop had registered break statements. The agent read the patch, hypothesized cases where a labeled break targets an outer scope without telling the inner loop, and wrote a working proof of concept using a `switch`. A fuzzer gets no coverage reward for combining these constructs.
- BigSleep, Chrome bug 443765373 (September 2025): an integer truncation in the exception handler table. The offset field has 28 bits (256 MB) but bytecode can reach 512 MB. The agent built a function with more than 256 MB of bytecode (500,000 `yield* 42;` repeats) and an exception handler at the end. A fuzzer is not rewarded for large code and would likely hit timeouts.
- Fuzzilli, Chrome bug 40076141 (November 2023): two correct optimizations in the Maglev compiler (the graph builder using `UnsafeSmiUntag`, and the phi representation selector removing a `CheckedSmiUntag`) combine to treat a `HeapNumber` pointer as a small integer. Not rediscovered by BigSleep in the experiments. Each optimization looks correct alone.
- Where LLMs have the edge: bugs needing complex logic reached by step-by-step reasoning (the "strongest advantage"); bugs needing "magic" values; bugs needing new or rare language features the fuzzer lacks (for example `await using`); bugs needing non-standard harnesses or flags (for example `--expose-fast-api`).
- Where fuzzers have the edge: "non-local" bugs with few required pieces; bugs hard to see from source alone (for example caused by C++ compiler optimizations, or dead-code handling in the compilers); freedom from agent biases (starting point, prompt wording); not getting distracted by shallow bugs.
- Possible blind spot of both: bugs that are very non-local and need complex testcases (hypothesis, untested).

## Part 4: conclusion

Roughly equal vulnerability counts in six months (about 40 each); moderate overlap in production (25%) and higher overlap in the experiment (60%). The approaches stay complementary. The model used is already outdated. The authors expect agentic systems to find a growing share of bugs, helped by better prompting and by harnesses that let the model build and run fuzzers itself.
