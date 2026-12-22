# AI Cyber Challenge marks pivotal inflection point for cyber defense — DARPA (raw capture)

> Source: https://www.darpa.mil/news/2025/aixcc-results
> Publisher: DARPA · Date: 2025-08-08
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Headline and summary

- Subtitle: teams' AI systems find and patch real-world vulnerabilities, and the systems are available as open source.
- A cyber reasoning system (CRS) from Team Atlanta won the AI Cyber Challenge (AIxCC): a two-year contest run with ARPA-H and frontier AI labs.
- DARPA Director Stephen Winchell: releasing four of the seven systems as open source gives defenders tools now. Current methods for finding and patching are slow, expensive, and depend on a limited workforce.
- DARPA and ARPA-H add $1.4 million in prizes for teams that integrate AIxCC technology into real critical-infrastructure software. ARPA-H Acting Director Jason Roos links the results to health care security.

## Winners

- Team Atlanta (Georgia Tech, Samsung Research, KAIST, POSTECH): first. Trail of Bits: second. Theori: third.
- Prizes: $4 million, $3 million, $1.5 million for the top three.
- Other finalists: all_you_need_is_a_fuzzing_brain, Shellphish, 42-beyond-bug, Lacrosse.

## Final competition findings

- Teams' systems worked on synthetic vulnerabilities across 54 million lines of code. Scoring favored quick patches and good bug-report analysis.
- Systems found 54 unique synthetic vulnerabilities among the 63 challenges and patched 43. They also found 18 real (non-synthetic) vulnerabilities under responsible disclosure: 6 in C (one was found and fixed in parallel by maintainers) and 12 in Java. Teams supplied 11 patches for real vulnerabilities.
- Program manager Andrew Carney: the CRS finding step may help patch development where other code synthesis struggles.
- Average cost per competition task: about $152. Bug bounties range from hundreds to hundreds of thousands of dollars.
- Progress since the August 2024 semifinal: found 86% of synthetic vulnerabilities (semifinal: 37%); patched 68% of those found (semifinal: 25%). In the semifinal, results were best in C; in the final, C and Java were similar.
- Other highlights: average patch time of 45 minutes; every team found a real-world vulnerability; four teams produced one-line patches; three teams scored on three different tasks within one minute; one team scored a patch over 300 lines.
- Anthropic, Google, and OpenAI gave technical support and $350,000 each in LLM credits ($50,000 per team). Microsoft and the Linux Foundation's OpenSSF gave expertise.

## Next steps

- All seven CRSs to be released as open source under an Open Source Initiative approved license; four released that day at archive.aicyberchallenge.com. Competition framework, challenges, telemetry, and tools to follow.
- Maintainers of critical-infrastructure software can contact DARPA to integrate AIxCC technology.
- Editor's note: an earlier version said 70 synthetic vulnerabilities. The administrator corrected this to 63, so 54 found is 86% and 43 patched is 68% (of found).
