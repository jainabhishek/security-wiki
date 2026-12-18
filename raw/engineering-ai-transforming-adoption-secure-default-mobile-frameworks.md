# How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2025/12/15/android/how-ai-transforming-secure-by-default-mobile-frameworks-adoption/
> Publisher: Engineering at Meta (authors Tanu Jain, Alex Kube, Timotej Kapus) · Date: 2025-12-15
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Summary bullets from the post

- Meta's secure-by-default frameworks wrap unsafe OS and third-party functions. Security is the default and developer speed stays.
- The frameworks mirror existing APIs, use public and stable interfaces, and reduce friction to raise adoption.
- Generative AI and automation speed up adoption across the large codebase.

## Design of secure-by-default frameworks

- Competing concerns: discoverability, usability, maintainability, performance, security benefit. If the balance is wrong, developers avoid the framework and the protection is lost.
- Example given: a framework that adds three new concepts and five extra pieces of data per call site invites workarounds. A trivially easy framework that uses noticeable CPU and RAM also invites workarounds.
- These lessons come from 10+ years and about 15 secure-by-default frameworks for Android and iOS.
- Three principles:
  1. The secure API should resemble the existing API. This lowers the learning load, keeps the framework change small, and makes automated conversion easier.
  2. Build only on public and stable APIs. Private APIs lead to repeated fire drills or dead-end frameworks.
  3. Cover the largest number of app users, not the largest number of security use cases. One framework should not cover every issue. Small libraries are faster to build, deploy, maintain, and explain.

## Example: SecureLinkLauncher (SLL)

- SLL prevents data leaks through Android intents (intent hijacking). It targets intent senders.
- It wraps `startActivity()` and `startActivityForResult()`. Developers call, for example, `SecureLinkLauncher.launchInternalActivity(intent, context)` instead of `context.startActivity(intent)`. SLL checks scope, then calls the Android API.
- Sketch of the check: if the target activity is not internal (same package), throw `SecurityException("Target activity is not internal")`; otherwise delegate to `startActivity`.
- The common leak: an intent with no target package can be received by any app with a matching `<intent-filter>`, including a malicious one. Example: `new Intent(FBLinks.PREFIX + "profile")` with `SECRET_INFO` set as an extra. `SecureLinkLauncher.launchFamilyActivity(intent, context)` makes sure the intent goes only to Meta family apps.
- Scopes (finer than internal and external because Meta ships many apps): Family scope (only between Meta-owned apps); Same-key scope (only Meta apps signed with the same key); Internal scope (within the app); Third-party scope (to third-party apps, and blocks handling by Meta's own apps).

## Using generative AI to deploy frameworks

- Hard part: choosing the correct scope. The needed information is not at the call site. A deterministic data-flow analysis would be large and would trade precision against scale.
- Meta's approach: AI reads nearby code, names, and comments to guess the scope. The guess does not need to be perfect. It must be good enough for owners to accept patches with one click.
- This work complements AutoPatchBench, a benchmark for AI patch generators.
- Workflow built on Llama:
  - Prompt creation: start from a call site (file path and line). Copy 10 to 20 lines before and after into a prompt template. The template resembles an onboarding guide for human engineers.
  - Model: `llama4-maverick-17b-128e-instruct`. It returns the migrated snippet and, optionally, "actions" such as adding an import, to reach outside the snippet for small deterministic changes.
  - Validation, run with and without the AI change, reporting only the difference: lints (confirm the lint issue is fixed and none are new); compile and run tests covering the targeted file (early feedback, not a full bug check, CI covers that); formatting (not fed back to the AI).
  - On any error, the error messages and the "fixed" snippet go back into the prompt. The loop runs five times and then gives up. If validation passes, the system submits a patch for human review.
- Meta admits remaining accuracy problems, such as the AI choosing the wrong scope or wrong syntax. The feedback loop clears easy problems without a human.
- Meta says similar projects now run on other codebases and languages, including C and C++, with different models and validation. It expects the trend to grow in 2026.
