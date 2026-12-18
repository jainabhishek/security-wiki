# Bringing Rust to the Pixel Baseband — Google Android Security (raw capture)

> Source: https://blog.google/security/bringing-rust-to-the-pixel-baseband/
> Publisher: Google (Android Security; author Jiacheng Lu, Google Pixel Team) · Date: 2026-04-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The manifest lists WebFetch; `fetch_text.py` returned the full page.

## Context and goal

- Google is hardening the Pixel cellular baseband modem. Pixel 9 shipped mitigations against memory-safety bugs. For Pixel 10, Google integrated a memory-safe Rust DNS parser into the modem firmware. It follows the 2024 post "Deploying Rust in Existing Firmware Codebases".
- Google says Pixel 10 is the first Pixel device to integrate a memory-safe language into its modem. The parser removes a class of vulnerabilities in a risky area and lays groundwork for more memory-safe code.
- Why the modem: attackers and researchers show growing interest. Project Zero gained remote code execution on Pixel modems over the Internet (2023). The modem has tens of megabytes of executable code, mostly memory-unsafe, with a remote attack surface.
- Why DNS: even basic functions such as call forwarding use DNS in modern cellular networks. DNS parsing handles untrusted data, and memory-unsafe implementations lead to bugs (example given: CVE-2024-27227).

## Library choice and `no_std`

- Google evaluated several open source DNS crates and chose `hickory-proto`: well maintained, over 75% test coverage, widely used.
- It lacked `no_std` support (needed for bare metal), so Google added it to the crate and its dependencies. Upstream pull requests: hickory-dns #2104, rust-url #831, ipnet #58. The work also produced a `no_std` URL parser.
- Code size (size-optimized build): Rust shim that calls hickory-proto on a DNS response 4 KB; `core`, `alloc`, `compiler_builtins` 17 KB (one-time, reusable); hickory-proto with dependencies 350 KB; total 371 KB. The Pixel modem is not tightly memory constrained, so Google put community support and code quality first. It says size could block other embedded systems and suggests feature flags as future work.

## Integration steps

- First wrote Rust unit tests for basic arithmetic, dynamic allocation, and FFI, to check the Rust and C firmware link.
- Build: Google compared (1) building a `staticlib` with `cargo` and linking it, and (2) calling `rustc` directly from the existing build system. Option 1 does not scale, because linking several staticlibs can cause duplicate symbol errors. Google chose option 2, using the Pigweed GN build, which has Rust targets. It compiled all crates (hickory-proto, its dependencies, `core`, `compiler_builtins`, `alloc`) to `rlib` files and made one `staticlib` target whose `lib.rs` references them with `extern crate`.
- `core`, `alloc`, `compiler_builtins`: sources come from Android's Rust toolchain. `alloc` uses a `GlobalAlloc` implementation that calls the firmware's existing allocator through FFI (`mem_malloc`, `mem_free`). The Rust `panic_handler` calls the firmware's Pigweed crash backend (`PwCrashBackend`) through FFI, so Rust and C/C++ share one crash handler.
- Linking: extract objects from the Rust staticlib with `llvm-ar -x` and give them to the existing linker step.
- Problem found: after adding Rust `core` and `compiler_builtins`, tests showed power and performance regressions. The modem's optimized `memset` and `memcpy` were silently replaced by the weak-symbol versions in `compiler_builtins`, because both definitions were weak and the linker could not rank them. Fix: strip the `compiler_builtins` members from the staticlib before linking, with `llvm-ar -t <staticlib> | grep compiler_builtins | xargs llvm-ar -d <staticlib>`.
- API: the C declaration `int32_t process_dns_response(uint8_t*, int32_t);` is implemented in Rust as `pub unsafe extern "C" fn process_dns_response(...)`. The Rust function checks inputs, parses with `hickory_proto::op::Message::from_bytes`, loops over answers, and calls existing C functions through callbacks to update in-memory structures. It returns an integer error code. The `unsafe` blocks carry SAFETY comments. Google used `bindgen` for the complex callback types.
- Third-party crates: even with all features off, hickory-proto brings over 30 dependency crates. Google used `cargo-gnaw` (from Fuchsia), which runs `cargo metadata` and generates GN build rules.
