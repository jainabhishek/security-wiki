# Google Workspace's continuous approach to mitigating indirect prompt injections — Google (Security blog) (raw capture)

> Source: https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections/
> Publisher: Google (Security blog) · Date: 2026-04-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

Author: Adam Gavish, Google GenAI Security Team. This post follows an earlier Google post, "Mitigating prompt injection attacks with a layered defense strategy" (June 2025). The earlier post covers the layers. This post covers how Google keeps improving them.

## Introduction (no heading)

- Indirect prompt injection (IPI): an attacker plants instructions in data or tools that an LLM uses while it answers a user. The user does not have to type anything.
- Google says IPI is not a problem you "solve" and finish. LLMs gain agentic features and meet more content types, so attacks keep changing.
- Google's response is continuous: find new attacks, expand them into test data, refine each defense layer, and measure the result.

## New attack discovery

Google lists five sources of new attacks.

- Human red-teaming: specialist teams run adversarial simulations based on realistic user profiles and work with product teams on fixes.
- Automated red-teaming: machine-learning-driven frameworks generate and iterate attack payloads at scale to map attack paths.
- Google AI Vulnerability Rewards Program (VRP): external researchers report IPI attacks and get rewards. Google also hosts live hacking events where invited researchers test pre-release features.
- Publicly disclosed AI attacks: Google tracks open-source intelligence (social media, press, blogs), then reproduces and catalogs each attack to check that its products are not affected.
- Vulnerability catalog: the Trust, Security, and Safety teams reproduce each new issue, check duplicates, map it to an attack technique and impact category, and assign owners.

## Synthetic data generation

- Google uses a tool named Simula (linked to an OpenReview paper) to expand each cataloged attack into variants.
- The variants become training and validation data for defense models.
- Google reports that this workflow raised synthetic data generation by 75%. It also feeds the data set that measures defense effectiveness.

## Ongoing defense refinement

Each defense type is updated in a different way: config changes, prompt engineering, or ML model retraining.

- Deterministic defenses: user confirmation, URL sanitization, and tool chaining policies. A central Policy Engine holds the config for baseline tool calls, URL sanitization, and tool chaining. Google uses config-only "point fixes" such as regex takedowns for urgent threats. This is faster than a model refresh.
- ML-based defenses: retrained on the synthetic data. Google splits the data into separate training and validation sets so it can test on held-out examples. It says this supports a path to fully automated model refresh.
- LLM-based defenses: prompt engineering with refined system instructions, tuned against agreed defense-effectiveness metrics.
- Gemini model hardening: use synthetic datasets and new attack patterns to train Gemini to ignore harmful instructions inside data while it follows the user's request. Google reports that attack success fell and routine performance did not suffer. The post gives no numbers.

## Defense effectiveness

- Google simulates attacks against many Workspace features (for example Gmail and Docs) with a standard set of assets.
- It runs the end-to-end test with and without a given defense on, to get "before and after" numbers for each change.

## Moving forward

- Google calls IPI a hard problem that needs defense in depth and continuous mitigation. It combines security research, automated pipelines, and ML/LLM-based models.
