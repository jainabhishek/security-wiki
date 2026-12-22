# Disrupting malicious uses of AI: February 2026 — OpenAI (raw capture)

> Source: https://openai.com/index/disrupting-malicious-ai-uses/ (landing page); report PDF: https://cdn.openai.com/pdf/df438d70-e3fe-4a6c-a403-ff632def8f79/disrupting-malicious-uses-of-ai.pdf
> Pages read: the landing page and the full 37-page PDF text (executive summary and all case studies read; some case detail skimmed).
> Publisher: OpenAI · Date: 2026-02-25
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Executive summary

- After two years of threat reports, OpenAI says threat actors use AI together with older tools (websites, social media accounts), and may use more than one AI model across a workflow.
- Four headline cases:
  - China, "cyber special operations": OpenAI banned a ChatGPT account tied to a person linked to Chinese law enforcement. The user asked for a plan to run a covert influence operation (IO) against Japan's prime minister; the model refused. The user also edited status reports that described large-scale work: at least hundreds of staff, thousands of fake accounts on scores of platforms, locally deployed Chinese models (the report names DeepSeek and Qwen), and tactics such as abusive reporting of dissidents' accounts, mass posting, document forgery, and impersonating US officials.
  - Cambodia, semi-automated romance scam: a network posed as a fake dating agency targeting young men in Indonesia, mixing manual ChatGPT use and an automated chatbot.
  - Russia, content farm: accounts tied to the "Rybar" network generated content for posts and comment batches on X and Telegram.
  - Actor, behavior, content: AI content alone did not decide results. Some posts got tens of thousands of views and others almost none; account popularity and targeted ads drove reach more.

## Case studies (summary)

- Romance scams follow a pattern OpenAI calls ping (cold contact), zing (generate emotion), sting (extract money). Distribution method (scattershot or targeted) matters more than the amount of AI.
- Operation "Date Bait": ChatGPT accounts and one API customer ran a scam likely defrauding hundreds of victims a month, probably from Cambodia. Flow: ads for a fake service "Klub Romantis" with an AI chatbot receptionist, then Telegram with human "mentors" using ChatGPT, then escalating "task" payments, then the "kill" with invented fees. The scammers also used ChatGPT for API integration help, finance analysis, translation, and daily reports. Impact is based on the scammers' own inputs, which OpenAI could not verify.
- Operation "False Witness": a fake "scam recovery" service posing as six law firms and as US authorities (including the FBI's IC3). ChatGPT made content, translation, fake bar registration records and membership cards, and fake confidentiality agreements.
- Operation "Silver Lining Playbook": emails posing as "Nimbus Hub", a consulting firm, built to look like an intelligence-service approach, with personalization drawn from LinkedIn screenshots of a US person.
- Operation "Trolling Stone": fake accounts pushing content about the Rudnev case in Argentina, partly run from Pakistan; prompts asked for content that meets Meta's guidelines.
- Operation "No Bell": articles with a Russian slant for African audiences under a "Godsin" byline.
- Operation "Fish Food" (Rybar): Russian content farm; about 1.4 million subscribers on the main Telegram channel; rated at the top of Category 3 on the IO Breakout Scale (multiple communities, multiple platforms).
- "Cyber Special Operations" (China): OpenAI cross-checked user claims against open sources and found some activity that matched. Impact varied: some dissidents reportedly lost followers or quit; many posts of the anti-Takaichi operation got little real engagement. As of 2025-11-30 some targeted accounts were still active.
- The report has no malware or intrusion case.
