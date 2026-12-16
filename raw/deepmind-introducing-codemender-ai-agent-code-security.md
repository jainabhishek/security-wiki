# Introducing CodeMender: an AI agent for code security — Google DeepMind (raw capture)

> Source: https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security/
> Publisher: Google DeepMind (Raluca Ada Popa, Four Flynn) · Date: 2025-10-06
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- Early results of CodeMender, an AI agent that improves code security automatically. Humans struggle to find and fix vulnerabilities even with fuzzing. Big Sleep and OSS-Fuzz-based AI work found zero-days in well-tested software, so humans will not keep up alone.
- CodeMender is reactive (patch new bugs) and proactive (rewrite code, remove whole bug classes). In six months of building, Google upstreamed 72 security fixes to open-source projects, some in projects up to 4.5 million lines.

## CodeMender in action

- Built on Gemini Deep Think models. Tools let it reason about code before changes and validate changes automatically.
- Validation surfaces for human review only patches that fix the root cause, are functionally correct, cause no regressions, and follow style guidelines.
- Techniques: advanced program analysis (static analysis, dynamic analysis, differential testing, fuzzing, SMT solvers) to find root causes; multi-agent design, for example an LLM-based critique tool that compares original and changed code to check for regressions and trigger self-correction.

## Fixing vulnerabilities

- Uses a debugger, a source code browser, and other tools to find root causes.
- Example 1: a crash report showed a heap buffer overflow, but the real cause was wrong stack handling of XML elements during parsing. The final patch changed a few lines.
- Example 2: a non-trivial patch for an object lifetime issue that also changed a custom C code generator in the project.

## Proactive rewriting

- CodeMender applied `-fbounds-safety` annotations to parts of libwebp. The compiler then adds bounds checks. Google says this would have made CVE-2023-4863 (a libwebp heap overflow used in a zero-click iOS exploit) and most other buffer overflows in annotated code unexploitable.
- The agent fixes compile errors and test failures caused by its own annotations. An LLM judge tool set for functional equivalence checks changed functions, and the agent self-corrects on failure.

## Making software secure for everyone

- Cautious rollout: human researchers review every patch before it goes upstream. Google will gradually contact maintainers of critical open-source projects with patches and hopes to release CodeMender to all developers. Technical papers planned.
- Credits: Alex Rebert, Arman Hasanzadeh, Carlo Lemos, Charles Sutton, Dongge Liu, Gogul Balakrishnan, Hiep Chu, James Zern, Koushik Sen, Lihao Liang, Max Shavrick, Oliver Chang, Petros Maniatis.
