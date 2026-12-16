# NIST SP 800-218 Rev. 1 (initial public draft): SSDF Version 1.2 — NIST (raw capture)

> Source: https://csrc.nist.gov/pubs/sp/800/218/r1/ipd (PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218r1.ipd.pdf)
> Publisher: NIST (CSRC) · Date: 2025-12-17 (initial public draft; comments closed 2026-01-30)
> Captured: 2026-12-16 via `tools/fetch_text.py` (CSRC page plus the 57-page PDF through `tools/pdftext.swift`; condensed). Read in full: front matter, Executive Summary, Introduction, section 2 intro, the new practices PO.6 and PS.4, the examples added in v1.2, and the change log (Appendix B). The long table was skimmed, not read line by line.

Authors: Harold Booth, Michael Ogata, Karen Kent, Murugiah Souppaya, Donna Dodson. Status on 2026-12-16: still a draft. The CSRC page lists the document history as "12/17/25: SP 800-218 Rev. 1 (Draft)" only. The manifest records that the NIST SSDF publications page (updated 2026-10-06) still lists Rev. 1 as a draft.

## Why this revision exists

- It responds to Executive Order 14306, which calls for updating practices, procedures, controls, and implementation examples for secure and reliable software development and delivery.
- The draft asks reviewers: are more examples needed, are other changes needed, and are the tasks, examples, and references for the two new practices (PO.6 and PS.4) right.

## Executive Summary and Introduction (key statements)

- The SSDF is a core set of high-level secure software development practices. It does not say how to implement each practice. It focuses on outcomes. It applies to any sector, size, technology, or language.
- Four goals: prepare people, processes, and technology; protect all components of the software from tampering and unauthorized access; produce well-secured software with minimal vulnerabilities in releases; find residual vulnerabilities and respond, so that similar ones do not recur.
- Vulnerabilities include coding bugs, weak security configuration settings, incorrect trust assumptions, and outdated risk analysis.
- "Shifting left": the earlier in the SDLC you address security, the lower the cost.
- The document says it does not introduce new practices or terms. It builds on established standards.
- Use a risk-based approach. Practices are not prioritized. Stated frequencies are notional. The intent is not a checklist.
- For SaaS, PaaS, and similar models, the tenant should agree with the provider on who does each practice and how the provider attests to it.

## Structure (section 2, Table 1)

Four groups of practices:

1. Prepare the Organization (PO).
2. Protect the Software (PS).
3. Produce Well-Secured Software (PW).
4. Respond to Vulnerabilities (RV).

Each practice has Tasks, Notional Implementation Examples, and References (mappings to BSIMM, OWASP ASVS, OWASP SAMM, SP 800-53, SP 800-161, SP 800-181, the NIST CSF, and others).

Task IDs in the v1.2 table (selected): PO.1.1 to PO.1.3, PO.2.1 to PO.2.3, PO.3.1 to PO.3.3, PO.4.1 to PO.4.2, PO.5.1 to PO.5.2, PO.6.1 to PO.6.3 (new), PS.1.1, PS.2.1, PS.3.1 to PS.3.2, PS.4.1 to PS.4.4 (new), PW.1.1 to PW.1.3, PW.2.1, PW.4.1, PW.4.2, PW.4.4, PW.5.1, PW.6.1 to PW.6.2, PW.7.1 to PW.7.2, PW.8.1 to PW.8.2, PW.9.1 to PW.9.2, RV.1.1 to RV.1.3, RV.2.1 to RV.2.2, RV.3.1 to RV.3.4. Retired IDs stay in the table as "Moved to ..." (PW.3.1, PW.3.2, PW.4.3, PW.4.5, PW.5.2).

## New practice PO.6: Define and Implement a Continuous Process Improvement Plan

Goal: improve security processes across all SSDF practices throughout the SDLC.

- PO.6.1 Update and improve development environments in response to new threats and new tools. Examples: add or update scanners that check supplier artifacts for malicious content (for example after an incident); improve logging and audit in development environments so teams can rebuild security-related actions quickly; adopt zero-trust capabilities as they appear.
- PO.6.2 Find new processes, tools, and techniques that avoid software errors (links to PW.7, RV.3.3). Examples: use new languages or language features that remove vulnerability classes; adopt tools that widen test coverage after known vulnerabilities; improve software logging with customers and logging vendors.
- PO.6.3 Improve vulnerability response and review earlier decisions (links to RV.2.2). Example: periodically review decisions, for example a decision to give no update and use another mitigation.

## New practice PS.4: Ensure Software Updates Are Robust and Reliable

- PS.4.1 Test releases thoroughly (in configurations that match customer installs; consider an early-access program).
- PS.4.2 Use tiered update and release strategies: canaries, staged rollout, test deployments. Examples: let customers mark which systems get early updates; staged or segmented rollouts with built-in waits for feedback.
- PS.4.3 Include rollback mechanisms. Examples: failed updates revert to the last known good configuration; customers can roll back; block unauthorized rollback to a vulnerable version.
- PS.4.4 Keep the update engine and delivery infrastructure robust. Examples: fault-tolerant update engine that retries; delivery infrastructure that degrades gracefully or refuses new downloads until current requests finish.

## Examples added or changed in v1.2 (from Appendix B and the table)

- PW.1.1 Example 5: consider sharing the risk and threat models used in development with customers, under controlled disclosure.
- PW.1.3 Examples 4 and 5 added.
- PW.4.4 (verify third-party components) Examples: check known unremediated vulnerabilities; automate detection in the toolchain; confirm each component is maintained and not end-of-life; plan for unmaintained components; confirm integrity through digital signatures; regularly review third-party libraries for ownership changes and assess the impact (Example 8, new).
- PW.5.1 (follow secure coding practices) Example 10 (new): when designing interfaces that accept input, use well-structured formats that are easy to validate and sanitize. Example 11 (new): where appropriate, use formal methods and provers to check code correctness, with attention to high-risk code and a balance of cost and risk. Other examples: validate inputs and encode outputs; avoid unsafe functions; handle errors; log; developer self-review that complements review by others.
- PW.8.2, PW.9.1, RV.1.2, RV.2.2 also got new or reworded examples. References to SP 800-53 and SP 800-161 were updated. The reference to EO 14028 was removed. The old Appendix A "The SSDF and Executive Order 14028" was removed.

## Change log (Appendix B) summary

- Version 1.2 (draft, December 2025): added PO.6 and PS.4; updated wording for RV.1.2 and RV.3.3; example changes listed above.
- Version 1.1 (February 2022): deleted PW.4.5 (merged into PW.4.4); added many examples; added EO14028, NISTLABEL, SP800161, SP800216 references; added definitions of "provenance", "artifact", "evidence".
- Draft of September 2021: added PO.5; deleted PW.3 (merged into PW.4); added PO.1.2, PO.5.1, PO.5.2, PS.3.2, PW.1.2; converted from white paper to SP 800-series.
