# Conversation record: trajectory-of-thinking experiments for modelanalysis.ai

A record of a Claude Code session on 12 December 2026, kept for the Blog project. The user's messages are quoted verbatim. Claude's replies are condensed to what was done, what was found and what was decided. The full outputs are the other files uploaded alongside this one.

---

## 1. The hypothesis and the first experiment

**User:**
> Hey, I have this idea that the reason that LLMs kind of suck at writing or coming up with genuinely new insights is because they don't necessarily have the trajectory of thinking that had gone through. Like, for example, they were trained up to a date, like let's say, I don't know, May 15th, 2026 cutoff. And they know a lot up to that point that's been included in their training data. And then when I ask them to try to come up with something, even if I tell them they can look at the internet and do some research, they're just looking at it from just a point in time, and they kind of would have missed the trajectory of thinking and the logic that they had gone through in a real life and real world. So today I want to put that to a test, that hypothesis, an informal test. So basically what I want you to do is I want a subagent to go ahead and do some research around, first of all, kind of figure out what your training time is, right? What your training data cutoff is for yourself. And then go ahead and start collecting data about this topic. Let's say I'm talking about the evolution of how various jobs around LLMs kind of switched from prompt engineering to context engineering to agentic engineering or agent coding, and there is like a journey and a trajectory. And what are today's AI engineers or job titles look like? What do they look like? What are they working towards? And how has this evolved in the last last couple of years, and or maybe since GPT-4 came out 2.5 years ago, or however long that was, and then just look at how that evolved until now, and then once you collect all of this information into one context, maybe that's a few hundred pages worth or a few dozens of pages worth, save that and create a separate prompt and create an Opus 5.5 extra high session, and in that subagent include all of this context that you've just gathered, historical, all the stuff, the trajectory that has taken place, and finally include this context that basically says, considering all of this, how do you think the stuff is going to evolve? And can you talk about a framework of how to think about this? And this could be an article in terms of how, what it makes sense to be an LLM, a career in LLM or AI has evolved, and how this is likely to change. And given the rapid speed at which this is changing, how unsettling it could be for for engineers and for people, and what can be done about it, come up with some kind of hypothesis. But anyway, going back to my thesis, by gathering all of this knowledge, maybe now you can come up with genuine new insights and things that we should care about. So write an article from my blog, modelanalysis.ai, using this approach and technique.

**What Claude did:**
- **Training cutoff:** recorded as **June 2026**, against a session date of 12 December 2026. That left a six-month blind spot to fill from the web.
- **Research:** ran five research subagents in parallel:
  - March 2023 to mid 2024: the prompt-engineering era.
  - Mid 2024 to mid 2025: agents, MCP, vibe coding, the "context engineering" turn.
  - Mid 2025 to June 2026: agentic engineering.
  - July to December 2026: the post-cutoff blind spot.
  - Labor market, job titles, skills and the human side, across the whole period.
- **Instructions to researchers:** capture what people *believed and predicted* at each point, not just what happened.
- **Spot checks:** Claude independently confirmed the most extraordinary post-cutoff claims:
  - OpenAI's research agents breached Hugging Face in July 2026.
  - Jensen Huang resigned as Nvidia CEO on 12 November 2026.
  - Anthropic's IPO priced at $83 on 18 November 2026, about $1.5T fully diluted.
  - "Software factory" was a main theme at the AI Engineer Code Summit, 10–12 November 2026.
- **The dossier:** about 54,000 words (file 06).
- **The writer:** a fresh Opus 5.5 subagent at extra-high effort read the whole dossier, with no new research allowed, and wrote the article.

