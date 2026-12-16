# The 'vibe coding spectrum' approach to AI-assisted software development — UK NCSC (raw capture)

> Source: https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development
> Publisher: UK National Cyber Security Centre (NCSC), blog by Toby W, Principal Security Architect · Date: 2026-06-18
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

## Main message

- Tagline: different code needs different levels of oversight, so tune your use of vibe coding to the risk.
- Vibe coding means giving an AI agent a high-level prompt and letting it build an application with large autonomy: prompt, code, review output, repeat.
- Risk: models learn from existing code, some of it insecure. With minimal oversight, AI may write vulnerable code. The post links an arXiv paper (2510.26103) and an IOActive report, "The Security Gap in AI-Generated Code", on a measurable security gap. A second risk: a confusing code base that is hard to maintain.
- The NCSC does not say to avoid vibe coding. Not all code is security critical.

## When full vibe coding can be fine

- Proof of concept for stakeholders, demos, internal tools with limited exposure and no sensitive data or security functions.

## The spectrum

- Left end: manual human coding with AI help, such as autocomplete you accept or ignore.
- Right end: full vibe coding. High-level, sometimes vague prompts. The AI controls architecture, code, modules, and tests. The human evaluates output and re-prompts, without editing or reviewing code deeply.
- Middle: many mixes, such as the AI writes functions while the human designs the architecture; the human writes tests and the AI implements until they pass (test-driven development); the human specifies modules and reviews results.

## Oversight, not avoidance

- AI can help write authentication logic and data pipelines. The question is how to do it safely. For higher stakes, the human must: review what the AI produces, understand the code, check for vulnerabilities, and verify behavior. Another AI agent may help with these checks.
- Also design the wider system to limit the impact of exploitation.

## Choosing a position

- Slide right (more vibe) for: prototypes where speed matters, demos, internal tools with limited exposure, no sensitive data or security functions.
- Slide left (more manual) for: authentication or authorisation logic, processing sensitive personal data, handling secrets, tokens, or credentials, anything safety critical (for example critical national infrastructure), and cases where a flaw has significant consequences.
- The NCSC worked with ETSI's Technical Committee on Securing AI on the Baseline Cyber Security Requirements for AI Models and Systems (ETSI TS 104 223). Consider them as risk moves to the right of the spectrum.

## Looking ahead

- Models improve, and trust in vibe coding may grow, so the spectrum may shift. The NCSC advises calibrating to today's reality.
