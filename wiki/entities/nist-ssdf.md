---
title: NIST Secure Software Development Framework (SSDF)
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [nist, ssdf, sp-800-218, standard, sdlc]
---

# NIST Secure Software Development Framework (SSDF)

> The NIST set of secure development practices, published as SP 800-218, with an AI profile in SP 800-218A.

## Overview

The SSDF lists high-level practices in four groups: Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW), and Respond to Vulnerabilities (RV). It states outcomes and does not say how to meet them ([[nist-sp-800-218-rev-1-ssdf-version]]). Other documents reuse it: the CISA attestation form, the UK code of practice, and NIST SP 800-204D map their items to SSDF tasks ([[cisa-secure-software-development-attestation-form]], [[gov-software-security-code-practice]], [[nist-sp-800-204d-strategies-integration-software-supply]]). Evidence label: `standard`.

## Key facts

- Current final edition: SP 800-218 v1.1, published 2022-02-03 ([[nist-secure-software-development-framework]]).
- Next edition: SP 800-218 Rev. 1 (SSDF v1.2) is an initial public draft, released 2025-12-17. Comments closed 2026-01-30. The NIST project page still lists it as a draft on its 2026-10-06 update, so cite v1.1 as final ([[nist-sp-800-218-rev-1-ssdf-version]], [[nist-secure-software-development-framework]]).
- The v1.2 draft adds PO.6 (continuous improvement) and PS.4 (robust updates). It answers Executive Order 14306 and drops the reference to EO 14028 ([[nist-sp-800-218-rev-1-ssdf-version]]).
- The draft adds PW.5.1 Example 11, which names formal methods and provers "where appropriate". It does not require them ([[nist-sp-800-218-rev-1-ssdf-version]]).
- SP 800-218A (final, 2024-07-26) is a community profile for generative AI and dual-use foundation models. It adds practice PW.3 on training data integrity. It profiles v1.1, covers model development only, and does not cover deployment ([[nist-sp-800-218a-secure-software-development-practices]]).
- NISTIR 8397 (2021) sets a minimum developer verification floor and points to the SSDF for the full lifecycle ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- The CISA attestation form (version 1.0, revised 2024-05-14) lists four practice groups derived from the SSDF. Its landing page now cites OMB M-26-05, under which agencies "may choose" to use it ([[cisa-secure-software-development-attestation-form]]).

## Relationships

- Publisher: [[nist]]. Used by [[cisa]] for the attestation form ([[cisa-secure-software-development-attestation-form]]).
- Implements the practices that [[secure-development-lifecycle]] describes.
- Supports [[software-supply-chain-security]] and [[vulnerability-management]] through its PW and RV groups ([[nist-secure-software-development-framework]]).
- The AI profile touches [[llm-application-security]] and [[owasp-llm-top-10]] ([[nist-sp-800-218a-secure-software-development-practices]]).
- The v1.2 draft table maps tasks to [[owasp-asvs]] chapters ([[nist-sp-800-218-rev-1-ssdf-version]]).

## Appears in

- [[nist-secure-software-development-framework]]
- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[nist-sp-800-218a-secure-software-development-practices]]
- [[cisa-secure-software-development-attestation-form]]
- [[gov-software-security-code-practice]]
- [[nist-sp-800-204d-strategies-integration-software-supply]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[cncf-software-supply-chain-security-best-practices-v2]]

## Contradictions / open questions

- The attestation form PDF still describes the OMB M-22-18 requirement. Its landing page says use is optional under M-26-05 ([[cisa-secure-software-development-attestation-form]]).
- SP 800-218A cites EO 14110 as its legal basis. The wiki has not checked whether that order is still in force ([[nist-sp-800-218a-secure-software-development-practices]]).
