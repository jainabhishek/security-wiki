# LLMs Are the Key to Mutation Testing and Better Compliance — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2025/09/30/security/llms-are-the-key-to-mutation-testing-and-better-compliance/
> Publisher: Engineering at Meta · Date: 2025-09-30 (author: Mark Harman)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## Introduction
- Follows keynotes at FSE 2025 and EuroSTAR 2025. Describes Meta's Automated Compliance Hardening (ACH) tool (paper: arXiv 2501.12862), an LLM-based test tool that automates parts of compliance (mainly privacy) at Meta.
- Mutation testing inserts faults (mutants) into code to check whether tests detect them. Statement or branch coverage can pass while a bug stays undetected. Mutation testing needs existing tests.
- ACH uses LLMs to generate mutants for a stated fault class from plain-text prompts, then generates tests that catch ("kill") those mutants.

## Five barriers to mutation testing, and how ACH answers each
1. Not scalable: traditional tools make too many mutants. ACH makes fewer, targeted mutants (for example privacy faults).
2. Unrealistic mutants: rule-based operators ignore domain context. ACH lets an engineer describe the concern in text and builds realistic bugs.
3. Equivalent mutants (undecidable in general): an LLM Equivalence Detector agent judges them. Alone: precision 0.79, recall 0.47. With simple static preprocessing such as stripping comments: 0.95 and 0.96.
4. High compute cost: ACH tests are cheaper to run and easier to deploy. Trial: October to December 2024, privacy testing on Facebook, Instagram, WhatsApp, Quest, and Ray-Ban Meta glasses. Over thousands of mutants and hundreds of generated tests, privacy engineers accepted 73% of tests; 36% were judged privacy relevant.
5. Overstretching effort: ACH mutants stay tied to the concern; many generated tests add coverage and catch faults that existing tests miss.

## Catching JiTTest Challenge
- Hardening tests guard against regressions. Catching tests find faults in new or changed code.
- Just-in-time (JiT) tests are generated for human review at pull request time. The hard part is the Test Oracle Problem (telling correct from incorrect behavior).
- Meta proposes the Catching JiTTest Challenge (arXiv 2504.16472): build systems that reveal bugs in pull requests with high precision, with humans in the loop to keep false positives low.

## Outlook
- ACH tests so far used privacy faults and Kotlin. Meta plans more domains and languages, and fine-tuning and prompt work for mutant precision.
- Meta wants to study how developers use LLM-generated tests.
