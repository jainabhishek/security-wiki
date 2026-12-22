# Safety best practices — OpenAI API docs (raw capture)

> Source: https://developers.openai.com/api/docs/guides/safety-best-practices
> Publisher: OpenAI (API documentation) · Date: undated (live docs; read 2026-12-16)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (full page text, condensed; the page's navigation menu was ignored).

Subtitle: implement safety measures like moderation and human oversight. For safeguards that OpenAI applies itself, see Safety classifiers, cybersecurity checks, and misalignment monitoring. Apps that serve minors should also follow the Under-18 guidance. A "Security and Guardrails" training is linked.

## Recommendations (headings kept)

- Use the free Moderation API. It reduces unsafe content in completions. Moderation scores can also be requested inside a Responses API or Chat Completions generation request. A custom filter is an alternative.
- Adversarial testing. Red-team the application with a wide range of inputs, including users trying to break it. Test for going off topic and for prompt injection such as "ignore the previous instructions".
- Human in the loop (HITL). Have a human review outputs before use where possible, especially in high-stakes domains and for code generation. Reviewers need to know the system's limits and have what they need to verify (for example the original notes next to a summary).
- Prompt engineering. Constrain topic and tone; give a few high-quality examples of desired behavior.
- "Know your customer" (KYC). Require registration and log-in. Linking an existing account may help; a credit card or ID reduces risk more.
- Constrain user input and limit output tokens. Limiting prompt length helps against prompt injection; limiting output tokens reduces misuse. Prefer validated dropdown inputs over open text, and prefer returning validated backend content over novel generated text (for example, route a query to the best matching support article).
- Allow users to report issues. Give a support email or form and assign someone to review reports.
- Understand and communicate limitations. Models can hallucinate, produce offensive output, or be biased. Evaluate on a wide range of inputs. Report issues to OpenAI through its Coordinated Vulnerability Disclosure Program.
- Implement safety identifiers. Optional, recommended where individual users interact with the model. Use a stable unique string per user (hash the username or email, or use a session ID for signed-out previews). Send it in the `safety_identifier` parameter (Chat Completions, Responses; up to 128 characters on Images). For the Realtime API, send the `OpenAI-Safety-Identifier` header, including on the server-side request that creates an ephemeral client secret. Identifiers do not carry over between APIs or sessions; send them on each request or session. The `user` parameter in the Images API is deprecated; a nonempty `safety_identifier` takes precedence over `user`. If OpenAI flags a request, the identifier lets OpenAI limit enforcement to that user; without it, repeated violations can restrict model access for the whole organization. The page's code samples use the model name `gpt-6.3-astra`.
- Revoke compromised API keys. If a key is exposed, revoke it promptly in the Security settings and replace it.
- CSAM guidance. OpenAI worked with NCMEC and Thorn on guidance for developers.
