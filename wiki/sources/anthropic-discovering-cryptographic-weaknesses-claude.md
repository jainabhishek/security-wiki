---
title: Discovering cryptographic weaknesses with Claude
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic Frontier Red Team
date: 2026-07-28
source_url: https://www.anthropic.com/research/discovering-cryptographic-weaknesses
source_path: raw/anthropic-discovering-cryptographic-weaknesses-claude.md
source_id: S270
publisher: Anthropic
evidence: vendor-claim
models: ["Claude Mythos Preview"]
as_of: 2026-07-28
tags: [cryptography, ai-vulnerability-discovery, cryptanalysis, claude-mythos-preview]
---

# Discovering cryptographic weaknesses with Claude

> Anthropic reports that Claude Mythos Preview found a better attack on the HAWK signature scheme and a 200-800x faster attack on 7-round AES-128.

## Summary

Anthropic reports two research results from Claude Mythos Preview. First, an attack that halves the effective key size of HAWK, a post-quantum signature candidate in NIST's additional-signatures process. For HAWK-256, the expected attack cost drops from 2^64 to 2^38. Second, a 200-800x speedup over the best known meet-in-the-middle attack on AES-128 cut to 7 of 10 rounds. Anthropic says neither result affects production systems. Each took about $100,000 in API cost. Papers, demo code, and a benchmark (CryptanalysisBench, arXiv 2607.18538) accompany the post. Outsiders have not independently confirmed the results in this source, so the label is `vendor-claim`. Anthropic says it consulted academics on validity.

## Key points

- HAWK attack: about 60 hours, a multi-agent harness, a nontrivial automorphism in HAWK's lattice. It is specific to HAWK.
- AES attack: found by an autonomous scaffold over about a week. About one billion output tokens. The "Möbius Bridge" fingerprint removes a factor of 256 in work.
- Claude first said AES could not be improved. One human nudge changed its harness. Later it needed three prompts to stay on target.
- Validation cost far more human time than discovery: nearly a month for two researchers on the AES result.
- Extra results: 13-round LEA key recovery in under an hour on a desktop; 6-round Serpent-128; small gains on Salsa20, Poseidon, SHA-1.
- Disclosure: Anthropic told HAWK's authors in June and posted to the NIST list at release time.

## Practical takeaways

- Use vetted, standardized algorithms and libraries. Do not design or tweak cryptography in your own code.
- Keep crypto agility: store the algorithm name next to each key or signature, so you can change algorithms without a rewrite.
- Do not adopt candidate or draft algorithms (such as HAWK) in production.
- Expect more AI-found bugs in crypto libraries. Keep the crypto libraries you use on a fast update path.

## Entities

[[anthropic]], [[nist]]

## Concepts

[[ai-vulnerability-discovery]], [[verified-cryptography]], [[coordinated-vulnerability-disclosure]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- HAWK-256 key-recovery cost: 2^64 to 2^38 (Anthropic's figures).
- AES-128, 7 rounds: 200-800x faster than the prior best attack; the full 10-round cipher is not broken.
- The post says the cost to a real attacker of the AES attack would be in the hundreds of millions of dollars.

## Connections

Extends the library-bug results in [[anthropic-measuring-llms-ability-develop-exploits]] from implementations to algorithm design. Related benchmark and model: [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]].
