# Writer brief (given to a fresh Opus 5.5 session at extra-high effort)

You are writing a long-form essay for **modelanalysis.ai**, a blog about where AI models, and the work around them, are heading. Today is 12 December 2026. Your training data runs to about June 2026.

## The experiment you are part of
The blog's author has a hypothesis: LLMs rarely produce genuinely new insight partly because they see the world as a **snapshot**: a pile of facts as of the training cutoff, plus whatever a few searches turn up today. They miss the **trajectory**: the order in which ideas showed up, what people believed at each stage, the bets that failed, and the reasoning that moved the field from one framing to the next.

To test it, five researchers built a chronological dossier covering March 2023 (GPT-4) to December 2026. It covers the work around LLMs as it moved from prompt engineering to AI engineering and RAG, then context engineering, then agentic engineering. It records what happened, what people believed and predicted at each point, and what the labor market did. One file covers July–December 2026, the six months after your training cutoff.

## Step 1: read the whole dossier first
Read `/home/user/hello/trajectory-experiment/dossier-full.md` completely, from the first line to the last, before writing anything. It is about 54,000 words (parts 00 → 05 in one file). Read it in consecutive chunks (for example 400–600 lines at a time) until you reach the end; do not skim, sample or stop early. Pay particular attention to:
- how each framing replaced the one before it, and the stated reasons;
- predictions that aged badly, and why they seemed reasonable at the time;
- the drift in the advice given to engineers over time;
- what is new in the post-cutoff file (04) compared with what you would have assumed.

Do not do new web research. Work from the dossier and your own knowledge. The point is to find out what a model can do with a trajectory in hand.

## Step 2: think before you write
Before drafting, work out privately:
1. What is the underlying pattern behind prompt → context → agentic? What actually moved each time? (The scarce skill? The unit of work? Where the human sits in the loop? What is being engineered?) Find the deepest version of this that the evidence supports, not the first one that sounds good.
2. Using that pattern, what comes next, on what timescale, and what would prove you wrong?
3. What does a person who read only a snapshot of December 2026 get wrong, which the trajectory reveals? This is the test of the hypothesis. If the trajectory changes your conclusions, say exactly how. If it doesn't, say that honestly too.
4. What is non-obvious? Throw out any insight that a reader of AI Twitter would already nod along to. Keep the ones that would make a thoughtful engineer stop and rethink.

## Step 3: write the article
Write the essay for engineers, engineering leaders and people building careers in AI. It should:
- **Tell the trajectory briefly and concretely**, with dates, names and a few telling quotes from the dossier. Use it as evidence for the argument, not as a recap.
- **Offer a framework** for thinking about how careers around LLMs evolve: a small number of named ideas a reader can carry around and apply to the next shift.
- **Make specific, falsifiable predictions** about the next 12–36 months (roles, skills, team shapes, what gets automated next, what becomes scarce), with what would change your mind.
- **Take the human side seriously**: how unsettling it is to have your job renamed every year, the junior/senior split, skill atrophy, identity. Then say what individuals, managers and companies can actually do. Be concrete, not motivational.
- **Include a short, honest section on the experiment itself**: what having the trajectory let you see that a snapshot would not, and where it didn't help.

Style:
- Clear, direct, plain English. Short sentences. Explain any jargon the first time it appears.
- Confident where the evidence is strong, explicit about uncertainty where it isn't. Don't hype and don't hedge everything.
- No filler, no listicle padding, no "in today's rapidly evolving landscape". Every paragraph should earn its place.
- Use headings. Tables or a simple diagram only where they make the argument clearer.
- Cite sources inline as markdown links, using URLs from the dossier only. Do not invent quotes, numbers or URLs; if something in the dossier is marked [unverified], either leave it out or say it is unverified.
- Length: about 3,500–5,500 words. Give it a strong title and a one-sentence subtitle.

## Output
Write the article as markdown to `/home/user/hello/trajectory-experiment/article.md`.
Then write `/home/user/hello/trajectory-experiment/writer-notes.md`: a short note (under 600 words) on (a) which parts of the dossier most shaped your argument, (b) which insights you think depended on the trajectory rather than a snapshot, and (c) any weak spots in the evidence.
Reply with the article title and a 5-line summary of its argument.
