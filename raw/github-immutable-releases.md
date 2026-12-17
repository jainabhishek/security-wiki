# Immutable releases — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases
> Publisher: GitHub Docs · Date: living page (read 2026-12-16)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). Only this concepts page was read; the how-to pages ("Preventing changes to your releases", "Verifying the integrity of a release") were not fetched.

## Definition

An immutable release is a release whose assets and Git tag cannot change after publication. GitHub says this blocks attackers from injecting vulnerabilities or malware into current project releases, and from changing assets and tags in ways that break developer workflows.

## What is protected

- Git tags cannot be moved. After publishing, the tag is locked to one commit and cannot be deleted while the release exists. If you delete the immutable release, you can delete the tag, but you cannot reuse the tag name.
- Release assets (binaries, archives) cannot be modified or deleted.
- Not locked: the title, the release notes, and the pre-release or latest flags.
- Creating an immutable release automatically makes a release attestation: a verifiable record that holds the release tag, commit SHA, and release assets. Consumers use it to check that what they use matches the published release.
- Protection against repository resurrection: if you delete a repository and make a new one with the same name, you cannot reuse tags of immutable releases from the old repository.
- The release page shows "Immutable" under the title.

## Best practice for publishing

1. Create the release as a draft.
2. Attach all assets to the draft.
3. Publish the draft. This puts all assets in place before the release becomes immutable.

Enable immutability for a repository or organization through the settings described on a separate page.
