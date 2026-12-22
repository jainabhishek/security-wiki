# How to fix a bug in a fix — Google Project Zero (raw capture)

> Source: https://projectzero.google/2026/10/emergency-patching.html
> Publisher: Google Project Zero · Date: 2026-10-06 · Author: Natalie Silvanovich
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Purpose

- Some vendors fear they cannot fix a vulnerability under active exploitation because of limits in their patch delivery. Project Zero summarizes systems that large vendors use to fix small numbers of vulnerabilities much faster than the normal update process. It wants vendors to plan an emergency fix path before they need one.

## Why patching takes time (stages)

1. Triage: report received, validated, prioritized, assigned.
2. Patch development: write, review, commit.
3. Testing: formal tests, automated tests, alpha and beta rollouts.
4. Partner review: for example carrier acceptance for mobile updates.
5. Delivery: patch reaches users and installs.
6. Activation: sometimes a restart.

## Challenges of emergency patches

- Triage and development are usually fast in an emergency. Delays there occur only for very complex bugs or when a vendor lacks a full inventory of its components and their maintainers. Partner agreements usually allow emergency exceptions.
- Testing and delivery limit speed most. Untested updates can "brick" devices, corrupt data, or make users less willing to update later. Cost of a bad update differs by software: an app can be re-installed; a bricked device must be returned.
- Updates roll out slowly on purpose, so problems show up before they reach many users. Fast patching and avoiding buggy patches pull against each other.
- Other limits: devices that poll on an interval; push systems need more infrastructure; user-interaction installs get delayed; network speed and data cost; load on delivery infrastructure; restarts (Chrome and Microsoft have written about them).

## Emergency patching methods

- Feature flags: conditional code controlled by a remote server value. Tests can run in advance with each flag value. Delivery is tiny. Example: Apple disabled Group FaceTime with a flag in 2019. Some vendors can switch media codecs in 0-click contexts. Meta's "dual stack" WebRTC (two versions in one binary, chosen by a flag, described in an April 2026 post) lets users move back quickly. A dual stack of two different libraries (for example two H264 libraries) could make a vulnerability unreachable. A second build with mitigations such as ASAN or DCHECKs is possible.
- Filtering: a dynamically updatable ruleset (for example a regular expression) applied to untrusted input. Example: Android's Intent Firewall, which uses a dynamically updated XML file; used in 2026 to block vulnerabilities in third-party Android wallets. Endpoint tools such as Microsoft Defender and Google Play Protect can carry such rules. Filtering is more flexible than flags but can cost performance and needs testing after the bug is known, since filters can break needed functions.
- Alternate channels: a faster path for small updates. Example: Android Pony Express (APEX) updates high-risk components outside a full system update. Some applications update single libraries by checking a flag and loading with `dlopen` or similar. This is risky if the client does not verify the library came from the vendor.
- Hotpatching: apply small units of binary code to a running process. Examples: Linux Livepatch, Windows hotpatch. Limits: patches that change a shared structure are often not supported. Risks: needs write-execute page mapping at some point (can weaken exploit mitigations), and it helps delivery but not testing.

## Why now

- LLMs raise discovery and exploitation capability for attackers and defenders. More actors can perform novel attacks faster. Rapid update mechanisms do not need to fix every bug; flags, filtering, and alternate channels can handle the likely and severe cases. Vendors should list their update mechanisms now and fill the gaps.
