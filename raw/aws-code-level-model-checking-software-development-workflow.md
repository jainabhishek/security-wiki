# Code-level model checking in the software development workflow at Amazon Web Services — Chong et al. (raw capture)

> Source: https://cdn.amazon.science/4d/b0/504a2bbf4f3db18d98e37b8580df/code-level-model-checking-in-the-software-development-workflow-at-amazon-web-services.pdf
> Publisher: Software: Practice and Experience (Wiley), DOI 10.1002/spe.2949, 2021 (received 2020-04-27, accepted 2020-10-20); authors Nathan Chong, Byron Cook, Jonathan Eidelman, Konstantinos Kallas, Kareem Khazem, Felipe R. Monteiro, Daniel Schwartz-Narbonne, Serdar Tasiran, Michael Tautschnig, Mark R. Tuttle · Date: 2020 (conference version ICSE-SEIP 2020; this PDF is the extended journal version)
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 26 pages). Read: abstract, sections 1, 3.2, 3.3, 4.1 to 4.2.2, 5, 6.5, 6.6, 7. Skimmed: related work, section 6.2 to 6.4 architecture. The PDF text has missing spaces; wording here is restored. Condensed paraphrase.

## What it describes

- A four-year style of applying CBMC (bounded model checking of C) at AWS. Targets: custom hypervisors, encryption code, boot loaders, an IoT operating system. All proofs are public on GitHub. Main target: the AWS C Common library.
- The paper adds a CI architecture for proofs that the ICSE 2020 version did not describe.

## Four lessons (methodology)

1. Make specifications explicit in source code: pre and post conditions as assertions in the code base. They act as documentation and can run as runtime assertions in tests.
2. Write proof harnesses in a declarative, unit-test-like style. A new team member proved 1,500 lines of embedded OS code in a month. Two years earlier an expert needed 2 months for 700 lines of firmware.
3. Integrate proofs into the developer workflow: merge them into the code base, review them like other code, run them in CI beside other checks, keep CI latency low.
4. Fix bugs, do not only report them: send a pull request with a patch and a CBMC proof that the patch works.

## Results

- One full-time verification engineer and two interns specified and verified 171 entry points over 9 modules of AWS C Common in 24 weeks.
- 83 issues found and fixed. Breakdown: 57 null-pointer dereferences (69%), 11 functional (13%), 10 integer overflow (12%), 5 memory safety (6%). Severity: 2 high, 31 medium, 50 low.
- 24 pull requests, all merged. Median time from report to merged fix: 5 days (mean 9 +/- 10).
- Developers added 89 code contracts themselves by August 2019 and commented on proof pull requests.
- AWS C Common proofs cover memory safety of functions that account for 98% of calls into the library from the AWS Encryption SDK for C. The other 2% use concurrency, outside tool scope.
- CBMC flags used: `--bounds-check`, `--conversion-check`, `--div-by-zero-check`, `--float-overflow-check`, `--nan-check`, `--pointer-check`, `--pointer-overflow-check`, `--pointer-primitive-check`, `--signed-overflow-check`, `--unsigned-overflow-check`, `--undefined-shift-check`, `--unwinding-assertions`.
- Example bug: initializing `aws_array_list` multiplies length by item size. On a 32-bit machine, a length of 2^30 and an item size of 2^6 (read from the garbled PDF text) wrap to an allocation of 2^4 bytes, too small for one element. The fix was safe arithmetic helpers used wherever CBMC reported a possible overflow. CI then fails if a new overflow appears.
- Benign overflows: developers must confirm intent before an error is suppressed.

## CI for proofs (section 5 and 6)

- Proofs live in the same repository as the code. Whoever moves files or changes APIs must keep proofs working. Results show beside other checks on pull requests, each property with a tick or cross, and a failure links to a concrete trace.
- Event-driven, serverless CI. Median proof harness: 88 seconds. CI start-up latency: 359 seconds. In 60 days no proof failures occurred in AWS C Common.
- Real-world problems: force pushes (the commit may vanish; check with `git cat-file -e <sha>` before alarming), GitHub's 5,000 status updates per hour limit (fixed with a queue), per-team branch policies, varied git and Makefile structures (submodules, CMake), and refactorings that break Makefile paths.

## Conclusions and open problem

- Takeaways: spec in code, declarative unit-test-like proofs, proofs in the developer workflow, fix bugs instead of only reporting them.
- Open challenge: the long-term cost of keeping proofs in sync with code after the verification team moves on.
