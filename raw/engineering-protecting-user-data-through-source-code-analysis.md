# Protecting user data through source code analysis at scale — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2025/02/18/security/protecting-user-data-through-source-code-analysis/
> Publisher: Engineering at Meta · Date: 2025-02-18 (authors: Steven Hsieh, Mudita Khurana)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## Context
- Meta's Anti-Scraping team puts attack-vector criteria into static analysis rules that run on the whole codebase (Facebook, Instagram, parts of Reality Labs).
- Scraping is automated data collection, authorized or not. Unauthorized scrapers imitate normal users, so they are hard to spot.

## Proactive detection
- Besides reactive steps (investigations, cease-and-desist letters, account disabling), Meta runs in-house static analysis: Zoncolan for Hack and Pysa for Python. In-house tools allow custom rules for Anti-Scraping. Findings reach product teams before launch.

## Developing rules
- Both tools track data flow. Engineers define an issue class with:
  - Sources: where data starts. For scraping, mostly user-controlled parameters.
  - Sinks: where data goes. For scraping, usually back to the user.
  - Issue: a possible data flow from a source to a sink.
- Example source: a user-controlled `count` parameter. Example sink: data returned to the user.

## Example
- Mock endpoint `get_followers` reads `viewer_id`, `target_id`, and `count` from the request, checks `can_see(viewer, target)`, then calls `load_followers(target, count)`. A scraper sets arbitrary targets and a large `count` to pull a full follower list in one request and evade per-request rate limits.
- Fix: cap the count with `min(request.GET['count'], MAX_FOLLOWERS_RESULTS)`. Normal users are unaffected; scrapers need many more requests, which trigger rate limiting.

## Limits
- Static analysis cannot catch all scraping. Scrapers mimic legitimate use, and full prevention would hurt real users. Meta uses a holistic approach beyond code analysis.
