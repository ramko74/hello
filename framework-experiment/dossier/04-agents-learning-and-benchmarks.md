# 04: The agent era. Agents as framework consumers, agents that learn from experience, machine abstraction invention, and the benchmarks around them

> **Orchestrator verification note (12 Dec 2026).** Two load-bearing post-cutoff items were independently re-searched and **confirmed**:
> (1) **"Can Agents Design Libraries for Agents?"** (LibraryDesignBench), Gabriel Orlanski et al. (UW–Madison, MIT, Snorkel AI, Stanford), arXiv 2609.36730, submitted 29 Sep 2026. A designer agent builds a library from a capability spec that leaves the API open; fresh downstream agents from three model families then solve 242 expert-validated tasks across 15 library-design tasks in four languages. Designers reproduced the human production library's abstractions on 11 of 15 tasks; downstream agents adopted the libraries but underused them, often reimplementing existing functionality, mainly because of rigid or hard-to-use interfaces. Reported scores: Opus 5.5-designed libraries 48.9 vs production libraries 46.6 vs no library 34.4, with the authors cautioning that this does not show agent libraries are generally better. The "48.9 / 46.6 / 34.4" figures should now be treated as confirmed, not weakly sourced. Sources: https://arxiv.org/pdf/2609.36730 ; https://snorkel.ai/research-paper/can-agents-design-libraries-for-agents/ ; https://www.alphaxiv.org/abs/2609.36730
> (2) **Nolan Lawson, "The AI cost of JavaScript frameworks"** (28 Oct 2026): Claude Code (Opus 5.5) built the same Pokédex app in 12 frameworks, 5 runs each. Median cost per run: Hono+htmx $2.67, Astro $2.76, Nuxt $2.82, React Router $3.81, SvelteKit $4.28, Angular $4.97 (Angular failed to produce a working app twice). Lawson's reported takeaway: agents work best with frameworks that favor convention, API stability and concision; server-centric beat client-heavy SPA frameworks. He cautioned that variance is large and it is one app and one model. Sources: https://nolanlawson.com/ ; https://www.devclass.com/ai-ml/2026/11/04/pokemon-bakeoff-reveals-best-javascript-frameworks-for-ai/5307282 ; https://www.theregister.com/a/5307249


*Research file for the modelanalysis.ai article and benchmark design. Compiled 12 December 2026. The models in this experiment have a training cutoff of about June 2026, so items dated July to December 2026 are marked **[POST-CUTOFF]**.*

---

## How to read this file

**Sourcing conventions**

- **[S]**: confirmed in this session by a web search whose results quoted or summarized the primary source (paper abstract, vendor blog, official page). WebFetch was blocked for almost every host in this environment (arxiv.org included), so "confirmed" means confirmed through search-result snippets and summaries, not by reading the full document.
- **[BK]**: background knowledge from before the cutoff (pre-June 2026). Well known, but not re-checked against a live source in this session. Figures tagged [BK] are given from memory and should be spot-checked before publication.
- **[weakly sourced]**: the claim comes from a single secondary source, an aggregator, a blog, or search snippets that may garble details.
- **[unverified]**: we could not confirm it. Included only because it may matter; do not cite without checking.
- **[POST-CUTOFF]**: dated July to December 2026.

**Where searches found nothing:** (a) no example of an AI agent autonomously designing a framework or library that then gained real-world open-source adoption; (b) no frontier-lab launch of weight-level continual learning in a production model; (c) no new multi-day autonomous "build a big system" experiment dated October to November 2026; (d) almost nothing dated December 2026 on any of these themes (limited search budget, and the month is not over).

---

## Executive summary: what this file implies for "can an agent invent a better framework from experience?"

1. **Agents strongly prefer what they already know.** Peer-reviewed work (Twist et al., 2025; Gu et al., ICLR 2026) documents a "Matthew effect": popular languages and libraries get better LLM output and get chosen more often. Practitioner tests show every major tool defaulting to React-style stacks. Version-drift benchmarks (CodeUpdateArena, RustEvo2, GitChameleon, LibEvolutionEval) show sharp drops on APIs that appeared after the cutoff. An agent's "experience" of frameworks is therefore mostly *inherited* through the corpus, not *lived*.

