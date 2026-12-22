# microsoft/fides (tutorial code) — Microsoft (GitHub) (raw capture)

> Source: https://github.com/microsoft/fides
> Pages read: https://github.com/microsoft/fides (repository front page and README); https://arxiv.org/abs/2505.23643 (abstract of the companion paper "Securing AI Agents with Information-Flow Control"). The notebook `Tutorial.ipynb` and the paper PDF were not read.
> Publisher: Microsoft (GitHub) · Date: n/a (repository; the paper is arXiv 2505.23643, 2025)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).

## Repository

- Name: Flow Integrity Deterministic Enforcement System (Fides). Description: mechanisms for securing AI agents with information-flow control (IFC). MIT license. About 135 stars, 20 forks, 5 commits at capture time.
- Contents: `Tutorial.ipynb` (a Jupyter notebook that walks through the paper), `README.md`, `.env.example`, `pyproject.toml`, `requirements.txt`, `images/`, `CITATION.cff`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md`, `LICENSE`.
- Purpose: a practical implementation of mechanisms that deterministically enforce security policies in agentic tasks, as executable code to experiment with.
- Setup: the notebook was tested against GPT-4o and GPT-4.1 on the Azure OpenAI Chat Completions API (adaptable to an OpenAI endpoint). Copy `.env.example` to `.env` and set `AZURE_ENDPOINT`, `API_VERSION`, `AZURE_DEPLOYMENT`. Authentication uses Microsoft Entra ID (key-based auth is possible). A fully evaluated notebook is included.
- Citation: Costa, Köpf, Kolluri, Paverd, Russinovich, Salem, Tople, Wutschitz, Zanella-Béguelin, "Securing AI Agents with Information-Flow Control", 2025, arXiv 2505.23643.

## Companion paper (abstract)

- Problem: autonomous agents face prompt injection and similar attacks.
- The paper gives a formal model of the security and expressiveness of agent planners, characterizes which properties dynamic taint-tracking can enforce, and builds a taxonomy of tasks to study security and utility trade-offs.
- Fides: a planner that tracks confidentiality and integrity labels, deterministically enforces security policies, and adds primitives for selectively hiding information. In the AgentDojo benchmark it completes a broad range of tasks with security guarantees (the abstract gives no numbers).
