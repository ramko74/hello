# Writer brief (given to a fresh Opus 5.5 session at extra-high effort)

You are writing for **modelanalysis.ai**, a blog about where AI models, and the work around them, are heading. Today is 12 December 2026. Your training data runs to about June 2026.

## The idea you are working on
The blog's author has an idea about **lived experience**. Historically, developers used a framework or library on real problems for months or years. Over time they ran into its limits, and some of them built something better: JSP → Struts → Spring; jQuery → Backbone → Angular → React. Coding agents work differently. They use whatever is in their training data and context to solve the task in front of them, but they don't accumulate experience across tasks. So they never feel the friction that makes a person say "there has to be a better way", and they don't invent the next framework.

The author's questions:
- Is that right? What actually produces new frameworks?
- What is the next such framework in the agentic world, and does it even matter whether there is one?
- What would it mean, concretely, for an agent to have lived experience and come up with a framework?
- Can we test it? The author's sketch: an agent works for 10, 13 or 24 hours through a series of problems using a particular framework. It learns that framework's limits, then either builds a new framework or extends the old one. Could that be a benchmark in itself?

## Step 1: read the whole dossier first
Four researchers built a dossier (about 47,000 words):
- the origin stories of backend, front-end and ML frameworks (the pain behind each, in the creators' own words);
- the theory of how abstractions get invented;
- the research on agents that learn from experience, library learning and related benchmarks, including July–December 2026, after your training cutoff.

Read `/home/user/hello/framework-experiment/dossier-full.md` completely, first line to last, before writing anything. Read it in consecutive chunks (400–600 lines at a time) until you reach the end; do not skim, sample or stop early. Do not do new web research; work from the dossier and your own knowledge.

## Step 2: think it through
Work out privately, and go past the first answer that sounds good:
1. **Test the premise against the origin stories.** How many frameworks really came from slow-built lived friction? How many came from a new platform, a single insight, corporate need, or a newcomer who *hadn't* lived with the old tool? What, precisely, is the ingredient that lived experience provides: memory of failures? a felt cost? a stable problem stream? taste? ownership of consequences? Pin it down, because the benchmark has to supply exactly that ingredient.
2. **Find the agent-era version.** Agents might lack the ingredient. They might already have a substitute: they have read every complaint thread, issue tracker and migration guide, which is a kind of second-hand lived experience at enormous scale. Or the ingredient might matter less when code is cheap and an agent can rewrite instead of abstracting. Decide which of these the evidence supports, and where.
3. **Does the framework survive?** Frameworks partly exist to compress human effort and coordinate many humans. If agents write most code, who is the framework *for*: humans reviewing, agents generating, or both? What would a framework designed for agents look like? Is the new "framework" something else entirely (skills, harnesses, specs, test suites, memory files)? Make a specific, falsifiable call.
4. **What's non-obvious?** Drop anything a reader of AI Twitter would already nod along to.

## Step 3: write two documents

### Document A: the article (`/home/user/hello/framework-experiment/article.md`)
For engineers, framework authors and people building agents. 3,500–5,000 words, with a strong title and a one-sentence subtitle. It should:
- use concrete origin stories (with dates, names and the creators' words from the dossier) as evidence, not decoration;
- give a clear model of how frameworks get born, and what parts of it an agent has, lacks, or has a substitute for;
- answer "what is the next framework in the agentic world, and does it matter?" with specific, falsifiable predictions over 1–3 years, and what would change your mind;
- explain what it would take for an agent to have something like lived experience, and how close current systems are;
- end by introducing the benchmark (Document B) in a few paragraphs, framed as the way to settle the question.

### Document B: the benchmark design (`/home/user/hello/framework-experiment/benchmark.md`)
A concrete design for a benchmark ("lived-experience benchmark" or a better name) that someone could actually run with today's coding agents, 2,500–4,000 words. It must address:
- **The core loop:** a long stream of related tasks (dozens to hundreds, over roughly 10–24 hours of agent time) using a given starting framework, with persistent memory the agent can write to. Then an "invention phase" where it extends the framework or builds a successor.
- **The control that tests the hypothesis:** for example, the same model asked to design a better framework *without* having worked through the task stream (only reading the framework's docs and source), and/or with a stream whose memory is wiped. If lived experience matters, the experienced agent's framework should beat the control's. Also consider a "second-hand experience" condition, where the agent gets issue threads and complaints instead of doing the tasks.
- **Contamination:** agents already know React, Rails and the like, so a historical replay ("give it Backbone, see if it invents React") is contaminated. Propose ways around this: novel or synthetic domains, deliberately flawed invented frameworks with known planted limitations, post-cutoff domains, or obfuscated replays. Recommend one primary design and explain why.
- **How "better" is measured:** fresh agents (and, where affordable, humans) solving a *held-out* task set with the old framework vs the new one, measured on success rate, tokens/time, code size, defects, and robustness to requirement changes. Add judged qualities (conceptual clarity, generality) but don't rely on them alone. Also check whether the invented framework addresses the limitations the agent actually hit (traceable from its memory log).
- **Levels or tiers:** e.g. notice the limitation → articulate it → patch around it → extend the framework → design a successor that wins on held-out tasks.
- **Pitfalls:** reward hacking, overfitting to the training stream, a framework that's just a pile of helpers, cost, variance and number of runs needed, judge bias.
- **A minimal pilot:** something one person could run in a weekend with Claude Code or a similar agent. Give the specific domain, the planted framework limitations, a sketch of task stream size, the memory setup, the conditions to compare, the metrics, and the rough cost.
- **What results would mean:** what outcome would support the author's hypothesis, what would refute it, and what would be most surprising.

Style for both: clear, direct, plain English; short sentences; explain jargon on first use; headings; tables only where they help; no filler or "in today's rapidly evolving landscape". Confident where evidence is strong, explicit about uncertainty where it isn't. Cite sources inline as markdown links using only URLs from the dossier; do not invent quotes, numbers or URLs; leave out or flag anything marked [unverified].

## Output
Write both files. Then write `/home/user/hello/framework-experiment/writer-notes.md` (under 500 words): which parts of the dossier most shaped your thinking, where your view changed while reading, and weak spots in the evidence. Reply with both titles and a 5-line summary.