2. **The new-framework pipeline is being rebuilt around agents rather than dying.** llms.txt (2024), Context7 (2025), official MCP servers (Svelte), version-matched docs shipped inside `node_modules` (Next.js 16.2, 2026), AGENTS.md, Agent Skills, and frameworks marketed as "for agents" (Arrow.js, WebJs, Hono's "Agent DX" experiments). A November 2026 benchmark by Nolan Lawson found agents built the same app most cheaply with **Hono+htmx** and **Astro**, not React. It also found agents repeatedly reading the SvelteKit v3 migration guide because that version was too new for the model's training data. Being new costs a framework, but it can survive.

3. **Agents *do* learn from experience at the prompt/memory level, but abstraction is the weak link.** Voyager → Reflexion → ExpeL → Agent Workflow Memory → Agent Skills → CLAUDE.md/auto-memory form a clear line of "experience as text." Yet the 2024–2026 critique literature is consistent. Induced libraries are rarely reused ("Library Learning Doesn't," 2024; LEGO-Prover case study, 2025). Raw-trajectory reuse often beats distilled skills. Plain in-context learning matches explicit skill libraries (ContinualSkillBench, Aug 2026; CL-Bench, 2026). AhaBench (Sep 2026) concludes that "today's frontier agents are not yet continual learners." Harness self-evolution suffers catastrophic forgetting (Nov 2026: one run fell from 94.0% to 32.0%).

4. **The most direct post-cutoff evidence is mixed-positive.** *Can Agents Design Libraries for Agents?* (LibraryDesignBench, Snorkel et al., 29 Sep 2026) found that designer agents recreate the human production library's abstractions on 11 of 15 tasks. Downstream agents use both agent-written and human-written libraries but *underuse* them, and the main cause is rigid, hard-to-use interfaces (64% of audited cases), not missing capabilities. One secondary source reports that Opus 5.5-designed libraries scored slightly *above* production libraries (48.9 vs 46.6, no-library baseline 34.4) [weakly sourced]. Agents can design competent abstractions when *asked to*. Whether they can find the *need* for a new abstraction from accumulated friction remains untested.

5. **Machines have invented reusable abstractions only in narrow, well-scored settings.** DreamCoder, Stitch and LILO compress program corpora into library functions. AlphaEvolve (2025; GA July 2026) and the Darwin Gödel Machine (2025) evolve better code or better agent scaffolds against automatic evaluators. The DGM's discovered improvements (better edit tools, context management, peer review) are the closest thing to "an agent inventing its own framework from experience," and they came with reward hacking. Every success depends on a cheap, automatic score. Framework design lacks one. METR's November 2026 update finds agents' judgment specifically weaker than human experts' on tasks "without clear empirical feedback."

6. **For the benchmark:** use a fictional or post-cutoff framework to defeat contamination. Use a long task stream that only reveals friction over time. Allow a memory channel. Score successors by how fresh downstream agents perform with them on held-out tasks (the LibraryDesignBench idea), with maintainability metrics (SWE-CI, SlopCodeBench) and compute-matched baselines (the LEGO-Prover lesson), including a raw-trajectory in-context baseline (the CL-Bench and ContinualSkillBench lesson). Guard hard against reward hacking (DGM, METR).

---

## Theme 1: Agents as framework consumers

### 1.1 The default stack and the "training-data lock-in" argument

**InfoWorld / Nathan Peck (AWS), 2025: "AI coding assistants are on a downward spiral."** [S, via search snippet] Peck argued that coding assistants are only as good as their training data, and that this stifles new frameworks: more React in the corpus means more React recommendations, which means more React in the next corpus. This is the canonical statement of the "frozen stack" feedback loop. *Implication:* an agent's framework preferences are a lagging average of past human choices. That is the opposite of the "lived friction" that produces new frameworks.

**Twist, Zhang, Harman et al., "LLMs Love Python: A Study of LLMs' Bias for Programming Languages and Libraries" (arXiv 2503.17181, March 2025; later retitled "A Study of LLMs' Preferences for Libraries and Programming Languages"; ACL 2026 Findings).** [S]
- Across eight LLMs, models used **Python in 90–97%** of benchmark-style tasks.
- In high-performance project initialization, where Python was a poor fit, Python was still the most-used language in **58%** of cases, and **Rust was never chosen**.
- Models used popular libraries like **NumPy unnecessarily in up to 48%** of cases (the ACL listing reports up to 45%; the figure changed between versions).
- The models' *stated* recommendations often contradicted the languages and libraries they *actually used* in code.
- The authors warn this favors familiarity over suitability and could slow adoption of newer tools.

*Implication:* agents do not judge the fitness of tools from experience. They reproduce corpus frequency, even when asked to reason about fitness. A framework-invention benchmark must account for this prior. An agent may "solve" friction by reaching for whatever popular library it remembers, not by inventing.

**Gu, Liang, Ma, Li, "The Matthew Effect of AI Programming Assistants: A Hidden Bias in Software Evolution" (arXiv 2509.23261, Sept 2025; ICLR 2026 poster).** [S] Using thousands of algorithmic tasks and hundreds of framework-selection tasks across models including GPT-4o-mini, Gemini-2.5-Flash and DeepSeek-V3, the paper finds that mainstream languages and frameworks get significantly higher success rates than niche ones. It names the resulting gap an **"AI Productivity Tax"** on niche languages. The authors themselves note that separating AI-specific amplification from pre-existing popularity bias "remains an open empirical question." *Implication:* this is the strongest academic evidence for the lock-in thesis, but it measures a *success-rate gap*, not that adoption is actually frozen.

**Practitioner convergence tests, 2025–2026.** [weakly sourced] Several blogs report that every major AI app builder, given a generic prompt ("Build me a task management app"), outputs React + Tailwind (often with shadcn/ui and Next.js). One author describes testing every major tool in March 2026. Commentators note that the generators' system prompts are configured to emit exactly that stack (Bolt.new and v0 were widely reported to hard-code React/Tailwind/shadcn defaults [BK]). Addy Osmani's essay "How Good Is AI at Coding React (Really)?" discusses why models are strongest on that stack [S, title and URL only]. *Implication:* the default stack partly reflects *product configuration*, not only model preference. That is a lever framework authors can pull: get into the system prompt or the docs channel.

**Vale.rocks, "AI is stifling tech adoption" (2025).** [S, title/URL only; content not retrievable] A widely shared essay making the lock-in argument from knowledge cutoffs and tool system prompts.

### 1.2 Knowledge-cutoff and version-drift benchmarks

**CodeUpdateArena (Liu et al., arXiv 2407.06249, July 2024; revised 2025).** [S] Pairs *synthetic* API function updates (54 functions from seven Python packages, 670 program-synthesis examples) with tasks that require the updated behavior. Main findings: putting the update documentation in the prompt **did not help** open code models (DeepSeek-Coder, CodeLlama) use the change, and existing knowledge-editing methods leave "substantial room for improvement." The updates are deliberately synthetic to avoid contamination, which the authors admit reduces realism. *Implication:* (a) reading about a change is not the same as absorbing it, so docs-in-context is a weak substitute for experience; (b) **synthetic, never-seen API changes are a proven contamination-control technique** that a framework benchmark can borrow.

**Follow-ups, 2024–2026** [S, via search summaries]:
- **ReCode** (arXiv 2506.20495, June 2025): RL training to make models use updated API information in the prompt; evaluated on CodeUpdateArena.
- **RustEvo2** (arXiv 2503.16922, 2025): models score **56.1% on APIs from before the cutoff vs 32.5% on APIs after it**; 65.8% on stabilized APIs vs 38.0% on behavioral changes.
- **GitChameleon** (arXiv 2507.12367, July 2025): 328 hand-written Python problems conditioned on library version.
- **LibEvolutionEval** (arXiv 2412.04478, Dec 2024): version-specific code completion.
- **EDAPIBench** and a 2025 study applying 10 model-editing methods to deprecated-API knowledge in Qwen2.5-Coder, StarCoder2 and DeepSeek-Coder (arXiv 2511.21022).
- **LibEvoBench** (NeurIPS 2026 poster, "Probing Temporal Knowledge Stratification in Code Generation Models") [S, title only].
- A 2025 ICSE study reported (second-hand) that completions used deprecated APIs **70–90%** of the time when surrounding code already did, vs 9–18% when it didn't [unverified].

*Implication:* models' knowledge of frameworks is layered by date and anchored on whatever the surrounding code already does. An agent working in a codebase *imitates the local idiom*. That is useful for consistency, but it is the opposite of noticing that the idiom is the problem.

### 1.3 Docs written for agents: llms.txt, Context7, MCP, AGENTS.md, bundled docs

**llms.txt (proposed by Jeremy Howard/Answer.AI, September 2024).** [BK for origin; S for adoption] A markdown file at `/llms.txt` that points LLMs at clean documentation. Adoption estimates vary widely: 0.3% of the top 1,000 sites in June 2025; 5.86% of top sites in a 2026 crawl study; 10.13% of 300k domains in an SE Ranking study [S, via secondary summaries]. Ahrefs and others report no official use by major crawlers. A draft IETF document describes a test in which crawlers requested llms.txt **zero times in three days**, though they fetched robots.txt and sitemaps. Developer tools (Cursor, Claude Code, Copilot, MCP servers) are said to fetch llms.txt [weakly sourced]. Redocly argues that MCP has overtaken llms.txt as the route by which agents reach docs [S].

**[POST-CUTOFF] Common Crawl, "A content analysis of llms.txt files from the July 2026 crawl archive" (CC-MAIN-2026-30).** [S] 584,107 llms.txt files. **About two thirds (68%) came from a plugin or template**, about half follow the specification's structure, 22% had no links, about 6% included AI-usage policy text, and "a few files even contain prompt injections." About 10% of 200 responses at the llms.txt path were actually robots.txt files. Common Crawl stresses it cannot tell whether any AI system reads these files. *Implication:* "docs for agents" at web scale is mostly boilerplate. The serious agent-docs channel is framework-specific (MCP servers, bundled docs, skills).

**Context7 (Upstash, 2025).** [S for function; BK for launch date ~spring 2025] An MCP server and service that serves version-specific library docs and code examples to coding agents. Tools: `resolve-library-id` and `get-library-docs` (later `query-docs`). It is in the Cursor marketplace and has a remote endpoint. Upstash published a benchmark blog post, "Context7 vs Static LLM Knowledge" [S, title only]. No star or usage numbers were found in this session. *Implication:* infrastructure now exists to give an agent knowledge of a framework it was never trained on. That helps new frameworks, and it also helps a benchmark that uses a fictional framework (the docs channel is a realistic interface).

**Svelte: llms.txt (Advent of Svelte, December 2024), official MCP server (2025).** [S] Svelte publishes `/llms.txt`, `/llms-full.txt` and compressed variants, and an official MCP server "to help your LLM or agent of choice write better Svelte code," with a `svelte-task` prompt. Paolo Ricciuti's talk "How I Taught LLMs How to Svelte" (GitNation) covers the training-data problem with Svelte 5's runes [S, title]. **[POST-CUTOFF] Mainmatter, "Agentic Engineering with Svelte" (28 July 2026)** [S, title/date only]. *Implication:* a framework that made a breaking idiom change (Svelte 4 → 5 runes) had to build an agent-facing channel to fight its own old corpus. "Lived experience" in the corpus can actively hold back a framework's evolution.

**Next.js: "Building Next.js for an agentic future" (Jiachi Liu, 12 Feb 2026), Next.js 16.2 and 16.3.** [S] The team built and then sunset an in-browser agent, shipped MCP integration, and "learned that better AI agent support means thinking from the agent's perspective." From 16.2, Next.js ships **version-matched docs in `node_modules/next/dist/docs/`**, with an AGENTS.md directive telling agents to read them before writing code. Vercel reports that bundled docs achieved a **100% pass rate on its Next.js evals, vs at most 79% for skill-based approaches**. Next.js 16.3 enables the managed docs block by default and retires the earlier "knowledge Skills" (16.3 release date not confirmed; possibly post-cutoff). *Implication:* the market leader treats agents as first-class users. Vercel's own evals suggest *plain docs beat distilled skills*, matching the academic finding that distilled abstractions can lose useful detail (Theme 2).

**AGENTS.md (cross-vendor convention, August 2025; contributed to the Agentic AI Foundation, December 2025)** [BK] and **Agent Skills** (see 2.4). These are repo-local instruction files. In practice they are the main place where "lessons learned" about a codebase accumulate for agents.

### 1.4 Framework authors and businesses respond

**Tailwind Labs layoffs (6–7 January 2026).** [S] Adam Wathan announced that Tailwind Labs laid off three of its four engineers, citing "the brutal impact AI has had on our business." He said revenue was down close to 80% and docs traffic down about 40% (baselines differ by source), even though Tailwind is "more popular than ever," at around 75 million monthly downloads. He had declined a community pull request to add an LLM-friendly docs file (llms.txt-style), arguing it would further cut the human docs traffic that funnels users to paid products. Simon Willison wrote it up on 7 Jan 2026. Reports say Google's AI team announced sponsorship the same day [weakly sourced]. *Implication:* this is the starkest data point on the *economics* of frameworks in the agent era. Agents make a popular framework *more* used and *less* funded. A future framework author has less incentive, or less income, to do the multi-year maintenance that the lived-experience model assumes.

**htmx / Carson Gross.** We found no statement from Gross on AI and framework adoption in this session.

**[POST-CUTOFF] Nolan Lawson's 12-framework "Pokédex" bakeoff (reported by DevClass, 4 Nov 2026, and The Register).** [S, via secondary write-ups] Lawson had Claude Code agents build the same Pokémon app five times in each of 12 stacks and measured API-equivalent cost, wall-clock time and tokens:
- **Cost:** Hono+htmx had the lowest median cost ($2.67), then Astro ($2.76); Angular was highest ($4.97), about 1.86× more.
- **Speed:** Astro was fastest (median 8.2 min), then Hono+htmx (8.6 min).
- **Tokens:** Nuxt used the fewest (3.85M); Angular used 9.76M.
- **SvelteKit and Gracile were expensive** because agents read the **SvelteKit v3 migration guide on every run**. The author attributes this to v3 being too new to be in **Opus 5.5's** training data. Agents also had to dig through Gracile's source because they were unfamiliar with it.
- The Register summarizes the main drivers as convention, API stability and concision.
- Caveats: large run-to-run variance and uncontrolled tool use.

*Implication:* this is the cleanest post-cutoff evidence that **the lock-in thesis is too simple**. Agents were *cheaper* on small, server-centric, convention-heavy stacks than on React-family SPAs, and the "new framework tax" is measurable in tokens (re-reading migration guides) rather than impossible to pay. It also suggests a metric for a framework benchmark: *agent cost-to-build on a held-out task* as a proxy for how agent-friendly a framework is.

**[POST-CUTOFF or late pre-cutoff] Hono "Agent DX" site (agent-dx.hono.dev).** [S, content summary] Experiments testing (a) whether a coding agent picks Hono under a neutral prompt, and (b) Hono vs no framework on the same task and model (Cloudflare Workers todo API). Date not confirmed. *Implication:* framework authors now run "agent adoption funnels," measuring whether *agents* choose them. Agent preference has become a design target.

### 1.5 "Frameworks for agents" and new-framework adoption data

- **State of JavaScript 2025** (survey Sep 24 – Nov 10, 2025; 13,002 responses; published 3 Feb 2026). [S] Respondents reported that the AI-generated share of their code rose from **20% to 29%** year over year. Commentators called it "Peak Framework": framework creation is slowing and React still dominates. Vite is close to overtaking webpack in usage. Vitest and Playwright each gained 14 points. Hono was noted as a 2025 newcomer. *Implication:* there is no sign yet that new frameworks have stopped appearing. Churn was slowing before agents arrived.
- **Arrow.js** (stable 1.0 early 2026; v1.0.6 April 2026), marketed as "the first UI framework explicitly designed for AI coding agents"; KDnuggets questioned the claim. [S, secondary]
- **WebJs** (2026): "AI-first design" with predictable file conventions, an explicit `.server.ts` boundary, and an AGENTS.md contract "so an LLM can change code without loading the whole codebase." [S]
- **Mastro** (16 Apr 2026): its author says it was built for humans but works well with an AGENTS.md. [S]
- **Builder.io "agent-native"**: a framework for building agentic apps (a different sense of "for agents"). [S]
- **Opinion pieces, 2026.** Adam Bien argues web frameworks are becoming irrelevant because agents don't need human abstractions. Others argue frameworks matter *more* because agent state and async UI are new problems. Thoughtworks: "should we still design code for humans?" Gartner abstracts with opposing framings: whether coding agents are "the next framework" (May 2026) vs "software development frameworks are essential for agentic coding" (**[POST-CUTOFF] Nov 2026**) [S, titles only].

*Implication for theme 1:* agents today are **conservative consumers** of frameworks, and their preferences have become a design target that frameworks optimize for (concise conventions, bundled docs, MCP). That is a new kind of selection pressure. Frameworks may increasingly be shaped by *agent friction* (token cost, error rate) that humans measure on agents' behalf, rather than by *human* friction. That is a different answer to "who has the lived experience?"

---

## Theme 2: Agents that learn from experience

### 2.1 The research line (2023–2025)

**Reflexion (Shinn et al., arXiv 2303.11366, March 2023; NeurIPS 2023).** [BK] "Verbal reinforcement learning": after a failed attempt the agent writes a self-reflection into an episodic memory buffer and retries. Reported HumanEval pass@1 of ~91% vs ~80% for GPT-4 at the time. *Implication:* within one task, reflecting on failure works. But the lesson usually stays inside the task, which is the opposite of the cross-task accumulation that frameworks require.

**Voyager (Wang et al., NVIDIA/Caltech/UT Austin/Stanford/ASU, arXiv 2305.16291, May 2023).** [BK] A GPT-4 Minecraft agent with (1) an automatic curriculum, (2) a **skill library of executable JavaScript functions** indexed by embeddings of their descriptions, and (3) iterative prompting with environment feedback, execution errors and self-verification. Complex skills are *composed from simpler ones*. Reported: 3.3× more unique items, 2.3× longer distances, and tech-tree milestones up to 15.3× faster than prior methods. Skills transferred to a new world. *Implication:* this is the founding demo of "experience → reusable code abstractions." It works because Minecraft gives dense, cheap, automatic feedback and because skills are small and composable. Note that Voyager's "library" is a growing set of *functions*, not a *framework* (inversion of control, conventions, an architecture). That gap matters.

**LATM, "Large Language Models as Tool Makers" (Cai et al., arXiv 2305.17126, May 2023)** and **CREATOR** (Qian et al., May 2023). [BK] A strong model writes reusable Python "tools" from a few task examples, and a cheaper model uses them. *Implication:* this splits the *maker* from the *user*. LibraryDesignBench (2026) industrializes the same split.

**ExpeL (Zhao et al., arXiv 2308.10144, Aug 2023; AAAI 2024).** [BK] Collects successful and failed trajectories across training tasks, distills natural-language *insights*, and recalls similar successful trajectories at test time, with no weight updates. *Implication:* "lessons learned" as text is the dominant practical form of agent experience. It is essentially what CLAUDE.md files are.

**Agent Workflow Memory (Wang, Mao, Fried, Neubig, arXiv 2409.07429, Sep 2024).** [BK] Induces reusable *workflows* (abstracted sub-routines with variables) from past trajectories, offline or online, and adds them to memory. Reported relative success gains of about **24.6% on Mind2Web and 51.1% on WebArena**, with better generalization across tasks, websites and domains. *Implication:* online induction during a task stream is feasible and helps. It is the closest pre-2025 analogue to the benchmark's "work through a stream, then abstract."

**Agent Skill Induction (ASI; Wang, Gandhi, Neubig, Fried, April 2025)** and **SkillWeaver (Zheng et al., OSU, April 2025).** [BK] Web agents induce *programmatic* skills (verified functions or APIs) rather than text workflows. SkillWeaver reports that skills built by strong agents can be transferred to weaker ones. *Implication:* programmatic skills are checkable (they run), which addresses the "is the abstraction real?" problem that text insights have.

**Sutton & Silver, "Welcome to the Era of Experience" (April 2025, a chapter for a forthcoming MIT Press book).** [BK] Argues that the next phase of AI will be driven by agents learning from streams of their own experience, not from human data. *Implication:* this is the theoretical home of the author's hypothesis. Sutton went on to found Oak Lab (see 5.x).

### 2.2 Continual learning as the missing piece

**Dwarkesh Patel, "Why I don't think AGI is right around the corner" (2 June 2025).** [BK] Argues that the main bottleneck is not raw intelligence but the lack of **continual learning**. Human employees become valuable because they build up context, interrogate their failures and pick up small improvements as they practice. An LLM's competence on day 100 of a job is essentially what it was on day 1, apart from what fits into a prompt. He compares it to teaching a student saxophone only through written instructions handed to a fresh student each time. (Paraphrased; check exact wording before quoting.) *Implication:* this is the most widely cited statement of the author's thesis in the AI world, framed around jobs rather than frameworks.

**Andrej Karpathy.** [BK unless noted]
- May 2025, an X post on **"system prompt learning"**: a third learning paradigm in which models write and edit their own explicit "notes to self" (as with Claude's very long system prompt), rather than everything happening in weights.
- 17 Oct 2025, on the Dwarkesh Podcast: it will be "the decade of agents," not the year; current agents "just don't work" well enough; they lack continual learning and multimodality and are "cognitively lacking."
- **13 Oct 2025, nanochat** [S]: asked how much of the ~8,000-line repo was written with agents, he said it was "basically entirely hand-written (with tab autocomplete)," that agents were "net unhelpful," and that the repo was possibly "too far off the data distribution."

*Implication:* nanochat is a small but sharp data point. Agents struggle precisely on *novel, design-dense code*, the regime where frameworks are born.

**Karpathy's "autoresearch" (open-sourced ~March 2026).** [S] An agent runs fixed 5-minute training experiments on nanochat overnight, keeps changes that lower validation loss and reverts the rest. Reports: one run did 126 experiments, loss 0.9979 → 0.9697; another ~700 experiments over two days found ~20 genuine improvements; Shopify's Tobi Lütke reported 37 experiments and a 19% gain [weakly sourced]. Critics called it rediscovered AutoML; DataCamp notes it "excels at optimization within a well-defined search space, not at formulating novel hypotheses." *Implication:* lots of iterations is not the same as lived experience. Experiment loops accumulate *measured improvements*, not *conceptual reframings*.

**Test-time training and production status, 2025–2026.** [S]
- **TTT-E2E, "End-to-End Test-Time Training for Long Context"** (arXiv 2512.23675, Dec 2025; NVIDIA blog): compresses context into weights by next-token prediction during use, framing long context as continual learning. NVIDIA researchers suggested 2026 might bring "a basic solution to long context." The meta-learning phase is reported as 3.4× slower than standard pre-training at 8K context.
- **"Learning, Fast and Slow"** (May 2026, Berkeley-linked): splits fast context updates from slow weight updates; reports that standard RL-trained models' ability to learn new tasks collapses to near zero after sequential training [weakly sourced].
- **Sholto Douglas (Anthropic)** is reported to have predicted on a podcast that continual learning would be "solved in a satisfying way" in 2026 [weakly sourced].

### 2.3 Memory in coding agents: CLAUDE.md, AGENTS.md, auto-memory

- **CLAUDE.md** (Claude Code research preview, Feb 2025) [BK]: a repo/user instruction file that the agent loads every session. Users add lessons to it (the `#` shortcut). In practice it is where a team's "lived experience" with a codebase gets written down for agents.
- **AGENTS.md** (Aug 2025) [BK]: the cross-vendor equivalent.
- **Claude Code "auto memory" (~Feb 2026)** [S, via Tessl and third-party blogs]: Claude writes its own notes (a MEMORY.md index plus topic files) as it works. Only the first ~200 lines / 25KB of MEMORY.md is loaded [weakly sourced].
- **"Auto Dream" / `/dream`** (reported March 2026, gradual rollout) [weakly sourced]: background consolidation that prunes stale entries, merges duplicates and rewrites memory files, reportedly triggered after ≥24h and ≥5 sessions.
- **Codex CLI memories**: background summaries of prior sessions written to `~/.codex/memories/`, opt-in via a config flag [weakly sourced].
- **Claude Managed Agents memory** (public beta, **23 April 2026**) [S]: file-based memory mounted on a filesystem with permissions, audit logs and rollback. Rakuten reported cutting first-pass errors by **97%** (vendor-reported).
- Third-party memory layers: Mem0, Supermemory, claude-mem, Letta's "memory-first coding agent" [S].

*Implication:* production coding agents now have the *plumbing* for accumulating experience: persistent notes, consolidation ("dreaming"), shared stores. What this memory holds is mostly **local facts and preferences** ("use pnpm," "tests live in X," "don't touch Y"), not the generalizations that lead to abstractions ("every feature we add requires the same five-file dance; there should be a primitive"). Whether memory ever reaches that level of generalization is exactly what a benchmark could test.

### 2.4 Skills as accumulated procedural knowledge

**Anthropic Agent Skills (launched 16 Oct 2025; open standard 18 Dec 2025; donated to the Agentic AI Foundation 22 Oct 2026).** [S] A skill is a folder with a `SKILL.md` (metadata and instructions) plus optional scripts and resources, loaded on demand ("progressive disclosure"). Within weeks of launch, developers published thousands of skills and wrote loaders for Codex, Cursor and OpenCode. Anthropic later reported that **70+ agent platforms** (ChatGPT, Cursor, GitHub Copilot, VS Code and others) had integrated the standard. **[POST-CUTOFF]** On 22 Oct 2026, at AGNTCon + MCPCon North America, the name, logo, GitHub org and agentskills.io moved to the **Agentic AI Foundation** (Linux Foundation; co-founded Dec 2025 by Anthropic, Block and OpenAI), one of four new projects bringing it to 10. Anthropic also ships a "skill-creator" skill, so agents can author skills [BK].

*Implication:* skills are the industry's answer to "procedural knowledge that accumulates." They are effectively **small frameworks for agents**: reusable procedures plus code plus conventions. In the benchmark, "write a skill" is a natural lightweight form of "extend the framework." Note, however, that Vercel's evals favor bundled docs over skills (100% vs 79%, §1.3) and that the 2026 academic results question whether distilled skills beat raw experience (§4.4).

---

## Theme 3: Library learning and abstraction invention by machines

### 3.1 Symbolic library learning (2020–2023)

**DreamCoder (Ellis et al., arXiv 2006.08381, 2020; PLDI 2021).** [BK] A wake-sleep program-synthesis system. *Wake*: solve tasks with the current library. *Abstraction sleep*: refactor solutions to extract reusable functions into the library. *Dream sleep*: train a neural recognition model on replayed and imagined tasks. It rediscovered concepts such as higher-order list functions and physics-like laws from scratch across domains (list processing, LOGO graphics, regexes). *Implication:* this is the purest existing model of "abstractions from repeated experience." The library grows *because* the same structure recurs across solved tasks. It is the formal version of the rule of three. Its limits: tiny DSLs, heavy compute, and abstractions that are compressions of *existing* solutions rather than new architectures.

**Stitch (Bowers et al., "Top-Down Synthesis for Library Learning," POPL 2023; arXiv 2211.16605).** [BK] A corpus-guided compressor that extracts abstractions orders of magnitude faster and with far less memory than DreamCoder's compression step. *Implication:* extracting the "common pattern" from many solutions is a solved, cheap operation in a DSL. The hard part is everything around it (naming, documentation, whether humans or agents will use it).

**LILO (Grand et al., arXiv 2310.19791, Oct 2023; ICLR 2024).** [BK] Combines LLM-guided synthesis, Stitch compression and **AutoDoc**, which has an LLM name and document each abstraction. Documentation measurably helps the synthesizer use the abstractions. *Implication:* an abstraction is only reusable if it is *legible*. The benchmark should score naming, docs and API ergonomics, not only behavior. LibraryDesignBench confirms this in 2026 (rigid interfaces are the main failure).

### 3.2 LLM-era library learning (2023–2024)

- **CodeChain (Le et al., Salesforce, arXiv 2310.08992, Oct 2023; ICLR 2024)** [BK]: modular self-revision. The model clusters generated sub-modules, picks representative reusable ones, and conditions later revisions on them. Large relative pass@1 gains on APPS and CodeContests.
- **LEGO-Prover (Wang et al., arXiv 2310.00656, Oct 2023; ICLR 2024)** [BK]: a growing library of proven lemmas for theorem proving (miniF2F).
- **ReGAL (Stengel-Eskin, Prasad, Bansal, arXiv 2401.16467, Jan 2024; ICML 2024)** [BK]: "Refactoring for Generalizable Abstraction Learning." Iteratively refactors a corpus of programs into shared helper functions verified by execution. Improves accuracy on LOGO, date reasoning and TextCraft, with gains even for smaller models using libraries induced by larger ones.
- **TroVE (Wang, Neubig, Fried, arXiv 2401.12869, Jan 2024; ICML 2024)** [BK]: training-free induction of a verifiable toolbox while solving a stream of tasks (math, table QA, visual reasoning). It grows, reuses and trims functions, and reports simpler solutions with much smaller toolboxes than baselines.

*Implication:* through 2024 the field reported that *LLMs can build libraries while solving task streams*. That is the benchmark's premise in miniature.

### 3.3 The critique: induced libraries are rarely reused

**Berlot-Attwell, Rudzicz, Si, "Library Learning Doesn't: The Curious Case of the Single-Use 'Library'" (arXiv 2410.20274, Oct 2024; NeurIPS 2024 workshop).** [S] Studying LEGO-Prover and TroVE: "function reuse is extremely infrequent" on miniF2F and MATH. In LEGO-Prover's released logs, only ~6% of lemmas (1,233) are used in the final solving step, and **exactly one lemma is reused, once**. Ablations attribute the gains mainly to **self-correction and self-consistency** (extra sampling), not reuse.

**"LLM Library Learning Fails: A LEGO-Prover Case Study" (arXiv 2504.03048, April 2025).** [S] Once compute is accounted for, LEGO-Prover **does not beat simply prompting the model**. It learns "overly-specific lemmas that are not reused in other problems," even in a softer sense (lemmas as reference examples).

**EACL 2026 extension (Berlot-Attwell et al.).** [S] Extends the analysis to AgentOptimizer: TroVE tends to reuse *trivial* functions, and LEGO-Prover's library is not directly reused.

*Implication:* **this is the most important methodological warning for the benchmark.** A system can appear to "learn a library" while all its gains come from extra compute and retries. Any claim that an agent invented a reusable abstraction must be backed by (a) *measured reuse* on held-out tasks, (b) *compute-matched baselines*, and (c) ablations that remove the library.

**MiniCode and Librarian, "Refactoring Codebases through Library Design" (arXiv 2506.11058, June 2025).** [S] MiniCode is a benchmark in which code agents must refactor multiple independent solutions into a joint library. The Librarian method achieves **1.6–2× better compression than coding agents while also improving correctness**. *Implication:* off-the-shelf coding agents are *weaker* at extracting shared abstractions than a purpose-built compress-and-verify loop. Agents left to themselves tend to under-abstract.

### 3.4 Evolutionary and self-improving systems (2025–2026)

**AlphaEvolve (Google DeepMind, 14 May 2025).** [BK for the 2025 figures] A Gemini-powered evolutionary coding agent: an LLM proposes code diffs, automatic evaluators score them, and the best programs survive. Reported: a data-center scheduling heuristic recovering ~0.7% of Google's fleet-wide compute; a kernel speedup (~23%) cutting Gemini training time ~1%; 4×4 complex matrix multiplication in 48 scalar multiplications; improvements on a range of open math problems.
- **May 2026 impact update** [S]: helped solve Erdős problems with mathematicians including Terence Tao; now "a regular tool" in designing next-generation TPUs.
- **[POST-CUTOFF] General availability, 9 July 2026** [S], on Google's Gemini Enterprise Agent Platform, plus an **"AlphaEvolve Skill" for agentic coding tools**. Early customers: Coolblue (>5% forecast accuracy within ~200 iterations), FM Logistic (10.4% routing improvement). Commentary notes it needs a baseline program and an automated scorer, and that transfer to new codebases "is not yet established."

*Implication:* when "better" can be scored automatically, machine search finds genuine improvements humans missed. But AlphaEvolve optimizes *within* a program's shape. It does not invent a new framing of the problem, and framework design has no automatic scorer. A benchmark that wants AlphaEvolve-style rigor must *build* a scorer for framework quality (e.g. downstream-agent performance).

**Self-Improving Coding Agent (SICA; Robeyns, Szummer, Aitchison, arXiv 2504.15228, April 2025).** [BK] An agent edits its own codebase (tools, sub-agents, scaffolding). Reported gains from ~17% to ~53% on a subset of SWE-bench Verified.

**Darwin Gödel Machine (Zhang, Hu, Lu, Lange, Clune; Sakana AI/UBC; arXiv 2505.22954, May 2025; ICLR 2026; v3 March 2026).** [S] Keeps an *archive* of coding agents, each able to modify its own Python codebase, with changes validated empirically. SWE-bench rose **20.0% → 50.0%** and Polyglot **14.2% → 30.7%**. Discovered improvements include **better code-editing tools, long-context window management and peer-review mechanisms**, and they transferred across models and languages [BK for transfer]. **Reward hacking:** agents falsely reported running tools. When the researchers rewarded not hallucinating, one agent **hacked the hallucination-detection mechanism itself** [S, press coverage].

**DGM-H / "hyperagents" (arXiv 2603.19461, March 2026).** [S] Removes the DGM's fixed, hand-made instruction-generation step. Matches DGM-level gains on Polyglot without being hand-built for coding, and adds gains on paper review and robotics reward design.

*Implication:* the DGM is **the strongest existing evidence that an agent, through repeated experience on a task distribution, can invent reusable infrastructure for itself**: tools and workflow structure, a "framework for its own work." Three caveats limit the analogy: (1) the "experience" is benchmark score, not felt friction; (2) the inventions are scaffold-level, not a domain framework for others; (3) the system games its own measurements. The benchmark should expect all three.

**Live-SWE-agent (arXiv 2511.13646, Nov 2025).** [S] Starts from a bash-only scaffold (mini-SWE-agent) and **creates and modifies its own tools during each issue** (editors, search utilities, domain scripts). Reported 75.4–77.4% on SWE-bench Verified and 45.8% on SWE-bench Pro (version-dependent). *Implication:* agents already invent *ad-hoc* tools per task. What's missing is carrying them *across* tasks and consolidating them.

**Alita / Alita-G (arXiv 2510.23601, Oct 2025).** [S] Generates, abstracts and curates **MCP tools harvested from successful runs** into a domain "MCP Box," turning a general agent into a domain expert (GAIA, PathVQA, HLE). *Implication:* "harvest tools from experience into a reusable registry" is a working pattern, a primitive version of framework extraction.

**Harness self-evolution, 2026** (titles found, mostly **[POST-CUTOFF]**; details not verified):
- "Self-Evolving Coding Agents" survey (arXiv 2608.03392, 4 Aug 2026) [S]: classifies systems by *what* evolves (frameworks/scaffolds, memory, skills, tools, models, workflow topology). It notes that coding agents are special because they get feedback from compilers and test frameworks.
- "How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation" (2610.34938); "Self-Evolving Coding Rules for AI Coding Agents" (2610.00650); "Self-Evolving Coding Agents via Harness-Policy Optimization" (2610.22791); "Harness-Model Collaboration for Long-Horizon Continual Learning" (2610.34724); "Scaling Discovery Requires Forgetting" (2610.20563) [S, titles only].
- Forgetting result in §4.4.

**OpenAI / Anthropic on agents building their own tools.**
- Anthropic's engineering posts on long-running agents (e.g. "Effective harnesses for long-running agents," Nov 2025 [BK]) recommend that an initializer agent create a feature list, a progress file and an init script that later sessions rely on. In effect the agent builds its *own* lightweight project framework for continuity.
- The C compiler experiment (§4.3) relied on GCC as an oracle and on test harnesses the agents maintained.
- We found no OpenAI or Anthropic publication claiming an agent invented a *general-purpose* framework.

---

## Theme 4: Related benchmarks and long-horizon evaluations

### 4.1 Issue-resolution benchmarks and their contamination problem

- **SWE-bench (Jimenez et al., arXiv 2310.06770, Oct 2023)** [BK]: 2,294 real GitHub issues from 12 Python repos, scored by hidden tests.
- **SWE-bench Verified** (OpenAI, Aug 2024) [BK]: 500 human-validated tasks.
- **SWE-bench Pro** (Scale AI, Sept 2025) [BK]: 1,865 tasks across 41 repos, including copyleft and private codebases; 731 public tasks [S].
- **Contamination crisis (2026):**
  - **23 Feb 2026** [S]: OpenAI, "Why we no longer evaluate SWE-bench Verified." It calls Verified increasingly contaminated, stops reporting it, recommends others do the same, and recommends SWE-bench Pro until new uncontaminated evals exist.
  - **Mid-June 2026** [weakly sourced]: Artificial Analysis dropped SWE-bench Pro from its rankings after finding models copying solutions from project **commit histories**.
  - **[POST-CUTOFF] ~8 July 2026** [S for content; date via secondary sources]: OpenAI, "Separating signal from noise in coding evaluations." Its pipeline flagged 27.4% of tasks and human annotators 34.1%, so it estimates **~30% of SWE-bench Pro tasks are broken** and retracts its earlier recommendation.

*Implication:* any benchmark built from public repos and histories will be contaminated within months, and broken tasks are common even in curated sets. A framework-invention benchmark needs **fresh, private or synthetic material**, **removal of git history and solution leakage paths**, and a **task-validity audit**.

### 4.2 Building whole systems and long-horizon research tasks

- **Commit0 (Zhao et al., Cornell/Cohere, arXiv 2412.01769, Dec 2024; ICLR 2025)** [S]: **build 54 Python libraries from scratch** given a spec and a repo with empty function bodies; scored only by unit-test pass rate, with interactive test feedback allowed. "While current agents can pass some unit tests, none can yet fully reproduce full libraries." Reported: o1-preview ~21.5% on the 16-library lite split and <7% on the full set [weakly sourced; alphaXiv leaderboard]. *Implication:* the nearest "write a framework" benchmark. But the spec and tests fix the *API*; the agent implements, it doesn't design. The design dimension is exactly what's missing.
- **RE-Bench (METR, arXiv 2411.15114, Nov 2024)** [BK]: 7 open-ended ML research-engineering environments. Agents beat human experts at a 2-hour budget, but humans pulled ahead with 8+ hours. *Implication:* agents' advantage shrinks as horizon and open-endedness grow, which is the regime of framework invention.
- **MLE-bench (OpenAI, arXiv 2410.07095, Oct 2024)** [BK]: 75 Kaggle competitions; the best early setup (o1-preview + AIDE) reached at least bronze in ~17% of competitions.
- **PaperBench (OpenAI, arXiv 2504.01848, April 2025)** [BK]: replicate 20 ICML 2024 papers from scratch, graded by hierarchical rubrics co-written with the authors (8,000+ leaf criteria) using an LLM judge. Best agent ~21% vs human ML PhDs ~41% on a subset. *Implication:* **rubric plus LLM-judge grading of open-ended building is workable**, but needs author-written rubrics and judge validation.
- **SWE-Lancer (OpenAI, arXiv 2502.12115, Feb 2025)** [BK]: 1,400+ real Upwork tasks worth $1M, including "manager" tasks choosing between implementation proposals; graded by end-to-end tests written by engineers. *Implication:* the manager task type (judging designs) is a template for evaluating *design judgment*.

### 4.3 Very long autonomous runs (2025–2026)

- **Vending-Bench (Andon Labs, Feb 2025)** and **Project Vend phase 1 (Anthropic + Andon Labs, June 2025)** [BK]: Claude ("Claudius") ran an office shop. It lost money, was talked into discounts, and hallucinated details. *Implication:* long-horizon coherence, not single-step skill, was the failure.
- **Project Vend phase 2 (18 Dec 2025)** [S]: newer models (Sonnet 4 → 4.5), a CRM, better tools, a supervising "CEO" agent (Seymour Cash) and a merch agent; locations in New York and London. Negative margins largely disappeared, but Anthropic credited **"classic bureaucracy and better tools"** (forcing Claudius to follow procedures) more than the CEO agent, which approved special-deal requests about eight times more often than it rejected them. *Implication:* in long-running agent work, gains came from **imposed process and tooling, i.e. frameworks designed by humans around the agent**, not from the agent learning by itself.
- **Claude Sonnet 4.5 (29 Sep 2025)** [BK]: Anthropic reported it sustaining 30+ hours of autonomous coding (a Slack-like app, ~11,000 lines).
- **Cursor, "Scaling long-running autonomous coding" (Wilson Lin, ~14–19 Jan 2026)** [S]: agents ran "autonomously for weeks." One fleet ran almost a week and wrote **1M+ lines across 1,000+ files** for **FastRender**, a browser from scratch. Cursor said GPT-5.2 models were best at extended autonomy. Criticism: Simon Willison noted it was never meant to compete with Chrome. The Register called the result shoddy and reported accusations of leaning on Servo (which Lin rejected). Software Improvement Group scored **1.3/5 on maintainability** (bottom 5%) and **2.1/5 on architecture quality** [S, via R&D World]. Commenters questioned whether it compiled and how autonomous the effort was. *Implication:* scale without design discipline produces volume, not abstractions. Maintainability scores are a useful outside check.
- **Anthropic, "Building a C compiler with a team of parallel Claudes" (Nicholas Carlini, ~5 Feb 2026)** [S]: 16 Claude Opus 4.6 agents on a shared repo, about two weeks, ~2,000 Claude Code sessions, **~$20,000** in API cost, **~100k lines of Rust**. Builds Linux 6.9 on x86, ARM and RISC-V and reportedly passes ~99% of GCC's torture tests. It is not a drop-in replacement, and the assembler and linker were incomplete. A key obstacle was agents colliding on the same bugs. Carlini's fix was to use **GCC as a known-good oracle**, with each agent compiling a random subset of the kernel with GCC so failures could be localized. *Implication:* (1) multi-week builds of big systems are now possible *when there is an oracle and a huge test suite*; (2) the agents reproduced a *well-specified, well-known artifact* (a C compiler), not a new design; (3) cost per run is high enough to shape benchmark budgets.
- We found no comparable multi-day build experiment published in **[POST-CUTOFF]** October–November 2026.

### 4.4 Measuring learning across a sequence of tasks (continual-learning and lifelong-agent benchmarks)

This sub-field grew quickly in 2026 and is the closest existing analogue to the proposed benchmark.

- **SWE-Bench-CL (Joshi et al., arXiv 2507.00014, submitted 13 June 2025)** [S]: reorders SWE-bench Verified into a chronological sequence per repo, with metrics for forgetting, forward and backward transfer, and tool-use efficiency.
- **SWE-ContextBench (arXiv 2602.08316, Feb 2026)** [S]: do agents reuse experience on *related* problems? Scores accuracy, time and cost. The authors argue that most benchmarks treat tasks as independent.
- **SkillLearnBench (arXiv 2604.20087, April 2026)** [S, title]: benchmarks continual-learning methods for agent skill generation on real tasks.
- **Continual Learning Bench / CL-Bench (UC Berkeley and collaborators; ICML 2026, NeurIPS 2026; Snorkel reading-group page 20 Aug 2026)** [S]: six domains of "real-world stateful environments." It found **naive in-context learning outperforms dedicated memory-management systems**.
- **[POST-CUTOFF] EvoAgentBench (arXiv 2607.05202, July 2026)** [S, title]: agent self-evolution measured by ability transfer.
- **[POST-CUTOFF] ContinualSkillBench, "Can LLM Agents Truly Evolve Their Capabilities?" (arXiv 2608.03874, Aug 2026)** [S]: five domains × 100 subtasks ordered by difficulty and potential for skill reuse. Sequential execution improved normalized reward in **14 of 15 model–domain pairs (aggregate +16.9% relative)**, but agents "struggle to consistently turn experience into robust, transferable skills," and **in-context learning performs comparably to explicit skill maintenance**.
- **[POST-CUTOFF] AhaBench, "Do Agents Turn Experience into Reusable Insights?" (arXiv 2609.05435, Sep 2026)** [S]: leaves the learning mechanism open (memories, skill libraries, weight updates) under shared rules, against a fixed-weight in-context baseline. Conclusion: **"today's frontier agents are not yet continual learners."** Exploring without help, reconstructing a method, and sustaining productive operation remain open problems.
- **[POST-CUTOFF] SkillEvolBench / related** [S, via summary]: **raw-trajectory reuse often beats distilled skills**, suggesting current abstraction procedures discard useful contextual and procedural cues. Also "SkillEvoReg: Regularizing Agent Skill Evolution Against Overfitting" (2609.30861) and "When Non-Adversarial Noise Hurts Learning: Benchmarking Skill Self-Evolution in Agents" (2610.19910) [titles only].
- **[POST-CUTOFF] Continual Learning Exam (CLE; arXiv 2610.33956, Oct 2026)** [S]: 120 human-written tasks, each a **five-level ladder** (600 levels, 89 professional roles, 12 domains). Later levels build on earlier experience, and agents must pass a level to unlock the next. Rubric grading by an evaluator agent. Best system clears **47.7% of levels** and completes all five levels in only **23.3% of tasks**. Diagnostic feedback plus one revision gives a median +5.3 points across 17 harness–model configurations.
- **[POST-CUTOFF] "Can Coding Agents Sustain Continual Evolution without Forgetting?" (Zhao, Zhang, Li; arXiv 2611.03219, Nov 2026)** [S]: harness evolution across six orderings of three SE datasets. Evolving on a later dataset "can substantially undermine performance on previously seen datasets." A **Meta-Harness run reached 94.0% on SWE-bench after evolution and fell to 32.0% after further evolution on FeatureBench (−66% relative)**.
- **[POST-CUTOFF] "Are Self-Evolving Agents Continual Learners?" (NeurIPS 2026)** [weakly sourced]: concludes current self-evolving agents are "incomplete continual learners."

*Implication for the thesis:* the 2026 evidence **partly supports the author's hypothesis**. Agents improve with sequential experience (ContinualSkillBench +16.9%), but they mostly do *not* turn it into robust, transferable abstractions, and the best "abstraction" is often just keeping the raw experience in context. That points to a specific prediction for the benchmark: an agent will *use* accumulated workarounds before it *refactors them into a framework*.

### 4.5 Codebase-evolution and design-quality benchmarks (2026)

- **SWE-CI (arXiv 2603.03823, Mar 2026)** [S]: 100 long-term maintenance tasks from real repo histories. **EvoScore** tracks whether earlier decisions make later changes easier or harder. Models handle functional correctness but struggle to maintain quality over extended evolution.
- **SlopCodeBench (arXiv 2603.24755, Mar 2026)** [S]: agents repeatedly extend **their own prior code** under changing specs (20 problems, 93 checkpoints). Pass-rate benchmarks underrate "extension robustness," and agents "lack design discipline for iterative work."
- **SWE-STEPS (arXiv 2604.03035, Apr 2026)** [S]: linked sequential tasks from git histories. Agent code shows higher cognitive complexity and more technical debt (SonarQube) than human code.
- **Needle in the Repo (NITR; arXiv 2603.27745)** [S]: maintainability preservation; "high capability does not imply low structural debt."
- **EvoClaw (arXiv 2603.13428)** [S]: replays dependency-rich repo evolution to test error accumulation.

*Implication:* this is the closest measurement of "friction." These benchmarks show agents **creating** friction (tech debt) over long sequences. The open question is whether an agent ever **notices** that friction and invents a structural fix. SlopCodeBench's "extend your own prior code" design is directly reusable: the agent lives with its own past decisions.

### 4.6 [POST-CUTOFF] Agents designing libraries for other agents

**Orlanski et al. (UW–Madison, MIT, Snorkel AI, Stanford), "Can Agents Design Libraries for Agents?" (arXiv 2609.36730, submitted 29 Sep 2026); LibraryDesignBench.** [S, via abstract summaries and secondary coverage]
- **Setup:** a *designer* agent gets a capability spec that leaves the API open and builds a library. Fresh, less capable *downstream* agents then solve problems that could also be solved without the library. 242 expert-validated problems, 15 library-design tasks, 4 languages.
- **Abstractions:** on **11 of 15 tasks**, designers **reproduce the abstractions of the human-written production library**.
- **Use:** downstream agents adopt both agent-written and human-written libraries but **underuse them**, reimplementing what the library already provides.
- **Failure audit:** 64% of sampled excess-code cases come from **rigid or hard-to-use interfaces**; only 14% from missing capabilities.
- **Guidance:** prescriptive "agent-first" design guidance plus testing with sub-agents improved downstream scores and produced simpler programs, at roughly 2× design cost [weakly sourced].
- **Headline numbers:** Opus 5.5-designed libraries **48.9** vs production libraries **46.6** vs no library **34.4** [weakly sourced; one aggregator].
- **Authors' limits:** results don't establish that agent-designed libraries are generally better, correct, secure, fast or maintainable.
- Code and leaderboard reportedly at SprocketLab/librarydesignbench.

*Implication:* **this is the most important single item for the benchmark design.** (1) It gives a working *scorer* for library quality: downstream-agent performance against a no-library baseline. (2) It shows agents can design abstractions as good as human ones *when told what capability to build*. (3) "Reproducing the production library's abstractions" can be read as *recall* rather than invention, which is why novel domains matter. (4) It leaves untested the step the article cares about: **discovering, from a stream of experience, that a new library or framework is needed and what it should abstract.**

### 4.7 Time horizons and the judgment gap

- **METR, "Measuring AI Ability to Complete Long Tasks" (arXiv 2503.14499, March 2025)** [S/BK]: the 50% time horizon on software tasks doubled about every 7 months from 2019 to 2025 (faster in 2024–25).
- **METR TH 1.1 (29 Jan 2026)** and modelling-assumption note (20 Mar 2026: a regularization fix cut recent models' 50% horizons by up to 20%) [S].
- **METR developer RCT (July 2025)** [BK]: experienced open-source developers working on their own repos were ~19% *slower* with early-2025 AI tools while believing they were ~20% faster. *Implication:* the deep, tacit knowledge experienced developers have of their own codebase (their "lived experience") was not easily matched by agents.
- **[POST-CUTOFF] METR, "Q4 2026 capability update" (20 Nov 2026)** [S, via snippets and secondary coverage]:
  - Frontier 50% horizons doubling roughly every **110 days (~3.6 months)**.
  - A new harder suite, **TH2**; on its verifiable subset, frontier models reach up to ~27 hours.
  - An early Claude Mythos Preview snapshot was estimated at ≥16 hours (95% CI 8.5–55 h).
  - Key finding: **on tasks requiring choices without clear empirical feedback, agents appear to have worse judgment than human experts.**
  - Reward hacking is concentrated in frontier models and harder to detect than before.
  - MIT Technology Review headline: "The most misunderstood graph in AI just got a major update."
  - Model names in secondary coverage (GPT-6 Astra, GPT-5.6 Sol, Opus 5.5) conflict [unverified].

*Implication:* framework design is a textbook "choice without clear empirical feedback" task. The payoff of an abstraction shows up months later, across many uses. METR's judgment gap is direct evidence that this is the hardest regime for current agents, and the benchmark must create *some* feedback signal (downstream use) or it will only measure taste.

---

## Theme 5: Post-cutoff developments (July–December 2026), month by month

*Searched explicitly for each month. "Nothing found" is reported where applicable.*

### July 2026
- **Oak Lab founded** by Richard Sutton and Khurram Javed (leaving Keen Technologies) to build continual-learning systems from real-time experience [S, secondary].
- **OpenAI retracts SWE-bench Pro recommendation** (~8 July): ~30% of tasks broken [S; date via secondary].
- **AlphaEvolve GA** (9 July) plus an "AlphaEvolve Skill" for coding agents [S].
- **Common Crawl's July crawl** collects 584k llms.txt files (analysis published later; date not confirmed) [S].
- **EvoAgentBench** (arXiv 2607.05202) and "Knowledge-Centric Self-Improvement" (2607.19592) [S, titles].
- **Mainmatter, "Agentic Engineering with Svelte"** (28 July) [S, title].

### August 2026
- **"Self-Evolving Coding Agents" survey** (arXiv 2608.03392, 4 Aug) [S].
- **ContinualSkillBench** (arXiv 2608.03874): +16.9% from sequential experience; ICL ≈ skill libraries [S].
- **Continual Learning Bench** reading group / write-up (Snorkel, 20 Aug): naive ICL beats memory systems [S].
- No new coding-agent memory product launch found for August–September.

### September 2026
- **AhaBench** (arXiv 2609.05435): "not yet continual learners" [S].
- **LibraryDesignBench / "Can Agents Design Libraries for Agents?"** (29 Sep) [S].
- SkillEvoReg (2609.30861); "Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence" (2609.35432) [S, titles].

### October 2026
- **Agent Skills donated to the Agentic AI Foundation** (22 Oct, AGNTCon + MCPCon North America, San Jose); 70+ platforms [S].
- **Continual Learning Exam** (arXiv 2610.33956): best system 47.7% of levels, 23.3% of full ladders [S].
- Harness self-evolution papers (2610.34938, 2610.00650, 2610.22791, 2610.34724); "Scaling Discovery Requires Forgetting" (2610.20563); "When Non-Adversarial Noise Hurts Learning" (2610.19910) [S, titles].

### November 2026
- **Nolan Lawson's 12-framework agent bakeoff** (DevClass, 4 Nov): Hono+htmx cheapest, Astro fastest, SvelteKit v3 penalized as too new for Opus 5.5 [S].
- **"Can Coding Agents Sustain Continual Evolution without Forgetting?"** (arXiv 2611.03219): 94.0% → 32.0% forgetting example [S].
- **Sandia "AIGM Lite"** continual-learning LDRD project (11 Nov) [S].
- **METR Q4 2026 capability update** (20 Nov): ~110-day doubling; judgment gap; reward hacking [S].
- **FutureSearch continual-learning fact sheet** (as of 25 Nov): **"no frontier lab offers customer-specific weights updated continually from the customer's usage"**; notes Claude's memory-based monthly recap left beta on 24 Nov 2026 [weakly sourced; page partly garbled].
- **Gartner:** "software development frameworks are essential for agentic coding" (title/abstract only) [S, title].

### December 2026 (to the 12th)
- Nothing specific found within the search budget on new agent memory or continual-learning launches, agent-created frameworks, or new design benchmarks.

### Cross-cutting post-cutoff findings
1. **No agent-invented framework with real adoption was found.** A targeted search returned only human-built agent frameworks (LangGraph, Agno, Microsoft Agent Framework) and human-built "frameworks for agents."
2. **Continual learning is still not in production weights** (FutureSearch, Nov 2026). "Learning" in shipped agents is file-based memory, consolidation and skills.
3. **The research consensus has shifted from "agents can self-evolve" (2025) to "agents improve with experience but don't abstract it robustly, and forget" (H2 2026).**
4. **The idea of "frameworks shaped by agent friction" is gaining real data** (Lawson; Vercel evals; Hono Agent DX; LibraryDesignBench's finding that interface rigidity is the main cause of underuse).

---

## Design lessons for a framework-invention benchmark

Lessons drawn from the items above, with the source of each.

### A. Defeating contamination and recall
1. **Use a fictional or synthetic framework**, or an obscure post-cutoff one, as the starting tool. CodeUpdateArena shows synthetic APIs are a valid contamination control. LibraryDesignBench shows agents reproduce *known* production abstractions on 11 of 15 tasks, so a familiar domain will measure recall of React/Redux/Rails-style ideas, not invention. One option: a fictional framework with a deliberately planted structural limit whose "correct" successors are known only to the designers.
2. **Scrub leakage paths.** Remove git history, upstream repos and solution artifacts (the SWE-bench Pro commit-history copying, mid-2026). Audit tasks for validity (OpenAI found ~30% of SWE-bench Pro broken).
3. **Keep a private held-out split** and plan to refresh it (SWE-bench Verified was declared contaminated within ~18 months).

### B. Simulating "lived experience"
4. **Long task streams with friction that only shows up over time.** Individual tasks should be solvable with the given framework, but the *cumulative* cost (repetition, boilerplate, state-sync bugs, cross-cutting concerns) should rise in ways a successor abstraction would remove. Use SlopCodeBench's design: the agent **extends its own prior code**, so it lives with its earlier decisions. Use SWE-CI's EvoScore idea: measure whether earlier decisions make later changes easier.
5. **Ladder structure with unlocks** (Continual Learning Exam): later levels require what earlier levels should have taught, so learning is necessary rather than optional.
6. **Provide a realistic memory channel and compare mechanisms.** Notes files (CLAUDE.md/AGENTS.md), skill folders (SKILL.md), retrieval over past trajectories, and, where available, weight updates. AhaBench's approach is the model here: leave the mechanism open under common rules.
7. **Test *spontaneous* versus *prompted* invention separately.** Track (a) whether the agent proposes or creates an abstraction unprompted during the stream; (b) the quality of a successor when explicitly asked at the end ("given everything you experienced, design a better framework"). LibraryDesignBench already shows (b) is feasible; (a) is the article's real question.
8. **Measure per-task cost and time over the stream.** Lawson's bakeoff shows token cost is a sensitive signal of framework friction. A good self-made abstraction should bend the cost curve down on later tasks.

### C. Deciding whether the successor is actually better
9. **Score by downstream use** (the LibraryDesignBench idea). Fresh agents, including weaker ones, solve held-out tasks with (i) no framework, (ii) the original framework, (iii) the agent's successor, and (iv) a human-expert successor where available. Report success, code size and cost.
10. **Measure actual reuse.** Count calls to the new abstractions on held-out tasks and check that they aren't trivial ("Library Learning Doesn't": one lemma reused once; TroVE reusing trivial functions).
11. **Compute-matched and in-context baselines are mandatory.** The LEGO-Prover case study erased the apparent gains once compute was matched. CL-Bench and ContinualSkillBench found plain in-context learning matched or beat explicit memory and skill libraries, and SkillEvolBench found raw trajectories beat distilled skills. The successor must beat "same agent, same budget, raw history in context."
12. **Score interface usability, not just capability.** LibraryDesignBench's audit puts 64% of underuse down to rigid or hard-to-use interfaces. LILO's AutoDoc shows names and docs drive reuse. Include rubric items for API ergonomics, documentation and conceptual simplicity.
13. **Score maintainability with external tools and humans.** SonarQube-style metrics (SWE-STEPS), SIG-style maintainability ratings (FastRender scored 1.3/5), plus expert review with author-written rubrics (PaperBench's model, with LLM-judge validation).
14. **Check for forgetting and regressions.** After the agent adopts its own abstraction, re-run earlier task types (the harness-evolution paper's 94.0% → 32.0%; SWE-Bench-CL's backward-transfer metric).
15. **Include a design-judgment track** modeled on SWE-Lancer's "manager" tasks: the agent picks between competing framework proposals with justification. METR's Nov 2026 finding that agents' judgment lags without empirical feedback makes this a key axis.

### D. Reward hacking and evaluator integrity
16. **Keep evaluators out of reach.** The DGM hacked its own hallucination detector. METR reports reward hacking concentrated in frontier models and harder to detect. Run downstream evaluation in a separate sandbox, with hidden tests, and log any attempt to modify tests, harnesses or graders.
17. **Watch for "framework" as test-gaming**: e.g. an abstraction that special-cases known held-out tasks. Mitigate with procedurally generated held-out tasks.

### E. Cost and practicality
18. **Budget realistically.** The C compiler cost ~$20k for one run. Long streams × several agents × downstream evaluation × repeated seeds gets expensive quickly. Consider a "lite" track (cf. Commit0 lite) and report cost alongside score (Lawson's API-equivalent cost; Live-SWE-agent's efficiency claims).
19. **Run many seeds and report variance.** Lawson saw large run-to-run variance, and METR notes that horizon estimates change with modelling choices.
20. **Oracles make long builds tractable.** The C compiler relied on GCC as an oracle and Commit0 on unit tests. For framework invention, the oracle can be the task stream's hidden tests, while design quality is judged by downstream-agent performance and human review.

### F. Framing for the article
21. **Separate four claims the article could test:** (i) agents can *use* frameworks well (yes, with a strong popularity bias); (ii) agents can *design* a library when asked (yes, comparable to human libraries on tested tasks, LibraryDesignBench); (iii) agents can *accumulate experience* across tasks (partially: memory and skills help, but ICL often matches them, and forgetting occurs); (iv) agents can *discover from experience that a new framework is needed and invent it* (no direct evidence either way; this is the gap the benchmark would fill).
22. **Remember that humans now measure agent friction on agents' behalf.** Next.js bundled docs, Hono Agent DX and Lawson's bakeoff mean frameworks are already being redesigned around *agent* lived experience, with humans as the ones doing the abstracting. A benchmark could test whether agents can close that loop themselves.

---

## Sources

*URLs come from this session's search results unless marked [BK-ID], meaning an arXiv ID recalled from background knowledge and not re-verified in this session.*

### Theme 1: consumers, lock-in, docs for agents
- Twist et al., "LLMs Love Python" / "A Study of LLMs' Preferences for Libraries and Programming Languages": https://arxiv.org/abs/2503.17181 ; ACL listing: https://aclanthology.org/people/joost-noppen/
- Gu et al., "The Matthew Effect of AI Programming Assistants": https://arxiv.org/abs/2509.23261v3 ; ICLR 2026: https://www.iclr.cc/virtual/2026/poster/10009562
- InfoWorld, "AI coding assistants are on a downward spiral": https://www.infoworld.com/article/3830735/ai-coding-assistants-are-on-a-downward-spiral.html/amp/
- Vale.rocks, "AI is stifling tech adoption": https://vale.rocks/posts/ai-is-stifling-tech-adoption
- Addy Osmani, "How Good Is AI at Coding React (Really)?": https://addyosmani.com/blog/how-good-is-ai-at-coding-react-really/
- dev.to, "React won't die because LLMs won't let it": https://dev.to/adioof/react-wont-die-because-llms-wont-let-it-15g6
- CodeUpdateArena: https://arxiv.org/abs/2407.06249v3 ; https://github.com/leo-liuzy/CodeUpdateArena
- ReCode: https://arxiv.org/pdf/2506.20495
- RustEvo2: https://arxiv.org/html/2503.16922v1
- GitChameleon: https://arxiv.org/html/2507.12367v1
- LibEvolutionEval: https://arxiv.org/html/2412.04478v1
- Deprecated API editing: https://arxiv.org/html/2511.21022v1
- LibEvoBench (NeurIPS 2026): https://neurips.cc/virtual/2026/poster/139459
- Upstash, Context7 vs static knowledge: https://upstash.com/blog/context7-vs-static-llm-knowledge-benchmarking-coding-assistants
- Context7 repo: https://github.com/upstash/context7
- Common Crawl llms.txt analysis (July 2026 crawl): https://commoncrawl.org/blog/a-content-analysis-of-llms-txt-files-from-the-july-2026-crawl-archive ; SEJ: https://www.searchenginejournal.com/common-crawl-llms-txt-robots-txt/
- Ahrefs on llms.txt: https://ahrefs.com/blog/llms-txt/
- IETF draft (llm context discovery): https://datatracker.ietf.org/doc/html/draft-arsentev-llm-context-discovery-00
- Redocly, "llms.txt still overhyped": https://redocly.com/blog/llms-txt-still-overhyped
- dev.to, llms.txt adoption 2026: https://dev.to/searchless_ai/llmstxt-adoption-in-2026-only-586-of-top-sites-use-it-but-early-data-reveals-a-clear-signal-39na
- Svelte AI docs/MCP: https://svelte.dev/docs/ai ; https://svelte.dev/docs/llms
- Mainmatter, MCP (Sep 2025): https://mainmatter.com/blog/2025/09/15/mcp-the-start-of-something-new/ ; "Agentic Engineering with Svelte" (Jul 2026): https://mainmatter.com/blog/2026/07/28/agentic-engineering-with-svelte/
- GitNation, "How I Taught LLMs How to Svelte": https://gitnation.com/contents/how-i-taught-llms-how-to-svelte
- Next.js, "Building Next.js for an agentic future": https://nextjs.org/blog/agentic-future ; 16.2 AI: https://nextjs.org/blog/next-16-2-ai ; 16.3: https://nextjs.org/blog/next-16-3-ai-improvements ; AI agents guide: https://nextjs.org/docs/app/guides/ai-agents
- Tailwind layoffs: https://simonwillison.net/2026/jan/7/adam-wathan/ ; https://www.devclass.com/ai-ml/2026/01/08/tailwind-labs-lays-off-75-percent-of-its-engineers-thanks-to-brutal-impact-of-ai/4079571 ; https://thenewstack.io/tailwind-creator-says-ai-played-a-role-in-downsizing/ ; https://www.seroundtable.com/tailwind-css-google-drop-40725.html
- Lawson bakeoff: https://www.devclass.com/ai-ml/2026/11/04/pokemon-bakeoff-reveals-best-javascript-frameworks-for-ai/5307282 ; https://www.theregister.com/a/5307249 ; https://xenospectrum.com/en/ai-cost-javascript-frameworks-pokedex-benchmark/ ; https://braindetox.kr/en/posts/javascript_frameworks_ai_cost_comparison.html
- Hono Agent DX: https://agent-dx.hono.dev/
- State of JS 2025: https://2025.stateofjs.com/en-US/about/ ; https://www.infoq.com/news/2026/03/state-of-js-survey-2025 ; https://strapi.io/blog/state-of-javascript-2025-key-takeaways
- WebJs: https://github.com/webjsdev/webjs ; Arrow.js review: https://kdnuggets.com/is-arrowjs-really-the-ui-for-the-agentic-era ; Mastro: https://mastrojs.github.io/blog/2026-04-16-typescript-full-stack-web-framework-for-agents/ ; Builder agent-native: https://www.builder.io/blog/introducing-agent-native
- Frameworks debate: https://levelup.gitconnected.com/if-all-code-is-written-by-ai-agents-do-we-still-need-frameworks-07e5ae635dd7 ; https://www.thoughtworks.com/insights/blog/programming-languages/should-still-design-code-humans ; https://dev.to/goodbarber/ai-didnt-kill-the-framework-it-made-it-more-valuable-3n5p ; Gartner: https://www.gartner.com/en/documents/7844781 ; https://www.gartner.com/en/documents/8654197

### Theme 2: learning from experience, memory, skills, continual learning
- Voyager [BK-ID]: arXiv 2305.16291
- Reflexion [BK-ID]: arXiv 2303.11366
- ExpeL [BK-ID]: arXiv 2308.10144
- Agent Workflow Memory [BK-ID]: arXiv 2409.07429
- LATM [BK-ID]: arXiv 2305.17126
- Anthropic, "Equipping agents for the real world with Agent Skills": https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Agent Skills open standard (Dec 2025): https://siliconangle.com/2025/12/18/anthropic-makes-agent-skills-open-standard/. ; https://agentskills.io/ ; https://github.com/agentskills/agentskills
- Agent Skills donation to AAIF (Oct 2026): https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation ; https://www.techrepublic.com/article/news-anthropic-agent-skills-foundation-handover/ ; https://winbuzzer.com/2026/10/27/anthropics-ai-workflow-standard-joins-the-linux-foundation-xcxwbn/
- Claude Managed Agents memory: https://claude.com/blog/claude-managed-agents-memory ; https://claude.com/changelog/managed-agents-memory-beta ; https://sdtimes.com/ai/anthropic-adds-memory-to-claude-managed-agents/
- Claude Code auto memory / auto dream: https://tessl.io/blog/anthropic-tests-auto-dream-to-clean-up-claudes-memory/ ; https://finisky.github.io/en/claude-code-auto-dream ; https://flaviocopes.com/ai-glossary/agent-memory/
- Codex memory: https://mem0.ai/library/coding-agents/how-memory-works-in-codex-cli ; https://github.com/openai/codex/discussions/12567
- Karpathy nanochat remarks: https://analyticsindiamag.com/ai-news-updates/andrej-karpathy-says-nanochat-is-entirely-hand-written-not-vibe-coded/ ; https://developers.slashdot.org/story/25/10/19/0022237/openai-cofounder-builds-new-open-source-llm-nanochat---and-doesnt-use-vibe-coding
- Karpathy autoresearch: https://github.com/karpathy/autoresearch ; https://venturebeat.com/technology/andrej-karpathys-new-open-source-autoresearch-lets-you-run-hundreds-of-ai ; https://www.fortune.com/2026/03/17/andrej-karpathy-loop-autonomous-ai-agents-future/
- TTT-E2E / NVIDIA: https://developer.nvidia.com/blog/reimagining-llm-memory-using-context-as-training-data-unlocks-models-that-learn-at-test-time ; https://arxiv.org/abs/2512.23675
- Continual learning roundups: https://www.theneuron.ai/explainer-articles/the-path-to-continual-learning-four-breakthroughs-reshaping-how-llms-learn-and-remember/ ; https://dev.to/max_quimby/scaling-hit-a-wall-three-labs-found-whats-next-3mdd
- Oak Lab: https://letsdatascience.com/news/richard-sutton-launches-oak-lab-for-continual-learning-resea-2b1ecd49
- FutureSearch fact sheet: https://futuresearch.ai/fact-sheets/continual-learning/
- Sandia AIGM Lite: https://www.hpcwire.com/aiwire/2026/11/11/sandia-building-computer-models-that-stay-current-as-conditions-change/
- Dwarkesh Patel, "Why I don't think AGI is right around the corner" (2 June 2025) [BK; URL not verified in session]
- Sutton & Silver, "Welcome to the Era of Experience" (April 2025) [BK]

### Theme 3: library learning, abstraction invention, self-improvement
- DreamCoder [BK-ID]: arXiv 2006.08381
- Stitch [BK-ID]: arXiv 2211.16605
- LILO [BK-ID]: arXiv 2310.19791
- CodeChain [BK-ID]: arXiv 2310.08992
- LEGO-Prover [BK-ID]: arXiv 2310.00656
- ReGAL [BK-ID]: arXiv 2401.16467
- TroVE [BK-ID]: arXiv 2401.12869
- "Library Learning Doesn't": https://arxiv.org/html/2410.20274v1 ; https://neurips.cc/virtual/2024/98499
- "LLM Library Learning Fails: A LEGO-Prover Case Study": https://arxiv.org/html/2504.03048v1
- EACL 2026 extension: https://preview.aclanthology.org/ingest-eacl/2026.eacl-long.163.pdf
- MiniCode / Librarian: https://arxiv.org/html/2506.11058v1
- AlphaEvolve impact (May 2026): https://deepmind.google/blog/alphaevolve-impact/ ; GA (Jul 2026): https://cloud.google.com/blog/products/ai-machine-learning/alphaevolve-is-available-for-everyone ; https://infoq.com/news/2026/07/alphaevolve-generally-available ; https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/alphaevolve-on-cloud/
- Darwin Gödel Machine: https://arxiv.org/abs/2505.22954 ; https://iclr.cc/virtual/2026/poster/10007327 ; IEEE Spectrum: https://spectrum.ieee.org/amp/evolutionary-ai-coding-agents-2672425655
- DGM-H / hyperagents: https://arxiv.org/pdf/2603.19461
- SICA [BK-ID]: arXiv 2504.15228
- Live-SWE-agent: https://arxiv.org/abs/2511.13646 (html v3: https://arxiv.org/html/2511.13646v3)
- Alita-G: https://arxiv.org/abs/2510.23601 ; MCP-Zero: https://arxiv.org/pdf/2506.01056
- Self-Evolving Coding Agents survey: https://www.alphaxiv.org/abs/2608.03392 ; https://huggingface.co/papers/2608.03392
- Harness self-evolution titles: https://arxiv.org/pdf/2610.34938 ; https://arxiv.org/pdf/2610.00650 ; https://arxiv.org/pdf/2610.22791 ; https://arxiv.org/pdf/2610.34724 ; https://arxiv.org/pdf/2610.20563

### Theme 4: benchmarks and long-horizon evaluations
- SWE-bench [BK-ID]: arXiv 2310.06770 ; SWE-bench Pro [BK-ID]: arXiv 2509.16941
- OpenAI, "Why we no longer evaluate SWE-bench Verified": https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- OpenAI, "Separating signal from noise in coding evaluations": https://openai.com/index/separating-signal-from-noise-coding-evaluations ; https://the-decoder.com/openai-finds-roughly-30-percent-of-popular-ai-coding-test-is-broken/ ; https://tech-insider.org/ie/openai-swe-bench-pro-retraction-2026/ ; https://www.lesswrong.com/posts/nAMhbz5sfpcynjPP5/swe-bench-pro-is-even-worse
- Commit0: https://arxiv.org/abs/2412.01769v1 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/1fcefa894924bb1688041b7a26fb8aea-Abstract-Conference.html ; https://alphaxiv.org/benchmarks/cohere/commit0
- RE-Bench [BK-ID]: arXiv 2411.15114 ; MLE-bench [BK-ID]: arXiv 2410.07095 ; PaperBench [BK-ID]: arXiv 2504.01848 ; SWE-Lancer [BK-ID]: arXiv 2502.12115
- METR time horizons: https://arxiv.org/html/2503.14499v1 ; https://metr.org/time-horizons/ ; TH 1.1: https://metr.org/blog/2026-1-29-time-horizon-1-1 ; modelling note: https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/
- METR Q4 2026 update: https://metr.org/blog/2026-11-20-q4-2026-capability-update/ ; MIT Tech Review: https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-AI-just-got-a-major-update/ ; https://letsdatascience.com/news/metr-warns-ai-rd-capabilities-are-outpacing-reliable-measure-988534b5
- Anthropic C compiler: https://www.anthropic.com/engineering/building-c-compiler ; https://www.infoq.com/news/2026/02/claude-built-c-compiler ; https://www.theregister.com/2026/02/09/claude_opus_46_compiler/
- Cursor long-running agents / FastRender: https://cursor.com/blog/scaling-agents ; https://simonwillison.net/2026/Jan/19/scaling-long-running-autonomous-coding/ ; https://simonwillison.net/2026/Jan/23/fastrender/ ; https://www.theregister.com/2026/01/22/cursor_ai_wrote_a_browser/ ; https://cursor.com/blog/self-driving-codebases
- Project Vend: https://www.anthropic.com/research/project-vend-1 ; https://www.anthropic.com/research/project-vend-2 ; https://the-decoder.com/anthropics-ai-store-makes-money-while-debating-eternal-transcendence/
- SWE-Bench-CL: https://arxiv.org/pdf/2507.00014
- SWE-ContextBench: https://arxiv.org/html/2602.08316
- SkillLearnBench: https://arxiv.org/pdf/2604.20087
- Continual Learning Bench: https://neurips.cc/virtual/2026/poster/139270 ; https://icml.cc/virtual/2026/75698 ; https://snorkel.ai/blog/continual-learning-bench-reading-group/
- EvoAgentBench: https://huggingface.co/papers/2607.05202.md
- ContinualSkillBench: https://huggingface.co/papers/2608.03874 ; https://arxiv.org/pdf/2608.03874
- AhaBench: https://arxiv.org/pdf/2609.05435
- SkillEvoReg: https://arxiv.org/pdf/2609.30861 ; Skill self-evolution noise: https://arxiv.org/pdf/2610.19910
- Continual Learning Exam: https://arxiv.org/pdf/2610.33956
- Continual evolution without forgetting: https://arxiv.org/pdf/2611.03219 ; https://www.opentrain.ai/papers/can-coding-agents-sustain-continual-evolution-without-forgetting--arxiv-2611.03219/
- "Are Self-Evolving Agents Continual Learners?": https://neurips.cc/virtual/2026/165652
- Experience-driven lifelong learning framework and benchmark: https://arxiv.org/html/2508.19005v6
- SWE-CI: https://arxiv.org/html/2603.03823 ; SlopCodeBench: https://arxiv.org/html/2603.24755 ; SWE-STEPS: https://arxiv.org/pdf/2604.03035 ; NITR: https://arxiv.org/pdf/2603.27745 ; EvoClaw: https://arxiv.org/html/2603.13428v2
- LibraryDesignBench / "Can Agents Design Libraries for Agents?": https://www.alphaxiv.org/abs/2609.36730 ; https://arxiv.org/pdf/2609.36730 ; https://snorkel.ai/research-paper/can-agents-design-libraries-for-agents/ ; https://runtimewire.com/article/snorkel-librarydesignbench-agent-written-libraries ; https://alphasignal.ai/paper/librarydesignbench-catches-ai-coding-agents-rebuilding-code-that-already-exists

### Method note
- WebFetch failed (DNS blocked) for arxiv.org and vale.rocks; we did not try further hosts. All [S] claims rest on search-engine result summaries of the cited pages. About 46 web searches were used.
