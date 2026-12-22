# From Finding to Fixing: Reducing maintainer burden with automated patches — Google Security Blog (raw capture)

> Source: https://blog.google/security/from-finding-to-fixing-reducing-maintainer-burden-with-automated-patches/
> Publisher: Google (Security blog) · Date: 2026-07-29
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full.

Authors: Alex Kilian (Senior Product Manager, Software Supply Chain Integrity) and Dustin Ingram (Staff Software Engineer, Product Security).

## Introduction (no heading)

- OSS-Fuzz launched in 2016 and has found and reported tens of thousands of bugs. More findings put more burden on maintainers: they must maintain fuzzing targets and write fixes.
- In 2023 Google showed that AI models can write and improve fuzzing targets, which raised OSS-Fuzz coverage and found new vulnerabilities in critical software such as OpenSSL.
- New step: OSS-Fuzz's pipeline now feeds findings to CodeMender, Google DeepMind's AI agent for code security. The pipeline looks for the root cause, writes a fix, and delivers a patch with the report.

## How it works: OSS-Fuzz plus CodeMender

- Google says purely agentic scanners often give reports with a high rate of false positives, and that scanning large repositories continuously with frontier models costs too much for most projects.
- Google says traditional fuzzing stays part of defense in depth. OSS-Fuzz gives validated security bugs at scale with, per Google, a "near-zero false positive rate".
- When OSS-Fuzz finds a vulnerability, it passes crash details and source context to CodeMender. The agent explores multiple code paths and hypotheses in parallel to find the root cause, writes a patch, and validates that the patch does not break functionality.

## Ensuring quality

- Google acknowledges that maintainers are overwhelmed by AI submissions and that many AI patches have net-negative value after triage and review costs. Many projects have published AI-contribution policies.
- Controls Google describes: check each repository's guidelines first and withhold submissions if the project restricts AI code; test every fix in an isolated environment (compiles, fixes the crash, no regression in functionality tests); during the beta, Google engineers personally review proposed patches.

## Get started

- Automated patches are available for C and C++ projects in which OSS-Fuzz detects memory safety vulnerabilities.
- Projects already in OSS-Fuzz need no configuration change. The pipeline attaches CodeMender patches to eligible reports. A project can opt out at any time through its OSS-Fuzz configuration.
- Recipients of private disclosures can give feedback through their disclosure channel and the OSS-Fuzz Buganizer issue. Wider feedback goes through GitHub.
