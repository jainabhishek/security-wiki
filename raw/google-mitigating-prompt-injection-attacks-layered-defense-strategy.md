# Mitigating prompt injection attacks with a layered defense strategy — Google (raw capture)

> Source: https://blog.google/security/mitigating-prompt-injection-attacks/
> Publisher: Google (GenAI Security Team) · Date: 2025-06-13
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; the manifest listed WebFetch; condensed paraphrase).

## Intro

- Indirect prompt injection: hidden instructions in external data (emails, documents, calendar invites) that tell the AI to exfiltrate data or take rogue actions.
- Google describes a defense-in-depth program: evaluation, threat analysis, AI security best practices, AI red-teaming, adversarial training, model hardening.

## A layered security approach

- Layers cover each stage of the prompt lifecycle: Gemini 2.5 model hardening, purpose-built ML models that detect malicious instructions, and system-level safeguards. Goal: raise attacker cost and force more detectable methods.
- Adversarial training "significantly enhanced" defenses in Gemini 2.5 models (technical details in the Google DeepMind white paper "Lessons from Defending Gemini Against Indirect Prompt Injections").
- Five added defenses built into Gemini (Workspace and the Gemini app):
  1. Prompt injection content classifiers. Built from a catalog gathered through Google's AI Vulnerability Reward Program (VRP). They filter malicious instructions in emails and files so Gemini uses only safe content. Gmail already blocks more than 99.9 percent of spam, phishing, and malware (Google's figure).
  2. Security thought reinforcement. Targeted security instructions around the prompt content remind the model to do the user's task and ignore adversarial instructions.
  3. Markdown sanitization and suspicious URL redaction. The sanitizer does not render external image URLs, which Google says makes the "EchoLeak" zero-click image exfiltration (CVE-2025-32711) not applicable to Gemini. Suspicious URL detection uses Google Safe Browsing; unsafe links are replaced with the text "suspicious link removed".
  4. User confirmation framework. Contextual human-in-the-loop prompts for risky actions, such as deleting a calendar event.
  5. End-user security mitigation notifications. When a defense triggers, the user sees a banner with a "Learn more" link to a Help Center article.

## Moving forward

- Testing: manual and automated red teams, generative AI security BugSWAT events, the Secure AI Framework (SAIF), the Google AI VRP, and the Coalition for Secure AI (CoSAI).
- Google plans more resilient Gemini models and more built-in defenses "later this year" (2025).
- Resources named: GTIG talk and blog on adversarial misuse of generative AI, "Google's Approach for Secure AI Agents" white paper (SAIF team), "Advancing Gemini's security safeguards" (DeepMind).
