# Introducing AlphaProof Code: a breakthrough in verifying complex software at depth — Google DeepMind (raw capture)

> Source: https://deepmind.google/blog/introducing-alphaproof-code/
> Publisher: Google DeepMind (blog; authors Pushmeet Kohli and Swarat Chaudhuri) · Date: 2026-11-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 7,379 characters; whole page). The manifest listed WebFetch; this capture used `fetch_text.py` instead. Condensed paraphrase.

## Announcement

- DeepMind researchers guided AI agents to prove key security properties of the code of the Signal protocol (used in Signal and Google Messages). Tool: AlphaProof Code, an agentic framework.
- DeepMind claims this is the first time AI formally verified a widely deployed cryptographic protocol at this depth, and the first time the implementation of such a protocol was verified by any method.

## How it works

- AlphaProof Code is a multi-LLM agent framework. Human experts work with AI to decide what to prove; a group of agents does the proofs.
- Step 1: researchers and a mix of models turn Signal's security goals into formal specifications. Human experts review every specification.
- Step 2: agents powered by Gemini Carbon wrote the proofs: over six million lines of Lean.
- Step 3: agents audited the proofs and flagged about one percent of the codebase for human review. Lean checks the rest.
- The proofs cover the compiled code, not only the design. Example property: messages stay protected before and after a device is briefly compromised.
- DeepMind says the process took four weeks, a task that "historically takes expert teams years".
- Bug check: DeepMind put two real, previously fixed bugs back into an isolated copy of Signal's code. For both, the system produced a machine-checked proof that the buggy version is insecure.
- Quote from Ehren Kret, Signal CTO: AI agents that translate live code into valid Lean theorems are a great step; the core protocol's proof raises confidence.

## Next steps

- DeepMind says the result lays groundwork for other systems (medical device firmware, power grid software). It points to pairing with CodeMender.
- It open-sources the verification artifacts at `google-deepmind.github.io/code-verification`.
- Credits: Swarat Chaudhuri, Andrew Ferraiuolo, Anton Kovsharov, Tej Chajed, Sam Schlesinger, Karn Seth, Jonathan Katz, Charles Sutton, Pushmeet Kohli. Thanks to Signal's Rolfe Schmidt, Michael Rosenberg, and Ehren Kret for feedback on the methodology.

The post does not state the proved properties' limits (those are in the technical paper), the Lean version, or the assumptions.
