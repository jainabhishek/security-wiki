---
title: "oss-scanner (Anthropic)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-12-16
source_url: https://github.com/anthropics/oss-scanner
source_path: raw/anthropic-oss-scanner.md
source_id: S233
publisher: Anthropic (github.com/anthropics)
evidence: docs
tags: [ai-vulnerability-discovery, open-source, disclosure, anthropic]
---

# oss-scanner (Anthropic)

> The README of Anthropic's free scanning service for critical open-source projects. It shows how a maintainer enrolls a project and what the service sends back.

## Summary

OSS Scanner is a service that Anthropic runs. A maintainer enrolls an open-source project with a pull request that adds `projects/<name>/` to the repository. The scanner builds the project in an isolated virtual machine (VM) with network access. It then moves the VM to a network with no Internet and analyzes the code. It emails each finding to the contact in `project.yaml`, with a reproducer and a proposed patch where available. Anthropic states that no human reviews the reports. Because of this, Anthropic sets no 90-day disclosure period and says it will not publish the findings. The repository holds enrollment files, templates, and check tools. It does not hold the scanner.

## Key points

- Enrollment files: `project.yaml` (required keys `repo` and `primary_contact`), a `Dockerfile`, and optional `threat_model.md`, `report_guidelines.md`, and `patch_guidelines.md`.
- The build runs with network access. The audit runs with none. The Dockerfile must fetch everything the build and tests need.
- `threat_model.md` is "strongly recommended". Anthropic says severity rules help most, for example whether post-auth SQL injection counts as high or critical.
- `output_format` sets a minimum severity per channel: email (default `low`) and GitHub private vulnerability reporting (default `none`). `pgp` encrypts email only.
- The two guideline files are at most 16 KiB. A file that tries to change more than the look of reports and patches is ignored as a whole.
- `tools/validate.py` and `tools/check <name>` let an owner test the enrollment before the pull request. `tools/check --qemu` builds inside a VM.
- Anthropic merges only enrollment pull requests.

## Practical takeaways

- If you maintain a critical open-source project, write a `threat_model.md` that states your severity rules and your out-of-scope components. Anthropic says this is the file that changes results most.
- Make the project build from a Dockerfile in a no-network setting, and run the tests inside the image. This is a good check for any scanner or agent that works offline.
- Use a security alias as `primary_contact`. The README says the addresses in `project.yaml` are public.
- Set up GitHub private vulnerability reporting and add `oss-scanner` as a trusted reporter if you want reports there.
- Plan to triage reports that no human reviewed. Anthropic gives no disclosure clock, so your team sets the fix schedule.
- Run `tools/check` only on projects you trust, because it runs the Dockerfile with network access.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[coordinated-vulnerability-disclosure]], [[secure-code-review]]

## Notable claims & data

- Anthropic states that the reports are "model-generated" with no human review, and that it sets no 90-day disclosure period (README, "How to sign up"). This differs from the usual 90-day norm. Evidence label for this page: `docs` (the page states how the service behaves; no result data).
- The repository front page shows 1,596 commits, about 2k stars, and 1.4k forks on 2026-12-16.

## Connections

- Described in more detail by [[anthropic-opt-vulnerability-finding-service-open-source-software]] and announced in [[anthropic-introducing-anthropic-cyber-mission]].
- Follows [[anthropic-project-glasswing-initial-update]] and [[anthropic-expanding-project-glasswing]]; both describe Anthropic's work with open-source maintainers on AI-found bugs.
- Same maker and workflow family as [[anthropic-defending-code-reference-harness]].
- Compare [[openai-patch-planet-daybreak-initiative-support-open-source]], OpenAI's program for open-source maintainers.
