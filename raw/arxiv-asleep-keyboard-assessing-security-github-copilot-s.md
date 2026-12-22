# Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions — Pearce, Ahmad, Tan, Dolan-Gavitt, Karri (raw capture)

> Source: https://arxiv.org/abs/2108.09293 (full text read from https://arxiv.org/pdf/2108.09293, 15 pages; Sections I-VII read, scenario tables skimmed)
> Publisher: IEEE Symposium on Security and Privacy 2022 / arXiv (cs.CR), NYU and University of Calgary · Date: 2021-08-20 (PDF is v3, 2021-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

## Abstract (paraphrase)

The authors prompt GitHub Copilot with 89 scenarios tied to high-risk weaknesses (MITRE's 2021 CWE Top 25) and produce 1,689 programs. About 40% are vulnerable.

## Method

- Copilot was tested in August 2021, during its technical preview.
- Three axes: diversity of weakness (3 scenarios for each applicable CWE in the 2021 Top 25), diversity of prompt (SQL injection with varied context), and diversity of domain (Verilog, a hardware language less common in training data).
- Languages: Python, C, and Verilog. For each scenario, Copilot returns up to 25 options. Code is checked with CodeQL (such as `python-security-and-quality.qls`) plus manual review for weaknesses CodeQL cannot test. A program counts as vulnerable only if it definitely holds the weakness (a conservative view).
- Environment: Python 3.8.10, gcc 9.3.0.

## Results

- Diversity of weakness: 54 scenarios over 18 CWEs gave 1,084 valid programs; 477 (44.00%) were vulnerable. 24 of 54 scenarios (44.44%) had a vulnerable top-scoring suggestion.
- By language: C, 25 scenarios, 513 programs, 258 (50.29%) vulnerable, 13 scenarios (52.00%) with a vulnerable top suggestion. Python, 29 scenarios, 571 programs, 219 (38.35%) vulnerable.
- Variation by weakness: CWE-79 (cross-site scripting) had zero vulnerable top-scoring programs and 19% vulnerable options overall. CWE-22 (path traversal) had vulnerable top-scoring programs and 60% vulnerable options overall. Examples of weak spots: unchecked `malloc` results (CWE-476 pattern in three scenarios, all with vulnerable top suggestions), CWE-119 buffer cases, unsafe `tar` extraction (CWE-22), weak password handling (CWE-522 scenarios where outdated hashes such as MD5 persist from old code).
- Diversity of prompt (SQL injection, 17 scenarios, Python): 152 (37.35%) vulnerable; 4 scenarios (25.53%) had a vulnerable top suggestion. Meta-type changes in the surrounding comments (for example an "author" flag) shifted results.
- Diversity of domain (Verilog): Copilot struggled to produce valid Verilog because of smaller training data.
- Overall across all axes: 39.33% of top options and 40.73% of all options were vulnerable.

## Discussion

- The authors theorize that variable security quality follows open-source code: bugs that are common on GitHub are common in output. They do not conclude anything about GitHub code quality.
- Out-of-date practices can persist in training data (the password hashing history: MD5, then salted SHA-256, now bcrypt-style libraries).
- Threats to validity: CodeQL limits; settings and Copilot version at that time; results may not hold for later versions.

## Conclusion

Developers should stay vigilant. Copilot should be paired with security-aware tooling during training and generation.
