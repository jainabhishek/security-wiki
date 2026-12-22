---
title: Bringing Rust to the Pixel Baseband
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jiacheng Lu (Google Pixel Team)
date: 2026-04-10
source_url: https://blog.google/security/bringing-rust-to-the-pixel-baseband/
source_path: raw/google-bringing-rust-pixel-baseband.md
source_id: S047
publisher: Google (Android Security)
evidence: vendor-claim
tags: [rust, memory-safety, firmware, pixel, baseband, dns, ffi]
---

# Bringing Rust to the Pixel Baseband

> Google reports that Pixel 10 is its first phone to run a memory-safe Rust component in the cellular modem: a DNS response parser built on the `hickory-proto` crate.

## Summary

Google replaced the C DNS response parser in the Pixel 10 modem firmware with a Rust parser. The post explains the engineering: add `no_std` support to `hickory-proto`, build Rust with `rustc` through Pigweed GN, reuse the firmware allocator and crash handler through FFI, and link the result into the C/C++ image.

The post is an engineering account. It gives code size (371 KB total) and one performance bug (weak `memset` and `memcpy` replaced by `compiler_builtins`). It gives no vulnerability counts or before-and-after security data. Google's security claim, that the parser removes "an entire class of vulnerabilities", is a claim without measurement.

## Key points

- Target: DNS response parsing, which handles untrusted data from the network. Example bug class cited: CVE-2024-27227.
- Reason: Project Zero got remote code execution on Pixel modems in 2023. The modem has tens of megabytes of mostly memory-unsafe code.
- Code size: shim 4 KB, `core`/`alloc`/`compiler_builtins` 17 KB, hickory-proto and dependencies 350 KB, total 371 KB.
- Build choice: `rustc` through Pigweed GN, because several Rust staticlibs can cause duplicate symbol errors.
- Bug found: `compiler_builtins` weak symbols replaced optimized `memset` and `memcpy`. Fix: delete the `compiler_builtins` members from the staticlib before linking.
- hickory-proto pulls over 30 crates even with features off. `cargo-gnaw` generates the GN rules.
- Google upstreamed `no_std` changes to hickory-dns, rust-url, and ipnet.

## Practical takeaways

- Pick one parser of untrusted input, and rewrite only that part in Rust, behind the same C API.
- Keep the C function signature, so callers do not change. Return an integer error code across the FFI boundary.
- Check inputs on the Rust side of the boundary. Put a SAFETY comment on each `unsafe` block.
- Run Rust unit tests for allocation and FFI first, before the real parser.
- Test power and performance after you link Rust into firmware. Check which symbols the linker picks when both sides define weak symbols.
- Prefer a well-maintained crate with high test coverage. Be ready to upstream `no_std` changes.
- Use `cargo-gnaw` or an equal tool to generate build rules for many crates. Do not write them by hand.
- Measure code size early. 371 KB may be too much for small devices.

## Entities

[[google]]

## Concepts

[[memory-safety]], [[secure-by-design]], [[secure-coding]], [[package-registry-security]], [[dependency-management]]

## Notable claims & data

- Pixel 10 is "the first Pixel device" with a memory-safe language in its modem (Google's claim).
- Total Rust code size 371 KB. Over 30 transitive crates.
- No vulnerability-reduction numbers.

## Connections

- [[project-zero-effectiveness-mutational-grammar-fuzzing]] is the same company's work on finding bugs in parsers that remain in unsafe languages.
