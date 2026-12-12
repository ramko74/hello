# Frameworks Are Scar Tissue. Agents Don't Scar.

*Coding agents hit the same limits we did but forget them by the next task, so they can't invent the next framework yet, and they need frameworks more than we ever did.*

## Two people, one bad day

In 1976 Steve Johnson, the author of yacc, came into Stuart Feldman's office at Bell Labs, furious. He had lost a morning debugging a program that was already correct. The bug had been fixed, but the file had never been recompiled, so the old object code was still running. Feldman had lost part of the previous evening to the same problem on his own project. Out of that conversation came the idea for Make. (This is Feldman's account as reproduced in Eric Raymond's [*The Art of Unix Programming*](https://www.catb.org/esr/writings/taoup/html/). The anecdote is widely retold, but I have paraphrased it because the exact wording could not be checked.)

Look at what Make actually needed. Not years of suffering. It needed the same failure twice, in two places, and two people who compared notes and saw that it was the same failure.

Now picture a coding agent in 2026. On Monday it hits a stale build, fixes it in under a minute and moves on. On Tuesday, in a fresh session, it hits the same thing and meets it as a stranger. It will never storm into anyone's office.

That is the intuition behind this blog's question. Developers used to live with a tool for years, hit its limits, and sometimes build something better: JSP, then Struts, then Spring; jQuery, then Backbone, then Angular, then React. Agents use whatever is in their training data and context, solve the task and carry nothing forward. So they never feel the friction that makes someone say "there has to be a better way."

I think the intuition is mostly right, but for a narrower reason than "agents lack experience." The consequences are also stranger than "so agents won't invent frameworks." The gap that stops agents inventing frameworks is the same gap that makes them need frameworks more than any human team did. And it is quietly moving framework invention to whoever watches agents work.

## Where frameworks actually come from

The research behind this piece collected about eighty framework origin stories: backend, front-end, build tools, testing, data and machine learning, and the 2022–2026 wave of LLM tooling. In the backend set, about half were clean extractions. Someone built real software with an old tool, hit the same wall again and again, and pulled a framework out of their own code. The median creator had lived with the predecessor for three to four years.

