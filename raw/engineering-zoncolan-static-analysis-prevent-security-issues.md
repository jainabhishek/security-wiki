# Zoncolan: How Facebook uses static analysis to detect and prevent security issues — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2019/08/15/security/zoncolan/
> Publisher: Engineering at Meta (authors Francesco Logozzo, Manuel Fahndrich, Ibrahim Mosaad, Pieter Hooimeijer) · Date: 2019-08-15 (manifest notes an update on 2025-01-28)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The post's embedded video was not watched.

## Purpose and scale

- Zoncolan is Facebook's static analysis tool for security. It cannot find every issue. It finds classes of issue that suit static analysis, and it scales.
- It analyzes the whole codebase in under 30 minutes from a cold start. Manual work on the same codebase could take months or years. Meta says it has prevented thousands of potential security issues.
- The codebase it targets is Hack (the `<?hh` language, run on HHVM).

## How it works

- Rules let engineers write one pattern and find similar code. Three benefits: security engineers confirm findings quickly; a codified rule stops the same issue returning (Zoncolan runs on thousands of code changes per day before they ship); rules document issue classes, teach engineers, and can motivate better libraries and frameworks that remove a whole class.
- Origin: security engineers and static analysis experts first reviewed past vulnerability reports, root causes, and fixes, including bug bounty (Whitehat) reports. Based on hundreds of reports, they chose which classes suit static analysis.
- Technique: abstract interpretation. It builds a control-flow graph and a call graph, and a summary of each function. It does not run code. It records only properties relevant to dangerous information flows. It follows all control paths: at a branch it analyzes both sides and merges the results. This differs from testing, where one test follows one path.
- Rules are mostly a source (where data comes from) and a sink (where it must not reach). Zoncolan tracks flow from source to sink through any path of any length. A warning includes a full trace.
- Rule lifecycle: when a new issue class appears, engineers weigh static analysis against other detection (fuzzing, an authorization-rule detector called Invariant Detector). For a new rule, a security engineer checks the first results and gives guidance on false positives. A precise rule is promoted to the main list, which runs on every code change.

## Worked example

- A Whitehat report showed a CSRF-protection bypass: an attacker changed a form's `action` to another valid endpoint. Root cause: code built a URL with string concatenation (`"https://facebook.com/groups/add_member/" . $username`) so `username` such as `../../users/delete_user/` caused path traversal in the form action. The fix is to use the company's URI builder abstraction.
- Manual tracing of source (`$this->getRequest('username')`) to sink (`fb-form::action`) is easy in a small sample and hard across a large codebase. Zoncolan propagates sinks up to function inputs and sources to variables, then raises an alarm for the flow. Manual inspection or grep would take weeks.

## Results reported

- In 2018, Zoncolan helped find and triage over 1,100 security issues rated "significant" or higher (needing immediate action).
- Where they went: 46% flagged directly to code authors without a security engineer (usually before landing); 33% triaged by the security on-call before landing; 21% reported outside on-call, usually after landing, when an engineer writes a new rule to run on the full codebase.
- Meta credits high signal-to-noise ratio, speed, extensibility, and low false negatives, by targeting suitable classes. It complements bug bounty, security reviews, and design reviews. It lets security engineers write rules that remove classes, not trace single bugs.
- Plans: more languages (Pyre type checker for Python as an open source example) and open source tooling built on Zoncolan's core.
