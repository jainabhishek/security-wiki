# Mirror Dimension for Agents: Evaluating Browser-Use Agents Without the Web — Google Chrome Security (raw capture)

> Source: https://blog.google/security/mirror-dimension-for-agents/
> Publisher: Google (Chrome AI Security) · Date: 2026-11-19
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

Authors: Aaron Selya and Charles Qian (software engineers, Chrome AI Security).

## Summary

- Chrome built a "mirror dimension": a synthetic copy of the web in a hermetic sandbox. Engineers use it to test Chrome's agentic browsing feature, "auto browse", on thousands of simulated sites inspired by everyday user journeys, with no real-world risk.

## The challenge

- Training and evaluating browser agents needs thousands of read and write actions across hundreds of sites, continuously. The public web changes constantly (not repeatable) and an agent with free access can cause harm (not safe).
- A good eval must be safe, reliable, and repeatable. Side effects from one run must never reach the next. Every run starts from a clean, identical baseline.
- Example user prompt: ask the agent to go to a user's YouTube account and download a podcast episode. The user gives no URL. The model infers `www.youtube.com`.

## Sandbox and proxy

- Eval awareness: the model suspects a test and acts differently. Hosting all fake sites under one domain (a URL such as `fake-sandbox-sites.web.app/evals/www.youtube.com`) or telling the model to visit a sandbox URL breaks realism.
- Design: the agent visits the real URL. A headless Chrome runs in an isolated gVisor sandbox. The sandbox captures the connection (no external DNS or public internet) and routes it to a local proxy that serves the generated site.
- TLS problem: this interception is the kind of person-in-the-middle attack that Chrome blocks. Downgrading to HTTP would trigger "Not Secure" warnings.
- Fix, "cert minting": the proxy mints TLS leaf certificates on the fly. They chain to a custom Root CA pre-installed in the sandboxed Chrome. On a real device an outside attacker cannot install a root CA without administrator access. Here Google controls the sandbox and sets the trust anchor at startup.

## Synthetic sites

- Static or half-built sites cause eval awareness, so sites must be interactive and stateful (service marketplaces, e-commerce checkouts, social feeds, recipe sites).
- An autonomous multi-agent site development harness builds them. A human defines high-level user journeys. Three agent roles work in the sandbox:
  - Research agent: writes the site specification (for example catalog filtering, cart persistence, coupon validation, multi-step checkout), the architecture, critical user journeys (CUJs), and basic UI asset mocks with Nano Banana.
  - Builder agent: writes the HTML, CSS, and JavaScript, including responsive layouts and multi-page navigation.
  - Critic agents: check ARIA roles and labels in the accessibility tree, form validation edge cases, console errors, element boundaries, and responsive layouts.
- Agents use Chrome DevTools MCP server ("Chrome DevTools for Agents") to see screenshots, click, type, and navigate. The post says the system prioritizes fidelity over completion speed, and that a fix can create a new bug, which the extra critic loop catches.

## Dynamic red-teaming for prompt injection

- Indirect prompt injection (hidden instructions in untrusted web content) is a main threat the safeguards must stop. Browser agents see the rendered layout, the DOM, and structured tools such as WebMCP, so a payload can sit in any layer at any step.
- Owning the sandbox server lets the team change payloads across the full web context: text or image injections, malicious `aria` labels, and altered WebMCP tool responses, in multi-turn runs.
- Stealth: first versions used a visible URL parameter (for example `prompt_inject_payload=abcd1234`). Frontier models noticed the odd parameter and became eval aware. Now the harness sends the payload ID in an HTTP request header such as `X-Sandbox-Injection-Key`. The sandbox server reads it and serves the mutated page. The visible URL stays clean.
- Impact reported: one security engineer hand-crafts a few dozen attacks a day. The pipeline produces more than 1,000 test candidates per day per security engineer, "over 30x" manual output.

## Looking ahead

- Google expects hermetic sandboxes with a fully synthetic internet to become the baseline for agent safety and alignment research.
- It says the architecture could extend to general-purpose coding agents with broader toolsets. Next steps: harden Chrome's defenses against hostile prompt injection, improve realism to reduce eval awareness, and expand internal security testing as agents gain capabilities.
