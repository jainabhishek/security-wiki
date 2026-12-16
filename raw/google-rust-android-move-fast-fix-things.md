# Rust in Android: move fast and fix things — Google Security Blog (raw capture)

> Source: https://blog.google/security/rust-in-android-move-fast-fix-things/
> Publisher: Google (Security blog), author Jeff Vander Stoep · Date: 2025-11-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full. The charts are not captured; numbers come from the text.

## Introduction

- Follows the 2024 post on prevention in new code. The 2025 data shows memory safety vulnerabilities below 20% of total Android vulnerabilities for the first time.
- Data covers first-party and third-party (open source) changes to the Android platform in C, C++, Java, Kotlin, and Rust. The post came out a couple of months before year end, but Android's 90-day patch window means results are very likely close to final.
- Headline claims: 1000x reduction in memory safety vulnerability density in Rust compared with C and C++; Rust changes have a 4x lower rollback rate and spend 25% less time in code review.

## Building better software, faster

- Rust is a direct alternative to C and C++ for systems code. Java and Kotlin are complementary. Analysis is on new and actively developed code.
- New Rust code volume now rivals C++ in first-party code, so process metrics can be compared. Method: DORA metrics (throughput and stability), similar-sized changes (Gerrit definitions; Rust is slightly denser, which favors C++), similar developer pools (first-party platform developers, many contribute in both), trends over time.
- Throughput: Rust changes of similar size need about 20% fewer revisions (consistent since 2023) and spend about 25% less time in review. The authors speculate the 2023-to-2024 improvement reflects growing Rust expertise.
- Stability: for medium and large changes, the rollback rate of Rust is about 4x lower than C++ and still falling. A 2022 survey of Google engineers found Rust easier to review and more likely to be correct.
- Conclusion drawn: the safer path is also the faster one.

## Expanding reach

- Kernel: Android's 6.12 Linux kernel is the first with Rust support enabled, with the first production Rust driver. Ongoing work with Arm and Collabora on a Rust kernel-mode GPU driver.
- Firmware: Rust in firmware for years; tutorials and code released; collaboration with Arm on Rusted Firmware-A.
- First-party apps: Nearby Presence (Bluetooth discovery protocol, in Google Play Services); MLS for RCS messaging (in Google Messages in a future release); Chromium parsers for PNG, JSON, and web fonts replaced with Rust, easing the "Rule of 2".

## First Rust memory safety vulnerability, almost

- A linear buffer overflow in CrabbyAVIF was found before release. Google assigned CVE-2025-48530 to track the patch.
- Android's Scudo hardened allocator made it non-exploitable, because guard pages surround secondary allocations. It also turned silent corruption into a crash. Google found that crash reporting did not clearly show an overflow, and fixed it. Google works with partners to make Scudo mandatory, and will issue CVEs for vulnerabilities that Scudo would prevent.
- Unsafe code cannot be banned in OS development. Google is adding an "unsafe code" deep dive to its Comprehensive Rust training (soundness, undefined behavior, safety comments, encapsulation in safe abstractions).

## Vulnerability densities

- Estimate: about 5 million lines of Rust in the Android platform and one potential memory safety vulnerability (fixed pre-release) gives 0.2 vulnerabilities per million lines (MLOC).
- Historical C and C++ density: close to 1,000 memory safety vulnerabilities per MLOC. So Rust is tracking more than 1000x lower.
- About 4% of the Rust code is in `unsafe{}` blocks. Google's data say even assuming unsafe Rust is as buggy per line as C or C++ overestimates the risk. Possible reasons: `unsafe{}` does not disable most checks, encapsulation allows local reasoning, extra scrutiny of unsafe blocks.

## Final thoughts

Past approaches (static analysis, runtime mitigations, sandboxing, reactive patching) cost performance and productivity and gave insufficient assurance. C and C++ will persist, and hardware and software mitigations stay important. Rust gives "move faster while fixing things".
