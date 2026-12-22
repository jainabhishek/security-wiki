# Patch Me If You Can: AI Codemods for Secure-by-Default Android Apps — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2026/03/13/android/ai-codemods-secure-by-default-android-apps-meta-tech-podcast/
> Publisher: Engineering at Meta (author Pascal Hartig; guests Alex and Tanu from Meta's Product Security team) · Date: 2026-03-13
> Pages read: the post above only. The post is a show note for a Meta Tech Podcast episode. The audio was not heard. The linked written post is captured as S023.
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## What the post says

- In a codebase with millions of lines and thousands of engineers, even a simple API update is a very large task. Security changes are harder, because one vulnerability class can repeat across hundreds of call sites in many apps.
- Meta's Product Security team uses a two-part strategy:
  1. Build secure-by-default frameworks that wrap potentially unsafe Android OS APIs, so the secure path is the easiest path.
  2. Use generative AI to migrate existing code to those frameworks at scale.
- Meta reports the result as a system that can propose, validate, and submit security patches across millions of lines with little friction for the owning engineers.
- The episode of the Meta Tech Podcast has host Pascal Hartig talk with Alex and Tanu about the challenges and lessons of making Meta's mobile frameworks more secure at scale.
- The post links to the 2025-12-15 written post "How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks".
- The post has no numbers, no method, and no results table.
