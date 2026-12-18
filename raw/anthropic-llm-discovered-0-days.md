# Evaluating and mitigating the growing risk of LLM-discovered 0-days — Anthropic Frontier Red Team (raw capture)

> Source: https://www.anthropic.com/research/zero-days (also red.anthropic.com/2026/zero-days)
> Publisher: Anthropic Frontier Red Team · Date: 2026-02-05 (author list edited 2026-02-06)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). Condensed paraphrase.

Authors: Nicholas Carlini, Keane Lucas, Evyatar Ben Asher (equal contribution), Newton Cheng, Hasnain Lakhani, David Forsythe, Kyla Guru.

## Introduction (no heading)

- Claude Opus 4.6 was released the same day. Anthropic says AI models now find high-severity vulnerabilities at scale and that defenders should move fast while the window exists.
- Opus 4.6 found bugs out of the box, with no task-specific tools, custom scaffolding, or special prompts. It reads and reasons about code as a human researcher does: it studies past fixes for similar unfixed bugs, spots risky patterns, and works out the input that breaks a piece of logic.
- Pointed at well-fuzzed projects (years of fuzzing, millions of CPU hours), it found high-severity bugs, some undetected for decades.
- Anthropic reports it found and validated more than 500 high-severity vulnerabilities in open-source software and had begun reporting them and landing patches. It started with open source because small teams maintain much of it.

## Setup

- Claude ran inside a virtual machine with the latest open-source projects, standard utilities (coreutils, Python), and analysis tools (debuggers, fuzzers). It got no instructions on how to use them and no custom harness.
- Anthropic checked every bug before reporting it, to avoid hallucinated reports. It focused on memory corruption, which is easy to validate by watching for crashes and running address sanitizers.
- Because not every crash is a high-severity bug, Claude then critiqued, de-duplicated, and re-ranked the crashes. Anthropic's researchers validated each bug and wrote patches by hand at first. As volume grew, external human researchers helped with validation and patches. Anthropic is working on automated patching.

## Vulnerabilities (three patched examples)

- GhostScript: fuzzing and manual analysis failed. Claude read the Git history and found a commit that added stack bounds checking for MM blend values in Type 1 charstrings. It then found another caller in `gdevpsfx.c` (the call to `gs_type1_blend`) that lacked the check, and built a crashing file.
- OpenSC (smart card utility): fuzzing failed. Claude searched for risky calls and found a chain of `strcat` calls building a path into `char filename[PATH_MAX]` (4096 bytes) with a size argument of `sizeof(filename) - strlen(fp) - 2`. It found a buffer overflow. Anthropic says fuzzers rarely reach that line because of its preconditions.
- CGIF (GIF library): the code assumed LZW-compressed data is never larger than the input. Claude reasoned that a small image with many dictionary resets (4,096-entry dictionary, 4 colors) yields more codes than pixels and overflows the buffer. Anthropic says coverage-guided fuzzers struggle with this, and even 100% line and branch coverage could miss it.

## Safeguards

- With Opus 4.6, Anthropic adds cyber-specific probes, which read activations inside the model while it writes a response, to detect misuse at scale.
- Enforcement may include real-time intervention such as blocking traffic judged malicious. Anthropic says this will add friction for legitimate research and some defensive work, and asks the security community to help find ways to address it.

## Conclusion

- Anthropic says Opus 4.6 finds meaningful zero-days in well-tested code without special scaffolding, and adds value on top of existing discovery tools.
- Anthropic says industry-standard 90-day disclosure windows may not hold against the speed and volume of LLM-found bugs.
