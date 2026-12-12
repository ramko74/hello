# 00 — Training cutoff and method

## The model's training cutoff
- The orchestrating model for this experiment (Claude Opus 5.5, `claude-opus-5-5`) states a knowledge cutoff of **June 2026**, as given in its own system configuration.
- Today's date for the experiment is **12 December 2026**.
- So the model has a roughly **six-month blind spot** (July–December 2026). Anything in that window is reachable only through web research done today, the "point-in-time" view the hypothesis is about.
- Even before the cutoff, training data thins out in the last few months (less has been written about recent events yet), so the model's sense of the months just before June 2026 is also weaker than its sense of 2023–2024.

## The hypothesis under test (from the author)
LLMs struggle to produce genuinely new insight partly because they see the world as a snapshot: a pile of facts as of the training cutoff, plus whatever a few web searches turn up. They lack the *trajectory*: the order in which ideas showed up, what people believed at each stage, the arguments, the bets that failed, and the reasoning that took the field from one framing to the next. The test: gather that trajectory into one large, dated, chronological context, give it to a strong model in a fresh session, and see whether the forward-looking analysis it writes is sharper than a snapshot-based answer would be.

## Topic
How jobs around LLMs have changed since GPT-4 (14 March 2023): prompt engineering → AI engineering / RAG → context engineering → agentic engineering / agentic coding, and what AI engineering roles look like in December 2026.

## Dossier structure
- 01 — Mar 2023 → mid 2024: the prompt-engineering era and the rise of the "AI engineer"
- 02 — mid 2024 → mid 2025: reasoning models, agents, MCP, vibe coding, the "context engineering" turn
- 03 — mid 2025 → Jun 2026 (up to the training cutoff): agentic engineering takes over
- 04 — Jul 2026 → Dec 2026 (after the cutoff): what changed in the blind spot
- 05 — Cross-period: labor-market data, job titles, salaries, skills, and the human side (anxiety, juniors, reskilling)

Each research file tries to capture not just *what happened* but *what people thought was happening at the time*: dated quotes, predictions, debates and reversals.
