# FAQ — Jules (Google Labs) (raw capture)

> Source: https://jules.google/docs/faq/
> Publisher: Jules docs (Google Labs) · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read) (condensed).

## What Jules is

- Jules is a software coding agent that fixes bugs, adds documentation, updates apps, and implements features. It integrates with GitHub and works autonomously: submit a task, leave, return later. Status on the page: Public Beta. A plan exists that costs nothing.

## How it works

- Each task runs in a fresh virtual machine (VM). Jules clones the repository, installs dependencies, and makes changes from the prompt. You can supply setup scripts.
- Long-running processes (dev servers, watch scripts) are not supported in setup scripts. Use discrete install and test commands.
- Best-supported languages: JavaScript/TypeScript, Python, Go, Java, Rust. Support depends on what the VM has installed.
- On failure, Jules retries automatically, then marks the task failed and notifies the user. Common causes: broken setup scripts or vague prompts.

## Security statement

- Code runs in a "secure, cloud-based" VM with internet access. Google says to treat it like any public or shared compute surface and to review carefully anything you are unsure about, including non-code components. Jules is an LLM system that works on code and non-code files.
- Google says the user is responsible for the code they run:
  - Do not commit secrets (API keys, tokens, credentials) to the repository, especially when pulling code into Jules from a Git provider.
  - Avoid known vulnerabilities in dependencies and scripts. The page links GitHub's quickstart for securing a repository.
  - Be careful with third-party packages and shell commands.

## Access and privacy

- Change which repositories Jules can reach in GitHub settings: profile, Settings, Applications, "Google Labs Jules", Configure, then adjust repository access. Refresh Jules afterward.
- Google says Jules does not train on private repository content.
