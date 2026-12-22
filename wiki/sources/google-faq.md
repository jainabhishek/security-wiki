---
title: FAQ (Jules)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google Labs
date: undated
source_url: https://jules.google/docs/faq/
source_path: raw/google-faq.md
source_id: S144
publisher: Jules docs (Google Labs)
evidence: docs
edition: Jules Public Beta (live docs, captured 2026-12-16)
tags: [jules, coding-agent, cloud-vm, shared-responsibility, google]
---

# FAQ (Jules)

> The FAQ for Jules, Google's asynchronous coding agent, with a short statement of what Google secures and what the user owns.

## Summary

Jules clones your repository into a fresh cloud virtual machine (VM) for each task. The VM has internet access. Google tells users to treat it like any shared compute surface. It also says the user is responsible for the code that runs: no secrets in the repository, no known-vulnerable dependencies, and care with third-party packages and shell commands. Google says Jules does not train on private repository content. The FAQ gives no technical detail on VM isolation or network limits, so the security claims are product statements, not tested results.

## Key points

- Each task runs in a fresh VM that clones the repo, installs dependencies, and applies changes.
- The VM has internet access. Google compares it to "public or shared compute".
- Jules reads code and non-code files, so non-code content can also carry instructions to the model.
- The user owns three duties: keep secrets out of the repo, avoid vulnerable dependencies, and be careful with third-party packages and shell commands.
- Repository access is set in GitHub under Applications, "Google Labs Jules", Configure.
- Google says Jules does not train on private repositories.
- Setup scripts cannot start long-running processes.

## Practical takeaways

- Before you connect Jules, remove secrets from the repository and its history. Scan with a secret scanner first.
- Grant Jules access only to the repositories it needs, in GitHub's application settings. Review the list on a schedule.
- Keep production credentials out of setup scripts and environment settings. The VM has internet access, so a leaked secret can leave the VM.
- Review the pull requests Jules opens as you would review code from an outside contributor, including changed non-code files.
- Ask Google for details if you need network egress limits or isolation guarantees. The FAQ does not state them.

## Entities

[[google]] · [[github]]

## Concepts

[[coding-agent-security]] · [[agent-sandboxing]] · [[secrets-management]] · [[repository-access-control]] · [[agent-identity-and-credentials]]

## Notable claims & data

- Google says Jules does not train on private repository content.
- The FAQ says Jules is in Public Beta.
- It gives no numbers on isolation, network policy, or logging.

## Connections

- Compare with the cloud agent network controls in [[openai-codex-cloud-internet-access]] and the firewall in [[github-s-agentic-security-principles-make-ai]].
