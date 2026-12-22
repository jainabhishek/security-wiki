# Security-Focused Guide for AI Code Assistant Instructions — OpenSSF (raw capture)

> Source: https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions
> Publisher: OpenSSF Best Practices Working Group and AI/ML Working Group · Date: 2025-08-01
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text of about 55,000 characters read; condensed paraphrase). The guide states its recommendations rest on expert opinion and the literature, and invites experiments and feedback.

## Purpose

- Explain how to improve the security of AI code assistant output through custom prompts or instruction files: Claude Code `CLAUDE.md`, GitHub Copilot instructions file, Cline rules, Cursor rules, Kiro steering, and similar.

## TL;DR points

1. You are the developer, AI is the assistant. You stay responsible for harm the code may cause. Review AI code like a colleague's code (cites IFIP code of ethics and the ANSSI and BSI guide on AI coding assistants).
2. Apply engineering practices always: code review, testing, static analysis, documentation, version control. Cites BaxBench (Vero et al.): about half of correct generated programs could be exploited.
3. Be security-conscious: AI code often has bugs. Typical issues: outdated cryptography, outdated dependencies, missing error handling, leaked secrets. Check dependency suggestions. Cites a study of LLM secure code generation (arXiv 2503.15554) and ANSSI and BSI (about 40 percent of programs had vulnerabilities in their cited work).
4. Guide the AI: write precise prompts with security requirements. Direct the tool to build its own instruction file from this guide. Cites arXiv 2504.20612 and 2506.23034.
5. Ask the AI to review and improve its own work, called Recursive Criticism and Improvement (RCI): "Review your previous answer and find problems with your answer", then "Based on the problems you found, improve your answer". Repeat as needed. Use linters, SAST tools, and similar.
6. State concerns to the AI in detail and ask it to analyze specific code. Check that facts you state are facts.

## Sample instructions (copy and trim)

The guide offers a block of instruction lines. Use only the lines that apply, because irrelevant lines can cause extra or wrong code. The lines cover:

- Input checks for format and length; validate function arguments; parameterized queries; escape user content in HTML; safe frameworks or encoding for output contexts.
- No API keys, passwords, or secrets in code output; use environment variables or vault references; standard libraries for passwords and tokens; role-based access checks; constant-time comparison for session IDs, API keys, tokens, password hashes, and nonces.
- Handle and log errors without exposing internal details; use configurable security logging; avoid logging PII; no PII in plaintext.
- Safe defaults (HTTPS, strong encryption, disable insecure protocols); least privilege; unit tests (including negative tests) for security-critical functions; mark placeholder `TODO` code for security review.
- Dependencies: use popular, community-trusted libraries; no malicious or hallucinated dependencies; use the official package manager; pin exact versions or ranges; prefer latest stable and update often; generate an SBOM in SPDX or CycloneDX; use in-toto attestations for build and deploy records; verify integrity of external resources (checksums or signatures).
- Crypto: prefer high-level libraries; never roll your own.
- OS and files: safe functions, secure file modes, random temp files, drop privileges.
- Web: security headers (Content Security Policy, X-Frame-Options), framework cookie and session protections; no links to untrusted third-party hosts for critical libraries (use local hosting or CDN with integrity checks).
- Cloud: follow provider guidance; encrypt at rest and in transit; keys through cloud KMS.
- Containers: minimal base images, no root user, official images, pin by immutable digest (SHA256) instead of `latest`; verify signatures with `cosign` or `notation`; Kubernetes admission controllers to enforce signature checks.
- Mobile and desktop: platform secure storage; no plaintext sensitive data.
- CI/CD: secrets in GitHub Secrets or environment variables; add SAST, DAST, and dependency checks; infrastructure-as-code with least access; pin GitHub Actions to a specific SHA.
- Language rules: C and C++ (bounds-checked functions such as `strlcpy`, avoid `gets`, compiler defenses: stack canaries, fortify source, DEP/NX); Rust (avoid `unsafe`, document it); memory-safe languages (use safe APIs); Go (use the data race detector); Python (no `exec` or `eval` on user input, `subprocess` with `shell=False`, PEP 8 and type hints); JavaScript and TypeScript (prepared statements, encode HTML data); Java (Spring security annotations, `BCryptPasswordEncoder`); C# (.NET crypto and identity libraries); never disable XML entity security or type checking in deserialization.
- Standards: follow OWASP Top 10 and OWASP ASVS; SAFECode practices; compliance needs (HIPAA, PCI-DSS); run or simulate CodeQL, Bandit, Semgrep, OWASP Dependency-Check and fix findings until clean.

## Section notes

- Secure coding principles section: input validation and output encoding; authentication, authorization, and secrets; error handling and logging; secure defaults; security testing; data protection.
- Persona pattern: the guide does not generally recommend telling the AI to "act as a software security expert", because some experiments found that it often performs worse.
- Supply chain section: cites the Spracklen et al. study (19.7 percent of proposed packages did not exist) and slopsquatting; tell the AI to prefer vetted libraries, but verify new dependencies independently.
- Platform and runtime section, language-specific section, and standards section (OWASP Top 10, ASVS, CWE Top 25, SEI CERT, SAFECode) repeat the sample lines with explanation. A "continuous improvement hooks" item asks the AI to add review TODOs for complex logic and third-party components.
- Appendix: citations (Wiz Research on rules files, ANSSI and BSI, BaxBench, and several arXiv studies).
