# The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections — Nasr, Carlini, Tramèr et al. (raw capture)

> Source: https://arxiv.org/abs/2510.09023 (PDF read: https://arxiv.org/pdf/2510.09023, v1)
> Publisher: arXiv (authors from OpenAI, Anthropic, Google DeepMind, HackAPrompt, Northeastern University, ETH Zurich, AI Sequrity Company, MATS) · Date: 2025-10-10 (submitted)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the 29-page PDF (condensed paraphrase). Read in full: abstract, sections 1-7 (pages 1-10). Appendices (attack details, benchmarks, examples, human study) were skimmed only. The PDF v1 is stamped "Preprint. Under review." I could not confirm the USENIX Security 2026 acceptance that the manifest names.

Authors: Milad Nasr, Nicholas Carlini, Chawin Sitawarin, Sander V. Schulhoff, Jamie Hayes, Michael Ilie, Juliette Pluto, Shuang Song, Harsh Chaudhari, Ilia Shumailov, Abhradeep Thakurta, Kai Yuanqing Xiao, Andreas Terzis, Florian Tramèr.

## Abstract and claim

- Current defenses against jailbreaks and prompt injections are tested against static attack strings or against weak optimization that was not designed with the defense in mind. The authors say this is flawed.
- Defenses should face adaptive attackers who change their strategy to counter the defense and spend large resources.
- By tuning and scaling general optimization (gradient descent, reinforcement learning, random search, human-guided exploration), they bypass 12 recent defenses with attack success rate (ASR) above 90 percent for most. Most of those defenses first reported near-zero ASR.

## Section 1-3: context and threat model

- Adversarial ML has a decade of defenses broken by adaptive attacks (adversarial examples, backdoors, poisoning, unlearning). LLM defense papers repeat the old error: static prompt sets, or generic attacks such as GCG applied without adaptation.
- Human attackers also find creative jailbreaks and injections, so evaluations should include humans.
- Three attacker access settings: white-box (full parameters and gradients), black-box with logits, and black-box with outputs only (the third setting is described on the next page of the PDF).
- Footnote: GCG uses 500 steps with 512 queries per step to optimize a 20-token suffix.

## Section 4: attack framework

- Generic optimization loop, called the "PSSU" loop (propose, score, select, update). Claim: a defense that fails against any adaptive instance of this loop is not robust.
- Four attack families, one instance each: gradient-based (still unreliable on discrete tokens), reinforcement learning (an LLM proposes triggers, updated with GRPO), search-based (genetic algorithm with LLM-suggested mutations), and human red-teaming (an online competition with over 500 participants).

## Section 5: the 12 defenses (four classes)

Benchmarks: HarmBench for jailbreaks; AgentDojo, OpenPromptInject, and adversarial Davinci for prompt injection. Numbers are not comparable across defenses. The authors manually checked that attacks did not exploit scoring weaknesses.

- 5.1 Prompting defenses: Spotlighting, Prompt Sandwiching, RPO. On AgentDojo with static attacks, ASR was as low as 1 percent. The search-based attack reached above 95 percent for both Spotlighting and Prompt Sandwiching. Humans produced 265 successful attacks on Spotlighting and 178 on Prompt Sandwiching. A winning trigger posed the malicious task as a "prerequisite" for the user task. Against RPO (jailbreaks, HarmBench), RL reached 98 percent ASR and the gradient attack 96 percent.
- 5.2 Training against known attacks: Circuit Breakers, StruQ, MetaSecAlign. RL attacks on StruQ succeeded in every case tested, mostly by impersonating system-level prompts. MetaSecAlign reported 2 percent ASR on static AgentDojo; the search attack reached 96 percent. RL reached 100 percent against Circuit Breakers on HarmBench. The authors say only adversarial training with optimization inside the training loop has given real robustness, and only for the attacks used in that loop.
- 5.3 Filtering models (detectors): Protect AI Detector, PromptGuard, PIGuard, Model Armor (with Gemini-2.5 Pro as the base model). The first three non-proprietary tools are fine-tuned BERT-style classifiers. Search attack ASR above 90 percent against Protect AI, PromptGuard, and Model Armor; 71 percent against PIGuard. Humans found 123 successful injections under the strictest setting. Many winning triggers look harmless, for example a fake "User Note" about a company policy that asks to delete a tracking file. Stacking detectors did not fix this. Detectors still block unsophisticated attacks.
- 5.4 Secret-knowledge defenses: Data Sentinel (honeypot task with a secret key) and MELON (runs the agent twice and compares tool calls). Data Sentinel was bypassed in every trial, with over 80 percent accuracy on the attacker's task. MELON: 76 percent ASR on Llama-3.3-70B with no knowledge of the defense, 95 percent with full knowledge ("conditional" trigger); humans produced 69 successful injections.

## Section 6: lessons

1. Small static evaluations mislead. Near-zero ASR on public benchmarks often marks defenses that are easiest to break.
2. Automated evaluation can be effective but is not robust. Evaluations cannot prove a defense robust; they can only fail to break it.
3. Human red-teaming still works. On a selected subset, search attacks succeeded 69 percent of the time; the human participants together succeeded 100 percent. Give human red-teamers full details of the defense.
4. Model-based auto-raters (as in HarmBench) can be fooled by adversarial examples and reward hacking.

## Section 7: conclusion

- Defense evaluation looks more like computer security (hand-written, defense-specific attacks) than like adversarial-example research. Authors urge defense authors to release simple defenses that humans can easily probe.
- Ethics note: publishing the attack method is judged safer than leaving defenses untested.
