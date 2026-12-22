# Rust at Scale: An Added Layer of Security for WhatsApp — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2026/01/27/security/rust-at-scale-security-whatsapp/
> Publisher: Engineering at Meta · Date: 2026-01-27
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Authors: Daniel Sommermann, Baojun Wang. Category: Security & Privacy.

## Summary bullets (top of post)

- WhatsApp rolled out a new layer of security built with Rust, as part of hardening against malware.
- Meta says its Rust media consistency library, shipped to billions of devices and browsers, shows Rust is production ready at global scale.

## Our Media Handling Strategy

- WhatsApp provides default end-to-end encryption for over 3 billion people.
- Users share media and documents. WhatsApp warns about dangerous attachments such as APKs. Rare, sophisticated malware could hide in a benign-looking image or video and target unpatched bugs in the OS, OS libraries, or the app.
- WhatsApp increasingly uses Rust, including in media sharing. Meta says this is the largest rollout of any Rust library that it knows of.

## 2015 Android vulnerability: a wake-up call

- In 2015 the "Stagefright" bug (CISA alert of 2015-07-28) hit Android. The bug sat in OS media libraries, so apps could not patch it.
- Users often take months to update the OS. WhatsApp wanted protection even with a vulnerable OS.
- WhatsApp already had a cross-platform C++ library, "wamedia", that formats MP4 files consistently. Meta changed it to detect files that break the MP4 standard and could trigger bugs in a vulnerable receiver OS library. This protected users faster than waiting for OS updates.
- Because the media checks run automatically on download and handle untrusted input, wamedia was an early candidate for a memory-safe language.

## Our Solution: Rust at Scale

- Meta built the Rust version of wamedia in parallel with the C++ version, not as an incremental rewrite.
- It used differential fuzzing plus integration and unit tests to check that the two versions behave the same.
- Two hurdles: the binary-size increase from the Rust standard library, and build-system support for every platform WhatsApp supports. WhatsApp made a long-term bet to build that support.
- Result: 160,000 lines of C++ (excluding tests) were replaced by 90,000 lines of Rust (including tests).
- Meta reports the Rust version has performance and runtime memory advantages over the C++ version.
- Rust shipped to all WhatsApp users on Android, iOS, Mac, Web, Wearables, and more.
- Over time Meta added checks for non-conformant structures in certain file types, to protect downstream libraries from parser-differential attempts.
- Higher-risk file types get risk-indicator checks even if well formed. Example: PDFs with embedded files or scripting elements.
- The system detects a file type that masquerades as another through a spoofed extension or MIME type.
- Known dangerous types (executables, apps) are flagged for special handling in the UX.
- The whole set of checks is called "Kaleidoscope". Meta says format checks do not stop every attack but mitigate many.
- Each month the libraries ship to billions of phones, laptops, desktops, watches, and browsers, for WhatsApp, Messenger, and Instagram. Meta calls this the largest deployment of Rust to diverse end-user platforms that it knows of.

## How Rust fits WhatsApp's approach to app security

- Other investments named: default end-to-end encryption, encrypted backups, key transparency, call protections.
- WhatsApp reports CVEs for important issues it finds, even without evidence of exploitation.
- Risk identification: internal and external audits (for example NCC Group's public assessment of encrypted backups), fuzzing, static analysis, supply chain management, automated attack surface analysis, bug bounty (including the WhatsApp Research Proxy).
- Meta found that most of the high-severity vulnerabilities it published were memory-safety bugs in C and C++ code.
- Three parallel strategies: (1) design the product to minimize attack surface; (2) invest in security assurance for remaining C and C++ code; (3) default to memory-safe languages for new code.
- C and C++ protections named: CFI, hardened memory allocators, safer buffer handling APIs. C/C++ developers get specialized training, guidelines, and automated security analysis on changes. Strict SLAs apply to fixing issues found.

## Accelerating Rust adoption

- Rust let the security team build a secure, high-performance, cross-platform media library.
- Security teams at WhatsApp and Meta plan to point interested teams to high-impact Rust adoption opportunities and expect adoption to accelerate over the coming years.
