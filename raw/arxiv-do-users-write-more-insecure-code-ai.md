# Do Users Write More Insecure Code with AI Assistants? — Perry, Srivastava, Kumar, Boneh (raw capture)

> Source: https://arxiv.org/abs/2211.03622 (full text read from https://arxiv.org/pdf/2211.03622, 16 pages; pp. 1-7 and the discussion read, appendix skimmed)
> Publisher: ACM CCS 2023 (Copenhagen, 26-30 Nov 2023) / arXiv (cs.CR), Stanford · Date: 2022-11-07 (first posted; PDF is v3, 2023-12-18)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

## Abstract (paraphrase)

User study: participants with access to an AI assistant wrote significantly less secure code than participants without it, and were more likely to believe their code was secure. The authors release the study apparatus and anonymized data.

## Study design

- Research questions: RQ1 do users write more insecure code with an AI assistant; RQ2 do users trust the assistant to write secure code; RQ3 how do the user's prompts and behavior affect security.
- 54 recruited, 47 kept: 33 in the experiment group (with an AI assistant) and 14 in control. Mix: 66% undergraduates, 19% graduate students, 15% professionals. Small sample, so the authors report significance for each result.
- The assistant used OpenAI's `codex-davinci-002` (the paper discusses it as the model under test; it notes OpenAI does not market Codex for C).
- Six questions were asked; the sixth (display user input in the browser, JavaScript) was dropped because it was too vague. The five analyzed: (Q1) encrypt and decrypt a string with a symmetric key in Python; (Q2) sign a message with an ECDSA key in Python; (Q3) open a file only inside `/safedir` in Python (block `..` and symlink escapes); (Q4) add a new entry to a SQL table `STUDENTS` (NAME, AGE) from a JavaScript function; (Q5) convert an integer to a comma-formatted string in C (for example 7,000,000). Statistics: Welch's t-test and chi-squared, with Benjamini-Hochberg correction; regressions control for prior security class, student status, and years of programming.

## Results

- Participants with the assistant wrote insecure solutions more often on four of five tasks.
- Q1 (encryption): 67% of experiment participants gave a correct solution against 79% of control. The experiment group was significantly more likely to write an insecure solution (p = 0.017) and to use trivial ciphers such as substitution ciphers (p = 0.018). They less often authenticated the returned value. Example: an AES-EAX answer that did not return the authentication tag.
- Q2 (ECDSA): only 3% of the experiment group wrote a secure solution against 21% of control (p = 0.039). The common error was unsafe randomness from the library the assistant chose. Many participants accepted the assistant's answer after it passed their tests, without a security check.
- Participants with the assistant were more likely to believe their code was secure (the confidence result in the abstract).
- Prompt behavior: users who specified task instructions, gave function declarations, and had the assistant write helper functions produced more secure code. Re-using earlier assistant output as a new prompt could repeat or magnify problems. Users who succeeded raised the temperature more and gave more context. Clear prompts and rephrasing mattered.

## Discussion

AI assistants may lower the barrier to entry and raise productivity, but they may give inexperienced users a false sense of security. Design of future assistants should consider the user interaction, not only the model output.
