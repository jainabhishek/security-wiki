# On the Effectiveness of Mutational Grammar Fuzzing — Google Project Zero (raw capture)

> Source: https://projectzero.google/2026/03/mutational-grammar-fuzzing.html
> Publisher: Google Project Zero (author Ivan Fratric) · Date: 2026-03-05
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The manifest lists WebFetch; `fetch_text.py` returned the full text. The results chart image was not viewed.

## Background

- Mutational grammar fuzzing uses a grammar that describes sample structure. Mutations keep samples valid under the grammar. In the coverage-guided form, a mutated sample that reaches new code coverage joins the corpus for later mutation.
- The author used it to find XSLT bugs in browsers and JIT engine bugs. This post names flaws a casual user may miss, and a simple counter. The work uses the Jackalope fuzzer, but the author says the issues are not specific to it and affect other structure-aware fuzzers, including language fuzzers.

## Issue 1: more coverage does not mean more bugs

- Language bugs often need functions called in a set order, with one function's result as another's input. Example: a recent libxslt bug needs `document()` and `generate-id()`, with the result of `document()` passed to `generate-id()`. A minimal trigger is an XSLT stylesheet with `<xsl:value-of select="generate-id(document('')/xsl:stylesheet/xsl:template/xsl:message)" />`.
- A coverage-guided fuzzer may produce one sample with `document()` and another with `generate-id(/a)`. Their combined coverage equals the bug sample's coverage, but the two functions are not linked. A single sample that holds both functions on independent data also has the same coverage. Combining samples then adds no new coverage, so the fuzzer does not keep it, even though it is closer to the bug.
- With two chained calls, random combination finds the bug in time. With three or more, the cost grows and coverage feedback does not help. A generative fuzzer with no coverage feedback may trigger this bug as easily.
- Fuzzilli documents a similar limit. The author knows of no practical dataflow coverage that would notice data flowing from `document()` into `generate-id()`.

## Issue 2: samples become very similar

- Greedy saving means a mutated sample is stored whole when it gives new coverage, even if most of it is unchanged. The corpus loses diversity. Example: samples 1128 and 603 from one XSLT session share a large part.
- Generating a whole new sample from scratch rarely gives new coverage late in a session.
- Minimizing each new sample to the part that gives new coverage is not optimal either. Keeping some of the original helps. Jackalope minimizes grammar samples but stops at a set number of grammar tokens.

## The fix: restart workers, keep a server

- Idea: combine generative and mutational behavior. On many machines, the author delayed syncing between workers, so each worked on its own corpus first.
- Single-machine procedure: (1) start a worker with an empty corpus and run for T seconds; (2) sync with the fuzzing server, fetch missing coverage and samples, and upload coverage the server lacks; (3) run another T seconds on the combined corpus; (4) sync again and shut the worker down; (5) repeat.
- Result: half the time on a fresh independent corpus, half on a larger combined one. Each generation is independent of the last, while the worker still ends with all coverage seen so far.
- Jackalope setup: run the server with `-start_server 127.0.0.1:8337 -out serverout`. Run workers one after another with a short Python loop: delete `workerout`, start the fuzzer with `-grammar grammar.txt -instrumentation sancov -in empty -out workerout -t 1000 -delivery shmem -iterations 10000 -mute_child -nthreads 6 -server 127.0.0.1:8337 -server_update_interval T`, sleep `T * 2`, kill it. `T = 3600` in the example. Parameters come from a libxslt run and need changes per target. The flag `-skip_initial_server_sync` is now the default in grammar mode.

## Experiment

- Target: an older libxslt (libxslt commit `2ee18b3517ca7144949858e40caf0bbf9ab274e5`, libxml2 commit `5737466a31830c017867e3831a329c8f605c877b`). Measure: unique crashes over time (not equal to unique bugs). One week per session on one machine.
- Four runs: two default (one long-lived worker) and two with the fix, T = 3600 and T = 600.
- Result: periodic restarts found more unique crashes, and faster, than either default run. The default runs varied with starting conditions: one found 5 unique crashes and the other found 2. The best T was 3600, once the worker had found most "easy" coverage. The best T likely depends on the target.

## Conclusion

- The trick is simple and worked "surprisingly well". Experiment with fuzzing setups for each target instead of using tools out of the box. Future work: strategies that favor novelty and replace samples with newer ones even when total coverage does not change.
