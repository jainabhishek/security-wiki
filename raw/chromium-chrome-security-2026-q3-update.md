# Chrome Security 2026 Q3 Update — Chromium project (raw capture)

> Source: https://www.chromium.org/Home/chromium-security/quarterly-updates/
> Publisher: Chromium project (Chrome Security team, signed "Jasika") · Date: 2026 Q3 (the page shows no day)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the page holds every quarterly update since 2023, about 428,000 characters). Only the "Q3 2026" section was read in full and captured; older quarters were skimmed. Condensed paraphrase.

## Counter-abuse and networking

- Suspicious site warnings now roll out to Enhanced Protection users. They show on sites that look like known phishing or scam sites, in addition to the red interstitial for high-confidence verdicts.
- Chrome published an update on reducing abusive notifications. Extension install policy now restricts policy-installed extensions that change the default search engine or new tab page on low-trust, unmanaged devices.
- Merkle Tree Certificates (MTC) for quantum-resistant HTTPS: specs, root program policy, and Chrome and BoringSSL code near final. Five of the largest CAs, Apple, and Edge committed to take part.
- Ask-Before-HTTP, already on for Enhanced Protection users, is set for all users in the first half of Q4.
- After ccTLD registry hijacks (.gh, .sl, .as), Chrome used Certificate Transparency and CRLSets to block unauthorized certificates for Google properties and suspected global brands.

## AI-era vulnerability work (exploit defense teams)

- The post "Stronger with every update: How we're making Chrome and the web safer in the AI Era" describes the end-to-end plan for discovery, triage, remediation, release cadence, and memory safety. Since it appeared, Chrome found and patched 1,472 more security bugs, for 3,138 security bugs fixed in 2026 so far.
- From Chrome 157, an automated AI security scanning pipeline analyzes thousands of newly landed Chromium commits within 24 hours. It runs in isolated, network-restricted sandboxes. It aims to fix new flaws before they reach Stable.
- The multi-agent discovery and critic workflows now use the newest frontier models, including "Gemini 3.8 Flash" and "Gemini 3.8 Flash Cyber".
- Patch gap work (time from public fix commit to users running the fixed release): on macOS, relaunching Chrome in the background when it reaches a "zero-window" state raised one-day patch adoption by 56%. Experiments extend to all desktop platforms (restart when idle). On mobile, the gap is mostly download delay, since store updates wait for charging and Wi-Fi. Chrome builds in-app update prompts. A dynamic patching effort (security updates without a full restart) builds its distribution pipeline.

## Making C++ safer

- Chrome 152 began converting `DCHECK` to `CHECK`, now up to 5,000 conversions per milestone, planned until at least Chrome 159.
- `-fsanitize=unreachable` is under study for shipping.
- MiraclePtr is now fully enforced on all processes and all platforms, and the Cast OS and Android renderer exemptions are gone. It protects against use-after-free.
- Rust: Crubit bindings for calling Rust from C++ are available. The C++-from-Rust direction is in progress. Rust parsers for CBOR and Structured Headers are in stable experiments. The Pix QR code scanner moved to Rust. With Microsoft Edge Security, a Rust JPEG decoder and encoder is in experiments; the Rust BMP decoder reached 100% Stable in Q2 and Edge removed the old C++ BMP decoder.
- Windows: Basic Sandbox and Process Isolation work continues. Process Isolation shows in `chrome://settings/system` after enabling `chrome://flags/#enable-process-isolation-ui`.

## Fuzzing

- V8's Fuzzilli can integrate with the Binaryen fuzzer, so Binaryen-made WebAssembly modules run with Fuzzilli-made JavaScript. It added support for async iterators and custom descriptors in WebAssembly.
- The fuzzer VRP program restarted and accepts blackbox fuzzers that run on ClusterFuzz.

## Product security and dependencies

- All incoming security bug reports are now reproduced automatically, rated with the severity guidelines, and routed to the right team. Median triage time fell from days to minutes. Low-quality reports are filtered out before engineers see them.
- Chrome published VRP changes for the AI era, added Chrome flags to demonstrate some bug types, and rebuilt the CVE issuing pipeline with generated descriptions.
- Third-party dependencies that need patches or generated code can be kept current with Crowbar (workflow doc in `docs/managing-third-party/crowbar-workflow.md`). New dependencies should adopt it at first import. Existing owners onboard from Q4.
