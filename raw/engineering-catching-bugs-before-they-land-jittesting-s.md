# Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/
> Publisher: Engineering at Meta (authors Sreeja Thummala, Sophie Zeng, Mark Harman, Weini Liu, Eric Liu) · Date: 2026-10-29
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The linked paper "Just-in-Time Catching Test Generation at Meta" (arXiv 2601.22832, FSE 2026) was not read.

## Idea

- Catching Just-in-Time Tests (Catching JiTTests) use LLMs to generate executable tests for each proposed code change (diff). The tests are designed to fail, so they show a concrete behavior difference that the change introduces. They run before the code lands.
- Contrast with LLM or agent code review, which reads a diff the way a human reviewer does. Meta says JiTTests need more computing steps but catch bug classes that review might miss.
- Meta says the approach moved from research prototype to part of its infrastructure in five months.
- Challenge: separate strong catches (true positives that reveal real bugs) from weak catches (possible false positives).

## Two workflows

- Intent-aware: an LLM infers the diff's intent from the code change, title, and summary, lists the risks (ways an implementation could go wrong), builds mutants that each represent one such bug, and generates tests that kill each mutant. The tests then run on the real diff. Failures become weak catches.
- Dodgy diff: treats every diff as if it were a mutant (a bug) and uses mutation-guided LLM test generation to make tests that distinguish the diff from its parent, without reasoning about intent. This enlarges the pool of weak catches.

## Five stages

1. Targeting and triggering: runs overnight on spare capacity, on diffs from the previous day judged risky by a mechanism like Diff Risk Score (DRS).
2. Two diff-aware test-generation workflows (above).
3. LLM-as-Judge ensemble: several LLMs review the test code, the execution result (failure code, message, trace), the diff, and the inferred intent, and classify each weak catch as likely true or false positive.
4. RubFake (Rule-Based False-Positive Killing Environment): deterministic rules. Meta says LLM judgments are non-deterministic and hard to verify, and RubFake gives "verified, deterministic judgments". Together they rank weak catches.
5. Human-on-the-loop: the system decides whether to contact engineers. Engineers set criteria and review outcomes in aggregate, not each output (human-in-the-loop). Engineers rarely read test code. They confirm whether an observed behavior change was intended.

## Results Meta reports

- 589 engineers (64% of outreach) engaged with Catching JiTTests. They report a 60% true-positive rate.
- In the first half of 2026, Catching JiTTests helped catch 74 serious (SEV) privacy bugs at the diff stage and lowered the overall occurrence of privacy SEVs by 20% in that period.
- Meta frames the method as general: define success criteria early, let AI run the testing, watch aggregate outcomes, and act at policy level.
