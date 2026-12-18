# How Microsoft defends against indirect prompt injection attacks — MSRC (raw capture)

> Source: https://www.microsoft.com/en-us/msrc/blog/2025/07/how-microsoft-defends-against-indirect-prompt-injection-attacks
> Publisher: Microsoft Security Response Center (MSRC), by Andrew Paverd · Date: 2025-07-29
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the manifest expected a 403 but the fetch worked; full text read; condensed paraphrase).

## Summary section

- Indirect prompt injection (IPI): an attacker supplies data in content that an LLM processes, and the LLM treats it as instructions. Impacts range from data exfiltration to actions under the user's credentials.
- Microsoft's defense in depth: (a) prevention (hardened system prompts, Spotlighting), (b) detection (Microsoft Prompt Shields, integrated with Defender for Cloud), (c) impact mitigation (data governance, user consent, deterministic blocking of known exfiltration methods), (d) research on new design patterns.

## What IPI is

- The attacker influences the model by injecting text, in the interaction between a victim and the LLM. Sources: web pages, emails, shared documents, tool results, and other modalities (image, audio, video). Even a plain ASCII `.txt` file can carry it.
- Hiding methods: white text on a white background, non-printing Unicode.
- IPI is one of the most widely used techniques in AI vulnerability reports to Microsoft. It is the top entry in OWASP Top 10 for LLM Applications 2025.

## Security impacts

- Data exfiltration, by: HTML or markdown images whose URL carries the data; clickable links; tool calls (for example writing to a public GitHub repository); covert channels (a single bit leaked by calling a tool or not).
- Unintended actions: phishing links sent from the user's own account (pass spoofing checks); remote command execution with the user's privileges.
- Not every IPI is a vulnerability. Microsoft's AI bug bar counts it when there is a security impact.

## Defense approach

- Probabilistic defense lowers the odds of an attack but may not stop each one. Deterministic defense guarantees a particular attack cannot succeed, even with probabilistic parts. Deterministic is preferred; deterministic detection of IPI is still an open research problem.
- Preventing injection: system prompts built to limit injection (Microsoft publishes guidelines and templates for safe system messages). Spotlighting (arXiv 2403.14720) has three modes: delimiting (randomized delimiter around untrusted text), datamarking (a special token between every word), and encoding (base64 or ROT13 of the untrusted text). Each mode trades ease, effectiveness, and task impact.
- Detecting injection: Prompt Shields, a classifier trained on known techniques in many languages, offered as an API in Azure AI Content Safety. The app must block or otherwise act on a detection. Alerts show in the Defender XDR portal.
- Preventing impact (Microsoft's main stance: do not rely on blocking every injection). Analogy: exploit mitigations like stack canaries, ASLR, CFG, DEP.
  - Data governance: IPI relies on the app holding the user's access, so fine-grained permissions apply. Example: Microsoft 365 Copilot with sensitivity labels, Microsoft Purview, and DLP policies that stop summarizing labeled files.
  - Deterministic blocking of impact: after Johann Rehberger reported markdown-image exfiltration, Microsoft blocked the technique and then related ones, such as certain untrusted links.
  - Human in the loop: the user must approve actions. Example: Copilot in Outlook drafts text, and the user sends it.
- Foundational research listed: TaskTracker (detects drift from model activations); LLMail-Inject adaptive challenge (800+ participants, dataset of 370,000+ prompts, open source); Design Patterns for Securing LLM Agents (arXiv 2506.08837); FIDES information-flow control (arXiv 2505.23643).

## Conclusion

- Prompt injection is not always a vulnerability. Microsoft invests in deterministic architectural changes for the next generation of defenses.
