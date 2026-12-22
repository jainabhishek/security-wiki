# Discovering cryptographic weaknesses with Claude — Anthropic (raw capture)

> Source: https://www.anthropic.com/research/discovering-cryptographic-weaknesses
> Publisher: Anthropic (Frontier Red Team) · Date: 2026-07-28 (an edit on 2026-07-29 fixed an academic affiliation)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (full page text, condensed). The page flattened exponents (for example "264"); this capture reads them as powers of 2 (2^64), which fits the context.

## Summary

- Researchers used Claude Mythos Preview to find better attacks on two cryptographic algorithms. Attack 1 weakens HAWK, a post-quantum digital signature scheme. Attack 2 improves a known attack on round-reduced AES.
- Anthropic states neither result affects any production system. HAWK is only a candidate scheme. The AES attack covers 7 of 10 rounds of AES-128, not the full cipher.

## Introduction

- Earlier, Mythos Preview found implementation bugs in major crypto libraries (OpenSSL CVE-2026-45445, wolfSSL CVE-2026-5194). The new work finds flaws in the algorithms themselves.
- HAWK survived two rounds of NIST review over two years. Mythos improved the best-known attack in about 60 hours, effectively halving key strength.
- The AES result speeds up the previous best attack by 200-800x.
- Mostly autonomous. One researcher worked with Claude for a week on HAWK. Another built a scaffold (prompts plus code on top of Claude Code, with a safe experiment environment and result logging) that let Claude find the AES attack on its own. Each result cost about $100,000 in API cost.
- Anthropic partnered with ETH Zurich, Tel Aviv University, and TU Berlin to build CryptanalysisBench (arXiv 2607.18538), a benchmark packaging many ciphers.
- Disclosure: Anthropic shared the HAWK attack with the HAWK authors in June, and posted to the NIST mailing list at release time. It consulted academics and shared advance copies with US government and industry partners.

## Improved key-recovery attack on HAWK

- HAWK is a third-round candidate in NIST's call for additional post-quantum signatures. Its security rests on the Lattice Isomorphism Problem.
- The attack finds a nontrivial automorphism in HAWK's lattice. Earlier work (ePrint 2025/928) showed such an automorphism would permit an attack but did not show one exists in HAWK's lattice.
- Result: a faster, still exponential, enumeration attack. Effective key size halves; HAWK keys must double to keep the same security. For HAWK-256 the expected key-recovery cost drops from 2^64 to 2^38. Larger sizes stay impractical to attack.
- The attack is specific to HAWK. It does not affect other NIST post-quantum candidates or lattice cryptography in general.
- Process: Mythos worked semi-autonomously in a Claude Code-like harness with several worker agents in a sandbox, with Python, Sage, and published papers. The human operator had a theoretical CS background but was not a lattice-crypto expert. Total effort about 60 hours and about $100,000. Two workers together found the key idea: one dismissed it early, the other exploited it. Mythos built an end-to-end verification pipeline to check the attack.
- Context: SIKE, a NIST candidate, was broken in an hour on a laptop in 2022. Late findings in candidate schemes are normal.

## Improved attack on reduced-round AES

- Target: AES-128 cut to 7 of its 10 rounds. Threat model: chosen plaintext (the prior work assumes 2^105 chosen plaintexts, so the attack is impractical but measures cost).
- Mythos improved the best meet-in-the-middle attack (trades time for space with a large lookup table). It invented a fingerprint, named the Möbius Bridge, that does not depend on one 256-value guess. That removes a factor of 256 in work. Extra optimizations pay for the costlier transform. Net speedup: 200-800x, depending on how runtime is measured.
- Discovery: Claude first refused to try, saying that AES r5/r6/r7 is "genuinely hard" and heavily studied. One prompt from the researcher (that models think it is impossible and need prodding) led Claude to rewrite its own harness to search for novel ideas. Over three days Claude wrote several hundred million tokens with only three substantive human prompts urging real research. It found the Möbius Bridge idea after three days and refined it over a few more days, after about one billion output tokens.
- Validation was the bottleneck. Researchers spent several hundred hours learning enough cryptography to check the claim. It took two researchers nearly a month to gain confidence, against one week of model work.
- Anthropic released the paper, the chain of thought (rewritten by Claude for readability, one of many sessions), and demo code (github.com/anthropics/cryptography-research-demo).
- After confirming HAWK, Anthropic tested whether the AES scaffold could rediscover the HAWK break. It could.

## Further work

- LEA (Lightweight Encryption Algorithm, ISO/IEC 29192-2:2019, 24 rounds): Mythos built a practical attack on 13 rounds that recovers the key with fewer than 2^30 plaintexts in under an hour on a desktop. It runs end to end, so it is easy to verify. Prior best: 2^98 plaintext pairs and 2^86 work. Full results pending.
- Serpent-128 (32 rounds): a practical full key-recovery on 6 rounds (prior work needs more than 2^70 plaintext pairs and 2^90 decryptions).
- Smaller gains (<10x) on Salsa20, Poseidon, and SHA-1.
- Plan: keep running CryptanalysisBench to track capability; hold an academic workshop.

## Conclusions

- Other labs' models have resolved Erdős problems; Anthropic says Claude Fable 5 resolved the Jacobian Conjecture.
- Anthropic's claim: Claude now does cryptographic research at the level of top experts.
- Human review may become the bottleneck, as it already is for vulnerability triage, verification, and remediation in software security.
- Anthropic asks how researchers should react if a model finds an attack with real-world impact, and calls for input from academia, government, and industry.
