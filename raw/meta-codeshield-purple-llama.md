# CodeShield (Insecure Code Detector) in Purple Llama — Meta (raw capture)

> Source: https://github.com/meta-llama/PurpleLlama/tree/main/CodeShield
> Publisher: Meta (GitHub, PurpleLlama) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The page is the README of the `CodeShield` folder. The folder holds `codeshield.py`, `example.py`, `insecure_code_detector/`, `notebook/`, and `tests/`. The README text was read in full. The source files were not read.

## Overview

- CodeShield is an inference-time filter that blocks insecure code that an LLM generates before it reaches production. Meta says LLMs can emit insecure code even when security-conditioned. It cites its CyberSecEval study (arXiv 2312.04724) that found this is common.
- It uses a static analysis library, the Insecure Code Detector (ICD). ICD runs a suite of static analysis tools over 7 programming languages and more than 50 CWEs.

## Use cases

- An LLM coding assistant in an IDE such as VS Code, where CodeShield can block insecure suggestions.
- Chatbots that give code snippets, where CodeShield can add a warning or block the whole response.
- Intended flow: scan the LLM output before the suggestion reaches the user-facing app.

## Latency

- Two-layer scan: first look for alarming patterns, then do a deeper analysis only if the content looks suspicious.
- Meta reports that in production over 98% of traffic is benign and needs no deep scan. About 99% of requests finish in 70 ms. For the rest, the p90 latency is 450 ms.

## Security signals

- CodeShield flags insecure snippets and also poor code hygiene, not only directly exploitable bugs.
- Apps can use the signal in different ways: speed up release of benign code, stop insecure code from being suggested, or show a warning to developers.

## Getting started

Follow the notebook in the folder.
