# Expanding Transparency: Google & Alphabet VRP Disclosure Policy Update — Google (raw capture)

> Source: https://blog.google/security/expanding-transparency-google-alphabet-vrp-disclosure-policy-update/
> Publisher: Google (Security blog) · Date: 2026-11-19
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

Authors: Sam Erb (Senior Security Engineer, Product Security) and Ashima Sharma (Senior Product Manager).

## Why Google changes the policy

- Google reports 15 times as many duplicate reports as in 2023. The average report text is 3 times longer, because AI agents now both find vulnerabilities and write the reports.
- Google wants to help researchers and agents become better bug hunters.

## Recap of the existing policy

- Google pledges to answer promptly and fix reported vulnerabilities in a sensible time. In return it asks for reasonable advance notice before public disclosure. The program has always allowed coordinated disclosure.
- The Chrome VRP and ChromeOS VRP already publish all reported security vulnerabilities after an appropriate time.

## The change: automatic disclosure

Reports to the Google & Alphabet VRP are disclosed automatically at bughunters.google.com/report/reports when all of these hold:

- The report is submitted on or after 2026-12-01.
- The reward is USD 10,000 or more.
- At least 30 days have passed since the fix, and at least 7 days since the reward was issued and the researcher was told.
- The report is not part of a special event or grant that may feature unreleased products or features.

## Privacy options

- Researchers can disclose anonymously and can propose edits to their report before release, in addition to Google's own privacy edits. They can remove identifiers, cookies, and other sensitive content.

## What comes next

- Google says this is the first of a series of changes for an AI-assisted VRP: rule updates, more tooling, more mirroring to GitHub (github.com/google/bughunters).
- Disclosed reports start in early 2027. Google hopes other bug bounty programs adopt a similar disclosure policy for all rewarded reports.