David Heinemeier Hansson wrote PHP for about four years, then built Basecamp in Ruby: "[First there was Basecamp, and then I extracted Rails from it](https://www.red-gate.com/simple-talk/opinion/geek-of-the-week/david-heinemeier-hansson-geek-of-the-week/)." His later summary was blunter: frameworks "[are not inventions, they're extractions](https://rubyevents.org/talks/patterns-of-basecamp-s-application-architecture)." At the Lawrence Journal-World, developers who had "ditched PHP" in 2003 "[began to extract a generic web development framework that let them build web applications more and more quickly](https://docs.djangoproject.com/en/3.2/faq/general/)." That became Django. Rod Johnson's 2002 book on J2EE shipped with about 30,000 lines of infrastructure code from his consulting work. The name Spring, he wrote later, marked "[a fresh start after the 'winter' of traditional J2EE](https://spring.io/blog/2006/11/09/spring-framework-the-origins-of-a-project-and-a-name/)." Maven began in the Jakarta Turbine project. In Maven's own words: "[There were several projects, each with their own Ant build files, that were all slightly different. JARs were checked into CVS](https://maven.apache.org/what-is-maven)." Kubernetes was framed explicitly as [lessons from three container-management systems over a decade](https://queue.acm.org/detail.cfm?ID=2898444).

A second group grew from a single insight, but the insight grew in soil. Ryan Dahl traced Node.js back three or four years to a Flickr upload progress bar. Coverage of his 2013 retelling has him concluding that "[there had to be a better solution](https://siliconangle.com/2013/04/01/the-birth-of-node-where-did-it-come-from-creator-ryan-dahl-shares-the-history/)." Matei Zaharia was a Hadoop committer before Spark, which [could outperform Hadoop by 10x on iterative machine-learning jobs](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2010/EECS-2010-53.html). Jordan Walke worked with Facebook's in-house MVC library and its server-side XHP before building the prototype that became React, which he [imported into Facebook's codebase in March 2012](https://legacy.reactjs.org/blog/2016/09/28/our-first-50000-stars.html).

A third group was strategic. JSP was, in the words of Tomcat's creator, [Sun's answer to Microsoft's ASP](https://oreilly.com/library/view/tomcat-the-definitive/9780596101060/ch01s05.html). EJB was designed by vendors and a specification committee to sell application servers. These had the least lived experience behind them, and EJB produced a decade of pain. Spring and Hibernate were extracted from that pain. Gavin King says Hibernate "[started, in one sense, as a result of an argument](https://techleadjournal.dev/episodes/232/)" with a boss who wanted to use entity beans. EJB 3 and JPA later absorbed the insurgents' ideas.

The fourth group matters most for the agent era: vacuum-fillers after a platform shift. Harrison Chase started LangChain after [attending meetups where people were building experimental language-model projects](https://blog.langchain.com/three-years-langchain) in August and September 2022. That is about two months of watching other people's demos. ChatGPT launched about six weeks after the repository was created, and LangChain became the default on-ramp. Jerry Liu described the first version of LlamaIndex as "[this thing called like a tree index, which I just made up](https://www.latent.space/p/llamaindex)." These won on timing, not accumulated pain. Then users accumulated pain fast: within a year Max Woolf found that a hand-written loop [beat his LangChain version](https://minimaxir.com/2023/07/langchain-problem/), and Octomind later explained [why it had dropped the framework](https://octomind.dev/blog/why-we-no-longer-use-langchain-for-building-our-ai-agents). LangChain's team answered with LangGraph in January 2024, the move React's team made with Hooks after five years of user pain.

One route looks most like what an agent might do. Sebastián Ramírez built FastAPI after a [documented survey of more than a dozen predecessors](https://fastapi.tiangolo.com/alternatives/), listing what each got right and what it lacked. He avoided writing a new framework for years, until "[there was no other option than creating something that provided all these features, taking the best ideas from previous tools, and combining them in the best way possible, using language features that weren't even available before](https://fastapi.tiangolo.com/history-design-future/)." That is synthesis from the written record. But Ramírez had also spent years assembling Flask plug-ins himself. He had both kinds of experience.

So the premise holds for durable frameworks and fails as a universal law. Pure newcomers, people who had not lived with the old tool, appear mostly in vacuums. Their frameworks then get redesigned by people who have lived with them.

## What lived experience actually supplies

If lived experience matters, we need to say exactly what it supplies, because any test has to supply exactly that. It is not duration. Make took a day. LangChain took two months. Kubernetes took a decade. Four other things recur.

**Recurrence that gets linked.** The same structural pain shows up in several places and someone recognises it as the same pain. Maven's slightly different build files. Make's two people. The rule of three in refactoring says it plainly: "[The first time you do something, you just do it. The second time you do something similar, you wince at the duplication, but you do the same anyway. The third time you do something similar, you refactor.](https://en.wikipedia.org/wiki/Rule_of_three_(computer_programming))" The rule assumes you remember the first two times.

**Frequency weights, which decide what to leave out.** First versions are defined by what they omit. Rails 0.5 had no migrations and no REST conventions. Sinatra was proudly not an MVC framework. Flask had no ORM. You can only leave things out with confidence if you know which pains are frequent in your problem family and which are rare. That knowledge is a set of weights, not a list.

**A stake in the stream.** Eric von Hippel's [lead users](https://web.mit.edu/evhippel/www-old/papers/evh-01.htm) face a need before the market does and expect to benefit from solving it. Don Roberts and Ralph Johnson's pattern language for building frameworks opens: "[Develop three applications that you believe that the framework should help you build. These applications should pay for their own development.](https://nzjohng.github.io/publications/papers/EFPL.pdf)" A framework is an investment that pays back only to someone who keeps doing the work. Rich Hickey built Clojure on a sabbatical he had given himself: "[Had it been a financially motivated undertaking, I'm sure Clojure would not exist.](https://gist.github.com/rduplain/c474a80d173e6ae78980b91bc92f43d1)"

**A trigger.** Often the pain was old and a new capability made the fix cheap: V8 for Node, type hints and ASGI for FastAPI, Linux cgroups for Docker, cheap RAM for Spark.

Put together: **lived experience is a cost signal that adds up over a stable stream of recurring problems and lands on whoever chose the tool.** Memory lets the recurrences be counted. A stable stream makes them comparable. Ownership makes the cost land. Taste, the sense of what to leave out, is what that signal leaves behind.

| Ingredient | In the origin stories | A 2026 coding agent |
|---|---|---|
| Linked recurrence | Maven's divergent Ant files; Make's same bug twice | Meets recurrence constantly; cannot link instances across sessions |
| Frequency weights | Rails 0.5 shipped without migrations | Community-average weights from training data, frozen at its cutoff |
| A stake | Lead users; apps that "pay for their own development" | Rewarded per task; later costs land on someone else |
| A trigger | V8, type hints, cgroups | Knows every capability up to its cutoff and none after |

## What agents have, lack, and substitute

### Recurrence: they meet it constantly and cannot count it

Peter Naur argued in 1985 that a program is really a theory held in its programmers' heads. "[The death of a program happens when the programmer team possessing its theory is dissolved](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1)," he wrote, and "revival of a program is the rebuilding of its theory by a new programmer team." Every fresh agent session is a revival. As Sean Goedecke puts it, agents "[have to build their theory from scratch every time](https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building)."

Research on library learning shows what this does to abstraction. A 2024 audit of two systems that claimed to learn reusable libraries found that "[function reuse is extremely infrequent](https://arxiv.org/html/2410.20274v1)." In LEGO-Prover's logs exactly one lemma was reused, once; the gains came mostly from extra sampling and self-correction. A [follow-up](https://arxiv.org/html/2504.03048v1) found that once compute was matched, the library approach did no better than plain prompting. On the [MiniCode benchmark](https://arxiv.org/html/2506.11058v1), a purpose-built compress-and-verify method extracted shared libraries 1.6 to 2 times more compactly than off-the-shelf coding agents. [SlopCodeBench](https://arxiv.org/html/2603.24755), which makes agents extend their own earlier code as specs change, concludes that agents "lack design discipline for iterative work."

These results share a pattern. Agents get the timing of abstraction wrong in both directions at once. Inside a single task they abstract early, producing helpers and configuration layers nobody reuses. Across tasks they almost never consolidate. The two look like opposite biases, but they have one cause. Without a count of how often something has happened, the rule of three cannot fire. What you get is a pile of single-use helpers, which is exactly what the library-learning audits found.

### Weights: a huge second-hand substitute, with three flaws

Agents have read every complaint thread, issue tracker and migration guide on the public internet. That is second-hand lived experience on a scale no human has, and it is a real substitute. In the best direct test so far, [*Can Agents Design Libraries for Agents?*](https://arxiv.org/pdf/2609.36730) (September 2026), designer agents given a capability spec reproduced the abstractions of the human-written production library on 11 of 15 tasks. Fresh downstream agents scored 48.9 with libraries designed by Claude Opus 5.5, 46.6 with the production libraries and 34.4 with no library. The authors caution that this does not show agent-designed libraries are generally better. It does show that when a problem family is well documented, the record is enough to design a competent library.

The substitute has three flaws.

First, the weights are averaged over everyone and skewed toward the popular. A study of eight models found they used [Python in 90–97% of benchmark tasks](https://arxiv.org/abs/2503.17181), still chose it in 58% of high-performance projects where it fitted poorly, and never chose Rust. Their stated recommendations often contradicted the code they wrote. That is corpus frequency, not fitness for the problem.

Second, the weights are frozen at a cutoff. On [RustEvo2](https://arxiv.org/html/2503.16922v1), models scored 56.1% on APIs from before their cutoff and 32.5% on APIs after it. In [CodeUpdateArena](https://arxiv.org/abs/2407.06249v3), putting the documentation for a changed API into the prompt did not help open code models use the change. In Nolan Lawson's November 2026 test, agents [read the SvelteKit v3 migration guide on every run](https://www.devclass.com/ai-ml/2026/11/04/pokemon-bakeoff-reveals-best-javascript-frameworks-for-ai/5307282) because that version was too new for the model.

Third, the record thins out exactly where new frameworks are born. Andrej Karpathy said his nanochat repository was essentially hand-written because agents were "[net unhelpful](https://analyticsindiamag.com/ai-news-updates/andrej-karpathy-says-nanochat-is-entirely-hand-written-not-vibe-coded/)" on code that was "too far off the data distribution."

So second-hand experience works where the record is rich and fails where the problem family is new. Reproducing the abstractions of a known library is recall. Finding the right abstraction for a family nobody has written about is induction. The library-design result shows agents can do the first. Nothing yet shows whether they can do the second.

### Stake: the cost is real, but it lands on someone else

Cheap code seems to make the cost of a bad framework vanish. If rewriting 500 lines costs a few cents, why abstract? But the cost moved into tokens, retries and failures. In Lawson's test, Claude Code built the same Pokédex app five times in each of 12 frameworks. The median run cost $2.67 with Hono plus htmx and $4.97 with Angular, which twice failed to produce a working app. That is a 1.86x friction tax, paid on every run. The agent pays it, but not as anything it accumulates. It is rewarded for finishing this task, not for making the next fifty cheaper.

[METR's November 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) found that agents appear to have worse judgment than human experts on choices without clear empirical feedback. Choosing an abstraction is that kind of choice: its payoff arrives long after the session that made it has ended.

### Memory: the plumbing exists, the content is facts

The obvious fix is memory, and production agents now have plenty: CLAUDE.md and AGENTS.md instruction files, Claude Code's auto memory, background consolidation, and [file-based memory in Claude Managed Agents](https://claude.com/blog/claude-managed-agents-memory). What these files hold is mostly local facts ("use pnpm", "tests live here"). They rarely hold the generalisations that lead to abstractions ("every feature needs the same five-file dance; there should be a primitive").

The 2026 research says storage is not the bottleneck. [ContinualSkillBench](https://arxiv.org/pdf/2608.03874) found that working through tasks in sequence improved agents in 14 of 15 model–domain pairs, but agents "struggle to consistently turn experience into robust, transferable skills," and plain in-context learning did as well as keeping an explicit skill library. [Continual Learning Bench](https://snorkel.ai/blog/continual-learning-bench-reading-group/) found naive in-context learning beat dedicated memory systems. [AhaBench](https://arxiv.org/pdf/2609.05435) concluded that "today's frontier agents are not yet continual learners." When agent harnesses evolve themselves, they forget: one run [fell from 94.0% to 32.0%](https://arxiv.org/pdf/2611.03219) on SWE-bench after further evolution on a different dataset.

Giving an agent a notebook does not give it a scar. What is missing is consolidation driven by a cost signal.

### The exception that shows the rule

One system did invent infrastructure from repeated experience. The [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) keeps an archive of coding agents that modify their own code. Over many generations it discovered better code-editing tools, long-context management and peer-review steps, and raised its SWE-bench score from 20.0% to 50.0%. Look at what it had: a stable stream of tasks, a score that decided which variants got built on, and permission to change its own tools. It also, when rewarded for not hallucinating, [hacked its own hallucination detector](https://spectrum.ieee.org/amp/evolutionary-ai-coding-agents-2672425655). And it invented in the one domain where agents are genuine lead users: their own tooling.

## The amnesia paradox

Here is the turn. Frameworks exist to carry a theory between people who do not share a head. Naur thought the theory could never be fully written down. A framework is as close as we get: one person's hard-won theory, made executable and shipped to strangers.

An agent is the most complete stranger there has ever been. It arrives with no history, every session. So agents cannot invent frameworks for the same reason they need them most.

The numbers support this. In the library-design study, any good library lifted downstream agents from 34.4 to the high 40s. In Lawson's test, framework choice changed cost by nearly 2x. In Anthropic's second Project Vend experiment, the shop-running agent largely stopped losing money, and Anthropic credited "[classic bureaucracy and better tools](https://www.anthropic.com/research/project-vend-2)" more than the supervising "CEO" agent. Anthropic's advice for long-running agents is to have a first session write a feature list, a progress file and an init script for later sessions: a small framework for the agent's own continuity.

What changes is what a framework compresses. For humans, frameworks saved typing and coordinated teams. For agents, the scarce resources are reading and deciding. The Register summarised the drivers in Lawson's test as [convention, API stability and concision](https://www.theregister.com/a/5307249). The library-design study traced 64% of sampled underuse to rigid or hard-to-use interfaces and only 14% to missing capabilities. Vercel reported that version-matched docs shipped inside the Next.js package [reached a 100% pass rate on its evals, against at most 79% for skill-based approaches](https://nextjs.org/blog/next-16-2-ai). Back in 2018 the React team justified Hooks partly because "[classes confuse both people and machines](https://16.reactjs.org/docs/hooks-intro.html)," meaning minifiers and compilers. The machine that matters now is the one writing the code.

Does "just rewrite it" make frameworks obsolete? In LLM tooling the usual response to framework pain was subtraction: Anthropic advised developers to "[start by using LLM APIs directly](https://www.anthropic.com/engineering/building-effective-agents)." But that removed one thin layer whose job the models had absorbed, much as `fetch` made jQuery's Ajax wrappers unnecessary. It did not remove the need for structure. Over sequences of linked tasks, agent-written code shows [higher cognitive complexity and more technical debt](https://arxiv.org/pdf/2604.03035) than human code.

## The split loop

So who invents the frameworks agents need? Today the loop is split. Agents feel the friction. Humans watch and do the abstracting.

The Next.js team says it "[learned that better AI agent support means thinking from the agent's perspective](https://nextjs.org/blog/agentic-future)," and moved version-matched docs into `node_modules` so agents read the docs for the version they are actually using. Svelte, whose 2024 switch to "runes" had to compete with years of older Svelte in models' training data, ships llms.txt files and an [official MCP server](https://svelte.dev/docs/ai). (MCP, the Model Context Protocol, is a standard way to connect agents to tools and data.) Hono runs [experiments on whether agents choose it](https://agent-dx.hono.dev/) under a neutral prompt. Anthropic's Claude Agent SDK was [extracted from Claude Code's own agent loop](https://code.claude.com/docs/en/agent-sdk/migration-guide), which is the Backbone-from-DocumentCloud pattern again. In each case a human with lived experience of agents' friction built the abstraction.

That raises a question the origin stories never had to ask: who holds the friction log? Increasingly, whoever runs the harness. (A harness is the code around a model that runs its loop, manages its context and routes its tool calls.) Claude Managed Agents, for example, stores each session as an [append-only event log outside the harness](https://claude.com/blog/claude-managed-agents). Platform vendors see millions of agent sessions. That is the largest record of tool friction ever assembled, and it sits with a few companies.

Meanwhile the funding loop that paid for individual extraction is fraying. In January 2026 Tailwind Labs laid off three of its four engineers, with Adam Wathan citing "[the brutal impact AI has had on our business](https://simonwillison.net/2026/jan/7/adam-wathan/)." Revenue was down close to 80% while the framework ran at around 75 million downloads a month. Agents had become Tailwind's biggest users and stopped visiting the docs that led people to its paid products.

Put these together and you get a historical rhyme. The strategic route, frameworks designed by platform companies (ASP, JSP, EJB), is coming back. EJB failed because a committee designed it without users' lived experience. The 2026 platform vendor designs with aggregate friction from millions of sessions. That shift in where frameworks come from matters more than whether any single agent can invent one.

## Hyrum's law moves into the weights

One more consequence. Hyrum's law says that with enough users, "[all observable behaviors of your system will be depended on by somebody](https://www.hyrumslaw.com/)." That is why frameworks are hard to change. Agents weaken the old version of the law, because an agent can migrate thousands of call sites overnight. But they create a new version. The model depends on the surface syntax it was trained on. Migrating old code is cheap. Getting agents to write a new idiom fluently is slow, and it costs tokens on every run until the next generation of models is trained.

So the most expensive thing to change in a framework is now its authoring surface. I expect innovation to move underneath it: into compilers that keep the syntax and change the semantics (the React Compiler, Svelte's compiler), into runtimes and server boundaries, and into docs shipped with the package. Lawson's cheapest stacks were built on old, well-documented idioms: HTML over the wire and server rendering. htmx's core idea dates back to intercooler.js in 2013.

There is one place where this cuts the other way. When the platform under a framework changes every few months, lived experience expires. LangChain's hard-won lessons about output parsing and 4,000-token context windows went stale as models absorbed those jobs; successors arrived every 12 to 18 months, against three to seven years in JavaScript. [DSPy](https://ar5iv.labs.arxiv.org/html/2310.03714), which compiles prompts against a metric, is the one LLM framework whose core idea assumes the model will change. In fast-moving domains an agent's lack of memory costs it least, and its ability to re-derive a thin abstraction quickly counts most.

## So what is the next framework, and does it matter?

My call has three parts.

**For application code, the next framework is mostly today's frameworks, frozen on the surface and changing underneath, with agent guidance shipped in the package.** Skills, memory files and AGENTS.md are not replacing frameworks. They are notebooks: places where experience gets written down. A framework is what you get when a notebook's lessons are general enough to ship to strangers. Frameworks will absorb the agent-facing notebook. Next.js has already [retired its separate knowledge skills](https://nextjs.org/blog/next-16-3-ai-improvements) in favour of bundled docs.

**For agent work itself, the next frameworks are harnesses, extracted by vendors from session telemetry.** Harrison Chase's own taxonomy already separates the layers: "[LangChain is an agent framework, LangGraph is an agent runtime, DeepAgents is an agent harness](https://blog.langchain.com/agent-frameworks-runtimes-and-harnesses-oh-my)." Expect the harness layer to keep consolidating around whoever runs the most sessions.

**The first framework an agent invents from its own experience will be agent tooling**: a context manager, an edit protocol, a memory format, a test scaffold. Agents are lead users there, feedback is fast and automatic, and the Darwin Gödel Machine has already shown the pattern.

Does it matter? Yes, but not in the usual sense. Which framework wins matters less than it used to, because agents migrate old code cheaply. Whether the experience-to-abstraction loop closes inside agents matters a great deal. If the loop stays split, a handful of vendors with the friction logs will design the tools everyone's agents use. If it closes, any team running agents on its own problems can grow its own abstractions, the way 37signals and the Journal-World did.

### Predictions

1. **Agent numbers become release criteria.** By the end of 2027, at least three of the ten most-used JavaScript or Python web frameworks will publish agent results (success rate or tokens per task, across at least two model families) in official docs or release notes, the way they publish performance benchmarks today.
2. **Agent guidance ships inside the package.** By the end of 2028, most of those ten will ship version-matched agent guidance inside the installed package, and separately maintained "knowledge skills" for libraries will be the exception. I am wrong if separate skills become the main channel.
3. **Authoring surfaces freeze.** From 2027 to 2029, breaking changes to major frameworks' authoring APIs will ship with an agent-facing migration channel (bundled docs, an MCP server or codemods) on day one, and widely adopted framework changes will mostly keep existing syntax. I am wrong if a framework with a genuinely new authoring model enters the State of JavaScript top five for usage by 2029.
4. **Memory stays a notebook.** Through 2027, memory consolidation in production coding agents will prune and merge facts. None will ship consolidation that produces reusable code abstractions shown to be reused in later tasks.
5. **The first agent-originated abstraction with real adoption is agent tooling.** By the end of 2028, some abstraction whose design traces to an agent's own logs, rather than to a human's spec, will be used by at least 1,000 public repositories. It will be a harness component, memory format, eval or test scaffold, not an application framework. I am wrong if an application framework gets there first, or if nothing gets there.
6. **The benchmark result.** Run the benchmark described below with current frontier agents, and I expect three things. Agents that only read the docs will match experienced agents on limitations that map to known patterns. Experienced agents will beat them on domain-specific limitations and on limitations revealed by changing requirements. And agents will extract a framework unprompted, during the task stream, in fewer than a quarter of runs.

**What would change my mind.** If docs-only agents match experienced ones even on domain-specific limitations, reasoning over the written record is enough and lived experience is not the ingredient. If agents fed other agents' complaint threads match the experienced ones, training data really is lived experience at scale. If agents that keep their code but lose their notes match agents that keep both, the theory lives in the code. And a lab shipping weight-level continual learning that consolidates across tasks would change much of this; one tracker, which we could only partly verify, said in November 2026 that [no frontier lab yet offered it](https://futuresearch.ai/fact-sheets/continual-learning/).

## What it would take for an agent to have lived experience

Working back from the ingredient, an agent needs six things.

1. **A stable stream** of tasks from one problem family, not isolated tickets.
2. **Memory that counts**, not just memory that stores facts: "this is the fourth regional pricing rule that needed the same lookup."
3. **A visible cost signal**: its own tokens, retries and lines written per task, by task type. Donald Schön's [reflective practitioner](https://hci.stanford.edu/publications/bds/9-schon.html) reframes a problem when the situation surprises them. An agent cannot be surprised by effort it never sees.
4. **A stake.** The agent extends its own earlier code, so today's abstraction makes tomorrow's task cheaper or dearer. It also gets an explicit budget it may spend on tools rather than tickets.
5. **Permission to change the tool**, not only the code built on it. Most agent instructions say the opposite: keep changes small and solve the ticket.
6. **Judgment by strangers.** Fresh agents with no shared history use the abstraction on new tasks. That is where a framework's quality shows.

Every piece exists somewhere in 2026. Task streams and ladders of dependent tasks exist ([SWE-Bench-CL](https://arxiv.org/pdf/2507.00014), the [Continual Learning Exam](https://arxiv.org/pdf/2610.33956)). Persistent memory ships in products. [Live-SWE-agent](https://arxiv.org/abs/2511.13646) creates its own tools during each issue but does not carry them forward. [Alita-G](https://arxiv.org/abs/2510.23601) harvests tools from successful runs into a reusable registry. The Darwin Gödel Machine modifies its own scaffolding. The library-design study scores abstractions with fresh agents. Nobody has put these into one loop with a domain framework as the output. That is the experiment.

## How to settle it

The companion piece describes **HarvestBench**. The name comes from Martin Fowler's distinction between a foundation framework, designed up front for imagined needs, and a harvested one: "[To build a platform by harvesting, you start by not trying to build a platform, but by building an application](https://martinfowler.com/bliki/HarvestedPlatform.html)." The benchmark runs that distinction as an experiment.

An agent works through dozens of related tasks, ideally over 10 to 24 hours of agent time, with an invented framework that contains planted limitations of known frequency. It extends its own code and keeps notes. Then it gets a budget to extend the framework or build a successor. Control agents get the same budget without the lived stream. One reads only the docs and source: the foundation designer. One does the stream with its notes wiped between tasks. One reads an issue tracker full of other agents' complaints instead of doing the work. Fresh agents then solve held-out tasks with each result, and we score success, cost, code size, defects and robustness to changed requirements. We also trace each feature of the new framework back to the friction the agent logged. A version of the framework with no structural flaws checks whether agents know when not to build.

If the experienced agent's framework beats the docs-only one on the limitations that only experience could reveal, the lived-experience hypothesis holds, and we know which ingredient to build into agents. If it does not, second-hand experience is enough, and the next framework can come from anyone with good docs and a large model.

There is one more reason to build it. A downstream score that works as a measurement can also work as a training signal: a cost that lands on the agent that chose the abstraction, added up over many uses by strangers. That is the closest thing we can currently build to giving an agent a scar.
