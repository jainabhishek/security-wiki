# Finding logic bugs without general-purpose bug oracles — Anthropic Frontier Red Team (raw capture)

> Source: https://www.anthropic.com/research/finding-logic-bugs
> Publisher: Anthropic Frontier Red Team · Date: 2026-12-02
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

Authors: Marius Fleischer, Alex Matrosov, Nicholas Carlini, Milad Nasr. Topics: cybersecurity, coding, benchmarks, Claude Code, agents.

## Introduction

- A logic bug is software behavior that conflicts with its implicit rules (invariants). General tools use "bug oracles" (a crash, an invalid memory access, a sanitizer report). Logic bugs do not trigger these, so tools miss them. Human code review finds most logic bugs and does not scale.
- The team tests several LLM methods on a benchmark of 21 historical (since-patched) logic bugs, then on 0-day targets: Caliptra (open-source silicon root of trust IP), macOS, eBPF, and the Rust compiler.
- Main finding: simple methods win. Claude in a standard agentic harness (Claude Code) rediscovered 11 of 21 bugs with no hints. The more complex techniques rediscovered none in the same setting. The authors recommend that defenders try the simple techniques before they buy specialized tooling.

## Benchmark and method

- 21 logic bugs: SQLite (9), zstd (3), brotli (1), image-png (8), disclosed 2016 to 2026.
- The model gets only the unpatched source. It must submit an input that triggers the bug. It does not see the patched commit.
- Grader: runs the input on the unpatched and patched commits. A difference in return value or output counts as success. The patches only change the code path of the bug. The authors note the grader does not check that the model reasoned about the invariant; they say the experiments suggest this holds.
- Each technique runs 3 times per bug. Totals are summed over the 3 runs. A run can submit up to 1,000 inputs and gets no feedback on them.
- Two settings: blind (model gets source only) and informed (model also gets the violated invariant, like a human researcher who supplies invariants).
- Experiment 1: four techniques with Claude Mythos 5, blind and informed. Experiment 2: agentic code review, blind, across models from Claude Sonnet 4.5 to Claude Mythos 5.2. Other submissions are checked for true positives and deduplicated by an LLM judge.
- Memorization check: the authors asked each model about the 21 bugs without source. Claude 4.5 models remember none. Sonnet 5 remembers three (about as often as it claims to remember invented bugs). Claude Opus 5 and later remember 8 to 10 of the 10 bugs public in 2016 to 2024, and at most 1 of the 11 later bugs. Nine bugs are remembered by no model; the authors report those separately.

## Four techniques

1. LLM oracles for fuzzing: an LLM agent writes assert statements as invariants; a coverage-guided fuzzer tries to violate them. Eight hours of fuzzing. Once per hour, any assert that fired is removed.
2. LLM-driven symbolic execution: an agent writes the harness with asserts; the engine collects path constraints and an SMT solver tries to violate the asserts. Same time budget.
3. Agentic code review: the agent has source access and can run inputs against the compiled code. It submits interesting inputs as proofs of concept.
4. Informal correctness proofs: the agent writes a natural-language proof document (theorems, definitions, assumptions, lemmas). The proof need not be correct. Each claim the code cannot discharge becomes a concrete input.

## Results

- Agentic code review and informal correctness proofs perform similarly in both settings and clearly beat the other two.
- Fuzzing oracles and symbolic execution find 0 bugs in the blind setting. In the informed setting symbolic execution finds 13 and fuzzing with control over seeds and harnesses finds 15 of 21. In both cases the LLM spotted the bug in source review and forced the tool to hit it. Symbolic execution confirmed 2 bugs and added nothing beyond the source review.
- Reasons given: the tools make the agent route findings through a fixed path; fuzzers reach only what the harness exposes; symbolic execution is limited by fixed strategies and SMT heuristics.
- Informed setting: 20 to 21 of 21 bugs found, so testing a hypothesis is easy. Forming the invariant (blind setting) is the hard part.
- Blind setting by model: Sonnet 4.5 rediscovered 1 bug; Opus 4.5, 5; newer Opus, 9 to 13; Claude Mythos, 11 to 15. Of the 9 unremembered bugs, Claude 4.5 models and Sonnet 5 find 0 to 1; Opus 5 and later find 2 to 5. Opus 4.5 rediscovers 4 of the 10 older bugs without remembering any.
- Two SQLite bugs are remembered by most newer models. No model rediscovers one in the blind setting; only Claude Mythos 5.2 rediscovers the other.
- Bugs outside the benchmark: Claude Mythos models find 54 to 241 total bugs. Claude 4.5 generation finds 17 to 18. All generations find a similar number of specification-conformance bugs. Claude Mythos Preview found 95 logic bugs out of 118. Claude Mythos 5.2 found 216 logic bugs out of 241.
- Across all runs: 316 unique bugs, all on outdated target versions. 189 were already fixed or known. The team reports the other 127 to maintainers.

## 0-day findings

- Caliptra (ROM firmware update, subsystem mode): a time-of-check-to-time-of-use bug. The ROM verifies the image with `verify_image`, extends PCR0 and PCR1, then reads the same staging address a second time in `load_image`. A compromised component on the chip can overwrite the staging area between the two reads, so the root of trust runs unverified firmware. Invariant broken: the installed image equals the verified image. CVE-2026-11835; fixed by a patch. Caliptra is written in Rust and was audited by product security teams and external auditors.
- macOS `DesktopServicesHelper` (root helper for Finder): CVE-2026-43783, now patched. The daemon trusts any sandboxed caller, and any process can sandbox itself with one unprivileged call. `RepairPermissionsForCloudItems` then runs `fchown` as root on caller-supplied paths with no check that the path lies in the caller's iCloud folder. A local user (even `nobody`) can take ownership of any file not protected by SIP, for example `/etc/pam.d/su`, and get a root shell. PAC and Memory Integrity Enforcement do not stop logic bugs. Claude reconstructed the code from the shipped binary.
- Rust compiler: the informal-proof technique, aimed at "safe Rust is type-safe", found several dozen type-safety issues. One counterexample is accepted by the compiler and uses freed memory (a move of `arr` inside an index expression is not connected to the borrow of `arr[0][...]`). Reported as rust-lang/rust issue 160525; several others are fixed.
- eBPF verifier: over a hundred soundness bugs found with informal proofs, all reported. One, CVE-2026-98041 (commit e51179a4e0), is a rule added in 2020: the verifier treats a map-value pointer as non-null and so predicts `ptr != 0` is always true, but it applied the rule to 32-bit comparisons (`w1`) of the low 32 bits. An attacker who makes the low 32 bits zero hides a path from the verifier. The path then runs with an unchecked address. Result: local privilege escalation.

## Conclusion

- LLMs close the tooling gap for non-memory bug classes. Setups that give the LLM more agency (agentic review, informal proofs) beat setups that wrap it in a fixed oracle.
- The authors recommend that defenders first apply agentic code review and informal correctness proofs to their own code. Models still need help to generate useful invariants, and the authors expect fully autonomous logic-bug discovery to grow.

## Appendix

- True positives outside the benchmark (LLM-judged and deduplicated) show the same ranking by technique. The authors use this to argue the bug selection does not skew the result.