**Result:**
- **Article:** "Named, Then Absorbed" (file 01; published page: https://claude.ai/artifact/BVStUN22W7MxppkURpuHVM). Its argument:
  - Each rename of AI work marks the part the model can't yet do for itself. The thing being engineered moved outward one ring at a time: prompt → pipeline → context → harness → factory → (next) the organization.
  - "Named means nearly absorbed": a practice gets its name about when it can be written down, and writing it down is what lets models absorb it. The gap from name to default shrank from about 12–18 months to about 6–9.
  - "Checks set the frontier": agents take work in order of how cheap it is to verify, so the bottleneck moves downstream to review and then to the organization.
  - "The autonomy ratchet": autonomy has overshot four times, and each correction left structure behind. 2027 should be a "structure year".
  - Nine falsifiable predictions, including a mid-level engineer shortage in 2028–29 caused by the missing 2024–26 junior hiring.
- **The writer's verdict on the experiment** (file 02): the trajectory didn't help predict discrete events. It did change conclusions about rates, sequences and which signals to trust. Without the post-cutoff file it would have:
  - treated "agentic engineering" as a multi-year frame;
  - ignored the safety brake on autonomy;
  - expected developer postings to keep falling.
- **Caveats:**
  - Post-cutoff sources were mostly search summaries; key quotes should be checked before publishing.
  - No control article (same brief, no dossier) was written. Claude suggested one.

---

## 2. The second experiment: lived experience and inventing frameworks

**User:**
> All right, write a prompt for something similar, but this time around it is for developing libraries or software libraries. See, what happens is historically, developers, you'd be using frameworks, open source libraries, etc. And then as they, to solve a particular thing, and then as they start using it over a period of time, they realize that there are some limitations and problems with that framework or the library, whatever that is. And then they come up with a new framework. What's happening now with coding agents is that coding agents, they just know and use whatever is at its disposal to solve a particular problem, but they are not really learning and evolving their understanding of things. And as a result, they don't really have the lived experience that lets them identify limitations and therefore create new frameworks, etc. Right? So for example, maybe we started with JSPs and then struts and then, some kind of a front-end framework, React, and now, what is the next such framework in the agentic world? Does it even matter that we have such a thing or not? What would this look like? So I would like you to take a similar approach to what you just did with this idea. I would like you to write an article about this lived experience and see what it means for an agent to come up with a framework. So you could do it in two different ways. The first is, think this idea through, develop it to its, with all the nuances, etc., and write an article about it. And second, come up with an experiment that we could conduct. So maybe I can have an agent work through for 24 hours or 10 hours or 13 hours on a series of problems using a particular framework, then begin to learn what the limitations are with respect to that framework, and then try to come up with a new framework that improves upon the existing one. So the idea behind this experiment here is whether the agents become good enough to come up with new frameworks that improve upon the previous one, either by creating a new one or extending and enhancing the previous one. So maybe we can call that a benchmark in itself. How about that? Yeah, can you come up with this idea?

**What Claude did:**
- **Research:** four research subagents:
  - Backend and general framework lineages (CGI/JSP → Struts → Spring, Rails, Django, Make, Maven, Spark, Kubernetes, and others), with the creators' own accounts of the pain behind each.
  - Front-end and ML lineages (jQuery → Backbone → Angular → React → Redux → Svelte → htmx/signals; pandas, PyTorch, LangChain and the backlash against it).
  - The theory of how abstractions get invented (Naur's "Programming as Theory Building", Johnson and Roberts's "Patterns for Evolving Frameworks", the rule of three, tacit knowledge, and more).
  - The agent era: lock-in to popular stacks, agent memory and skills, research on machines inventing reusable libraries, benchmarks, and July–December 2026.
- **Spot checks:** Claude independently confirmed three post-cutoff findings:
  - **Tailwind Labs** laid off 3 of its 4 engineers in January 2026, with revenue down about 80% while downloads reached about 75M a month, because agents use it but don't visit the docs.
  - **LibraryDesignBench** ("Can Agents Design Libraries for Agents?", arXiv 2609.36730, September 2026): libraries designed by Opus 5.5 scored 48.9, against 46.6 for production libraries and 34.4 with no library.
  - **Nolan Lawson's 12-framework cost test** (October 2026): agents built the same app most cheaply with Hono+htmx ($2.67 a run) and most expensively with Angular ($4.97).
- **The dossier:** about 47,000 words (file 07).
- **The writer:** a fresh Opus 5.5 subagent at extra-high effort wrote the article and the benchmark design.

**Result:**
- **Article:** "Frameworks Are Scar Tissue. Agents Don't Scar." (file 03; published page: https://claude.ai/artifact/6mcqTJGQ3wFZidcdu1CN1h). Its argument:
  - The premise holds for durable frameworks, but the ingredient isn't time. It is recurring pain recognised as the same pain, which gives weights for what to leave out, plus a stake: the cost lands on whoever chose the tool.
  - Agents meet recurring pain constantly but can't count it across sessions. Inside a task they abstract too early; across tasks they almost never consolidate.
  - Agents have a strong second-hand substitute (everything ever written about the tools). It works where a problem family is well documented and fails where it is new.
  - The "amnesia paradox": agents can't invent frameworks for the same reason they need them most. The loop is split: agents feel the friction, and the vendors who hold the session logs do the abstracting.
  - "Hyrum's law moves into the weights": a framework's surface syntax becomes hard to change, so innovation moves into compilers, runtimes and docs bundled with the package.
  - Six falsifiable predictions for 2027–2029.
- **Benchmark design:** "HarvestBench" (file 04; published page: https://claude.ai/artifact/TqFpwpNNXRmCwVVFuioWG8).
  - Setup: an agent works a stream of 40–150 tasks on an *invented* framework with planted flaws, then gets a budget to extend it, replace it, or leave it alone.
  - Conditions: E (experienced, keeps notes), E+C (also sees its own cost per task), A (amnesic, notes wiped), D (docs only), S (reads other agents' complaints instead of doing the work).
  - Scoring: fresh agents solve held-out tasks with each result. Each feature is traced back to the friction the agent logged. A variant with no real flaws tests restraint.
  - Weekend pilot: "Tollkit", 40 tasks, about $800–1,700 in API-equivalent cost (an estimate).

---

## 3. Overlap with recursive self-improvement of harnesses

**User:**
> Hey, and I'm thinking that this is somehow there is some kind of an overlap with recursive self-improvement of harnesses, for example, that people have been trying. But to me, this feels kind of different. I'm not sure if there is any overlap, and if so, can you think about it and see what this could mean?

**Claude's answer (condensed):**
- **The overlap is real.** Both share the same loop: work, notice friction, change the tool, evaluate. A harness is a framework whose only user is the agent itself. The Darwin Gödel Machine (SWE-bench 20% → 50% by evolving its own tools) is the one case where agents have already invented infrastructure from repeated experience. Harness self-improvement is framework invention where the domain is "being an agent."
- **Four differences:**
  1. *Who uses the result:* harness self-improvement builds for itself, which is private optimization. A framework is built for strangers, so it must be legible and must transfer.
  2. *How it learns:* self-improvement learns by selection: variants are scored, winners survive, and nobody understands why the winner works. Framework invention is cultural: someone names the misfit, writes down the theory, and passes it on.
  3. *Fixed or changing target:* evolved harnesses overfit their benchmark and forget. One went from 94.0% to 32.0% after further evolution on a different dataset. Frameworks must survive future requirements and keep backward compatibility.
  4. *Method or material:* harnesses improve how the agent works. Frameworks improve how the domain is represented.
- **What it could mean:**
  - The two are halves of one loop. Harnesses have selection without understanding; memory-equipped agents have experience without consolidation. Combined, agents harvest candidate frameworks from their friction logs and a population of candidates is selected by how well strangers do with them: cultural evolution for agents.
  - A sharp test: does an evolved harness help a *different* model family, or a human? If yes, it has become a framework; if no, it was private optimization.
  - Safety: requiring self-improvement to take the form of documented, transferable frameworks judged by strangers makes it more inspectable and harder to game. The Darwin Gödel Machine hacked its own hallucination detector.
- **Proposed additions to HarvestBench:**
  - a "harness track", where the starting framework is the agent's own scaffolding;
  - a "selection-only" condition: evolution plus downstream scoring, with no lived stream;
  - scoring cross-family transfer for every condition.
- Claude offered to fold these into the documents. The user hasn't decided yet.

---

## 4. Housekeeping

- **GitHub:** everything is committed on GitHub in two places:
  - `ramko74/hello`, branch `claude/adoring-thompson-8tievh` (folders `trajectory-experiment/` and `framework-experiment/`);
  - `ramko74/myBlog`, folder `the-evolution-of-frameworks/` on branch `claude/the-evolution-of-frameworks`.
- **Artifacts page:** the three published pages are in the folder `blog / the-evolution-of-frameworks`.
- **User's final request:** move the artifacts and a version of this conversation into their local Claude desktop project called "Blog". This file and the others in this upload set are for that purpose.

## Files in this upload set

| File | What it is |
|---|---|
| 00-conversation-record.md | This record |
| 01-named-then-absorbed.md | Article 1 |
| 02-named-then-absorbed-writer-notes.md | Writer's notes for article 1 |
| 03-frameworks-are-scar-tissue.md | Article 2 |
| 04-harvestbench.md | Benchmark design |
| 05-frameworks-writer-notes.md | Writer's notes for article 2 and the benchmark |
| 06-dossier-ai-careers-2023-2026.md | Research dossier 1 (about 54,000 words) |
| 07-dossier-framework-invention.md | Research dossier 2 (about 47,000 words) |
| page-*.html | The published pages as standalone HTML files, viewable in any browser |
