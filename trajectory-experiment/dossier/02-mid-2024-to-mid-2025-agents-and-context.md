# 02 — Mid-2024 to mid-2025: reasoning models, agents, MCP, vibe coding, and the "context engineering" turn

*Period covered: roughly June 2024 to August 2025. Researched on 2026-12-12.*

**Verification key.**
- No tag: the fact or quote was checked against a primary page (mostly anthropic.com) or against several search results that agree.
- **[secondary]**: confirmed only through press coverage or blog summaries, not the original.
- **[unverified]**: from the researcher's training knowledge and not checked during this research. It is probably right but should not be quoted word for word without checking.

**Method limits.** This research hit the shared web-search budget part-way through. During the session WebFetch could reach only anthropic.com: simonwillison.net, cognition.ai, sourcegraph.com, langchain.com, dbreunig.com, openai.com and metr.org were all blocked. Many quotes from those sites are therefore taken from search-result excerpts and marked as such. Every URL below came up in a search result or a successful fetch. Where no URL was found, the entry says so and no link is given.

---

## 1. Period summary

Between mid-2024 and mid-2025 the job of "getting good output from an LLM" stopped being mainly about wording. Four forces did this at the same time.
1. **Reasoning models** (OpenAI o1 in September 2024, o3, DeepSeek R1 in January 2025, then hybrid "thinking" models such as Claude 3.7 Sonnet and Gemini 2.5) did their own step-by-step thinking. The classic prompt-engineering tricks ("think step by step", heavy few-shot examples, elaborate personas) became useless or even harmful. The advice flipped to "write a clear brief and give it all the context."
2. **Agents became real products.** Computer use (Oct 2024), Anthropic's "Building effective agents" (Dec 2024), the Model Context Protocol (Nov 2024, adopted by OpenAI, Google and Microsoft by May 2025), Devin, Cursor's agent mode, Claude Code (Feb/May 2025), OpenAI Codex (Apr/May 2025) and Gemini CLI (June 2025) turned the LLM from a text box into a loop that calls tools, reads files and runs code.
3. **AI coding went mainstream and became the first big money-maker for LLM apps.** Cursor reached a $9.9B valuation and $500M+ annual recurring revenue (ARR) by June 2025. Karpathy named "vibe coding" in February 2025, and CEOs began saying publicly that 25–30% of their code was AI-written (Google, Microsoft) and that it would soon be 90% (Amodei, March 2025).
4. **The labor market turned.** "Prompt engineer" was declared obsolete as a job title (WSJ, around April 2025). CEO memos made AI use mandatory (Shopify, Duolingo) and froze hiring (Salesforce). Entry-level tech hiring fell by about half compared with 2019 (SignalFire, May 2025), and recent computer-science graduates had some of the highest unemployment of any major (NY Fed, 2025).

By June 2025 practitioners needed a new name for what they actually did all day: choosing, retrieving, compressing and arranging everything an agent sees at each step. Tobi Lütke and Andrej Karpathy popularized **"context engineering"** within a single week. The period ends in July–August 2025 with three things pulling against each other:
- a sober counter-signal: the METR randomized trial, in which experienced developers were 19% *slower* with AI while believing they were faster;
- a frantic money signal: the Windsurf saga and Cursor's valuation;
- GPT-5, which OpenAI pitched heavily on agentic coding.

The stage was set for "agentic engineering": the human's job moves from writing code, or even prompts, to designing, supervising and verifying agents.

---

## 2. Chronological timeline

### June 2024

- **2024-06-20 — Claude 3.5 Sonnet released** (with the Artifacts UI). **[unverified date; well known]** It quickly became the developer favorite for code. Cursor and other IDE tools defaulted to it, and many later "vibe coding" accounts name "Sonnet" as the model that made the workflow possible. *Why it mattered then:* it was the first time a mid-priced model was clearly better than GPT-4o at real coding, and that started the coding-tool boom. No URL found during this research.
- **2024-06-24 — Steve Yegge, "The Death of the Junior Developer" (Sourcegraph blog).** Yegge coined **CHOP ("chat-oriented programming")**, a workflow in which an LLM directed by a programmer types most of the code. He argued that the people at risk were juniors, whose routine work LLMs absorb, while seniors become "reviewers" of LLM output. He called it "somewhat speculative" and noted that chat-based programming was barely a month old as a serious practice. Simon Willison linked it on 2024-07-12. *Why it mattered:* it was the first widely shared argument that AI coding would reshape the career ladder from the bottom. https://sourcegraph.com/blog/the-death-of-the-junior-developer ; https://www.simonwillison.net/2024/Jul/12/the-death-of-the-junior-developer **[secondary: summaries only; the full text could not be fetched]**
- **June 2024 — AI Engineer World's Fair (San Francisco).** **[unverified]** The "AI engineer" title, coined by swyx in 2023, consolidated around RAG, evals and agents. (See file 01 for the 2023 origin.)

### July–August 2024

- **2024-07 — Yegge follow-up, "The Death of the Stubborn Developer."** He refined his thesis: the developers at risk are those who refuse CHOP, at any level. https://sourcegraph.com/blog/the-death-of-the-stubborn-developer **[secondary]**
- **2024-07/08 — Open-weight catch-up and cheaper models.** GPT-4o mini (July 18) and Llama 3.1 405B (July 23). **[unverified dates]** Cheap inference made multi-call pipelines and agents affordable.
- **2024-08 — Cursor's viral moment.** Developers on X, including Karpathy, praised Cursor plus Claude 3.5 Sonnet. Anysphere raised a $60M Series A at about a $400M valuation (Aug 2024). **[unverified]** *Why it mattered:* the AI-first IDE replaced the "autocomplete plugin" (Copilot-style) as the new reference point.
- **2024-08 — Amazon's Andy Jassy said Amazon Q had saved "4,500 developer-years" on Java upgrades.** **[unverified]** This was an early example of a CEO putting a number on AI coding productivity.

### September 2024

- **2024-09-05 — Replit Agent launched.** **[unverified]** It was an early "prompt-to-deployed-app" agent for non-programmers.
- **2024-09-12 — OpenAI o1-preview and o1-mini ("Learning to reason with LLMs").** OpenAI said reinforcement learning teaches o1 "to hone its chain of thought and refine the strategies it uses," recognizing and fixing its own mistakes. https://openai.com/index/learning-to-reason-with-llms/
  - **Prompting advice that came with it.** OpenAI's API documentation told developers that these models "perform best with straightforward prompts." It said techniques such as few-shot prompting or instructing the model "may not enhance performance and can sometimes hinder it." Developers were told to keep prompts "simple and direct" and to avoid telling the model to "think step by step," because it already reasons internally. **[secondary: quoted by VentureBeat]** https://venturebeat.com/ai/how-to-prompt-on-openai-o1/
  - Cognition reportedly found that asking o1 to "think out loud" *hurt* performance. **[secondary]** https://venturebeat.com/business/do-new-ai-reasoning-models-require-new-approaches-to-prompting
  - *Why it mattered:* this was the first official instruction from a frontier lab to *stop* doing the most famous prompt-engineering technique. It started the "don't over-prompt reasoning models" line of advice.
- **2024-09 — Salesforce launched Agentforce at Dreamforce.** Benioff began positioning "digital labor" against Microsoft Copilot. **[unverified]**

### October 2024

- **2024-10-22 — Anthropic released computer use (public beta), an upgraded Claude 3.5 Sonnet ("3.5 Sonnet new"), and announced Claude 3.5 Haiku.**
  - Anthropic called computer use "experimental—at times cumbersome and error-prone." It said it was "teaching it general computer skills" rather than building task-specific tools, and it expected "the capability to improve rapidly over time."
  - OSWorld score: 14.9% in the screenshot-only category, against 7.8% for the next-best system (22.0% with more steps).
  - The new Sonnet reached 49.0% on SWE-bench Verified, up from 33.4%.
  - Early testers included Asana, Canva, Cognition, DoorDash, Replit and The Browser Company.
  - https://www.anthropic.com/news/3-5-models-and-computer-use ; https://techcrunch.com/2024/10/22/anthropics-new-ai-can-control-your-pc
  - *Why it mattered:* it made concrete the idea of agents acting in software built for humans. The SWE-bench jump also fed the coding-agent race.
- **2024-10-29 — Sundar Pichai on Alphabet's Q3 call:** "Today, more than a quarter of all new code at Google is generated by AI, then reviewed and accepted by engineers." He added that this helps "our engineers do more and move faster." This became the first big "X% of code" statistic. https://fortune.com/2024/10/30/googles-code-ai-sundar-pichai/ ; https://entrepreneur.com/business-news/google-recruits-ai-to-write-25-of-its-code-earnings-call/482167
- **2024-10 — Bolt.new (StackBlitz) launched.** It became one of the fastest-growing "prompt to app" products. **[unverified]**
- **2024-10-29 — GitHub Universe: Copilot became multi-model (Claude 3.5 Sonnet, Gemini).** **[unverified]** GitHub's own tool now offered rival labs' models, a sign that the model was becoming swappable while the workflow became the product.

### November 2024

- **2024-11 — Codeium launched the Windsurf Editor**, an "agentic IDE" with its "Cascade" agent. **[unverified date: mid-Nov 2024]**
- **2024-11 — Ethan Mollick, "Getting started with AI: Good enough prompting."** He argued that "prompt engineering" implies a settled science when researchers still debate the basics. His most important advice was simply to use the AI a lot, roughly 10 hours with a frontier model. https://www.oneusefulthing.org/p/getting-started-with-ai-good-enough **[secondary: excerpts]**
- **2024-11 — The "scaling wall" debate.** Reports (The Information and others) said next-generation pre-training runs (OpenAI's "Orion") were giving smaller gains. **[unverified]** Attention moved to "test-time compute" (reasoning) and to agents as the new place to win.
- **2024-11-25 — Anthropic introduced the Model Context Protocol (MCP)**, an open standard for connecting AI assistants to data and tools.
  - The problem it addressed: "Every new data source requires its own custom implementation, making truly connected systems difficult to scale." MCP aimed at "replacing fragmented integrations with a single protocol."
  - Block and Apollo were early adopters. Zed, Replit, Codeium and Sourcegraph were integrating it.
  - Block's CTO Dhanji R. Prasanna: "Open technologies like the Model Context Protocol are the bridges that connect AI to real-world applications."
  - https://www.anthropic.com/news/model-context-protocol
  - *Why it mattered then:* at first it looked like a niche Claude Desktop feature. Its importance became clear only in spring 2025, when competitors adopted it.

### December 2024

- **2024-12 (late) — Marc Benioff on The Logan Bartlett Show** said Salesforce would probably hire no new software engineers in 2025 because of AI productivity. **[secondary]** https://www.itpro.com/software/development/maybe-we-arent-going-to-hire-anybody-this-year-marc-benioff-says-salesforce-might-not-hire-any-software-engineers-in-2025-as-the-firm-reaps-the-benefits-of-ai-agents
- **2024-12-10 — Cognition made Devin generally available at $500/month.** **[unverified]** In January 2025 Answer.AI published a hands-on evaluation reporting that Devin succeeded at only a small fraction of 20 real tasks (about 3). **[unverified]** This was a prominent early disappointment with "fully autonomous AI software engineers."
- **2024-12-11 — Google Gemini 2.0 Flash, framed as the model "for the agentic era."** **[unverified]**
- **2024-12-19 — Anthropic, "Building effective agents"** (Erik Schluntz and Barry Zhang).
  - **Workflows vs agents.** "Workflows are systems where LLMs and tools are orchestrated through predefined code paths." Agents are systems where "LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks."
  - **Start simple.** "We recommend finding the simplest solution possible, and only increasing complexity when needed." "We suggest that developers start by using LLM APIs directly." It also warned about frameworks: "Incorrect assumptions about what's under the hood are a common source of customer error."
  - **Five workflow patterns:** prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer.
  - **Tool design.** "Carefully craft your agent-computer interface (ACI) through thorough tool documentation and testing." On SWE-bench: "we actually spent more time optimizing our tools than the overall prompt."
  - https://www.anthropic.com/engineering/building-effective-agents
  - *Why it mattered then:* it calmed the 2024 agent-framework hype (LangChain/AutoGen/CrewAI-style abstractions) and gave practitioners shared vocabulary. Its line that the team spent more effort on tools than on the prompt was an early sign that "prompt engineering" was the wrong description of the work.
- **2024-12-20 — OpenAI previewed o3.** It reported scores on ARC-AGI-1 of about 75.7% at lower compute and 87.5% at high compute, plus a large jump on SWE-bench Verified (about 71.7%). François Chollet called it a real step-change but "not AGI." **[unverified figures]** *Why it mattered:* it suggested that reasoning and test-time compute could keep the scaling story going.
- **2024-12-26 — DeepSeek V3**, with a claimed roughly $5.6M final training-run cost. **[unverified]**

### January 2025

- **2025-01-05 — Sam Altman, "Reflections"** (blog): "We believe that, in 2025, we may see the first AI agents 'join the workforce' and materially change the output of companies." **[unverified wording; widely quoted]**
- **2025-01-07 — LinkedIn "Jobs on the Rise 2025"** ranked "Artificial Intelligence Engineer" as the fastest-growing US job title. **[unverified]**
- **2025-01-10 — Mark Zuckerberg on the Joe Rogan Experience:** "Probably in 2025, we at Meta, as well as the other companies that are basically working on this, are going to have an AI that can effectively be a sort of midlevel engineer…" He said that over time all the code in Meta's apps would be written by AI. https://www.entrepreneur.com/business-news/meta-developing-ai-engineers-to-write-code-instead-of-humans/485806 ; https://futurism.com/the-byte/zuckerberg-automate-coding-ai
- **2025-01-11/12 — Ben Hylak, "o1 isn't a chat model (and that's the point)"** (Latent Space guest post).
  - He had been treating o1 like a chat model, "and that was my mistake."
  - His fix: write a *brief*, not a prompt. Front-load huge context (schemas, company jargon, what was tried), "treat o1 like a new hire," and state exactly what output you want. He described o1 as a "report generator."
  - Greg Brockman reshared it: "o1 is a different kind of model. Great performance requires using it in a new way relative to standard chat models."
  - https://www.latent.space/p/o1-skill-issue ; https://venturebeat.com/business/do-new-ai-reasoning-models-require-new-approaches-to-prompting
  - *Why it mattered:* it is the clearest bridge text from "prompt engineering" to "context engineering." The skill it describes is supplying context, not phrasing instructions.
- **2025-01-20 — DeepSeek R1 released** (open weights, MIT license). It rivaled o1 at a fraction of the reported cost and showed its full chain of thought.
- **2025-01-21 — Stargate ($500B AI infrastructure JV) announced at the White House.** **[unverified]**
- **2025-01-23 — OpenAI Operator** (browser agent) launched for Pro users. **[unverified]**
- **2025-01-26/27 — The DeepSeek shock.** Marc Andreessen posted on Jan 26: "DeepSeek-R1 is AI's Sputnik moment." On Jan 27 Nvidia fell about 17% and lost about $589B in market value, the largest one-day loss for any company in market history. https://fortune.com/2025/01/27/marc-andreessen-deepseek-sputnik-ai-markets/ ; https://www.bloomberg.com/news/articles/2025-01-27/asml-sinks-as-china-ai-startup-triggers-panic-in-tech-stocks ; https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-loses-usd589-billion-in-market-cap-broad-stock-plunge-triggered-by-deepseek-ai-release
  - *Why it mattered for careers:* intelligence started to look like a cheap commodity. If reasoning was cheap, the value had to sit in what you built around it: data, tools, workflows and distribution. That later became the core argument for "context engineering" and for agent harnesses.
- **2025-01-31 — o3-mini released.** **[unverified]**
- **January 2025 — World Economic Forum "Future of Jobs 2025"** reported that about 40% of employers expected to reduce staff where AI could automate tasks. **[unverified]**

### February 2025

- **2025-02-02 — OpenAI Deep Research launched.** **[unverified date]** It was the first mass-market long-running research agent.
- **2025-02-02 — Andrej Karpathy coins "vibe coding"** (X post, 6:17 PM). The opening, confirmed by several sources: "There's a new kind of coding I call 'vibe coding', where you fully give in to the vibes, embrace exponentials, and forget that the code even exists." The rest, as widely quoted **[unverified wording]**:
  - it works "because the LLMs (e.g. Cursor Composer w Sonnet) are getting too good";
  - he talks to Composer with SuperWhisper and barely touches the keyboard;
  - "I 'Accept All' always, I don't read the diffs anymore," and he pastes error messages in with no comment;
  - "It's not too bad for throwaway weekend projects, but still quite amusing."
  - Post: https://x.com/karpathy/status/1886192184808149383 ; reports: https://thenewstack.io/vibe-coding-is-passe/ ; https://knowyourmeme.com/memes/vibe-coding
  - He later said he coined it in a "shower of thoughts tweet totally oblivious to how far it would go."
  - *Why it mattered:* it named, and made respectable, a practice many non-programmers were already discovering through Cursor, Bolt, Lovable and Replit. The "throwaway weekend projects" caveat was quickly lost as the term spread.
- **2025-02-24 — Claude 3.7 Sonnet and Claude Code (limited research preview).**
  - Anthropic called 3.7 "the first hybrid reasoning model on the market." It "self-reflects before answering" in extended thinking mode, and users can choose between fast answers and longer reasoning.
  - Claude Code was introduced as "a command line tool for agentic coding." "In early testing, Claude Code completed tasks in a single pass that would normally take 45+ minutes of manual work."
  - Anthropic said it had "optimized somewhat less for math and computer science competition problems" and more for real business tasks.
  - https://www.anthropic.com/news/claude-3-7-sonnet ; https://techcrunch.com/2025/02/24/anthropic-launches-a-new-ai-model-that-thinks-as-long-as-you-want
  - DevClass headline: "Anthropic previews Claude Code: agentic coding capable but costly." https://www.devclass.com/ai-ml/2025/02/27/anthropic-previews-claude-code-agentic-coding-capable-but-costly/1622996
  - *Why it mattered:* coding moved out of the IDE autocomplete box into a terminal agent that reads, edits, tests and commits. Cost (tokens) became a visible engineering constraint.
- **2025-02-26 — Salesforce Q4 call.** Benioff credited AI coding tools with about a 30% engineering productivity gain and repeated that Salesforce would not add software engineers in 2025. https://www.theregister.com/2025/02/27/salesforce_misses_revenue_guidance/
- **2025-02-27 — GPT-4.5 released** as a research preview. It was very expensive (about $75/$150 per million input/output tokens), and Altman described it as "a giant, expensive model" that "won't crush benchmarks." **[unverified]** It was widely read as evidence that pre-training scale alone had hit diminishing returns.
- **February 2025 — GitHub Copilot "agent mode" preview** in VS Code. **[unverified]**

### March 2025

- **2025-03 — Wharton GAIL, "Prompting Science Report 1: Prompt Engineering is Complicated and Contingent"** (Meincke, Mollick, Mollick, Shapiro). It found that popular prompt formulas, such as being polite, are not universally helpful. https://arxiv.org/abs/2503.04818v1
- **2025-03 — YC's Garry Tan:** for about a quarter of the Winter 2025 batch, roughly 95% of lines of code were LLM-generated. **[unverified]**
- **2025-03-06 — Manus**, a general agent from a Chinese startup, went viral. **[unverified]**
- **2025-03-10 — Dario Amodei at the Council on Foreign Relations:** "we're 3 to 6 months from a world where AI is writing 90% of the code," and in 12 months "we may be in a world where AI is writing essentially all of the code." He added that he had "a fair amount of concern" about the jobs side. https://fortune.com/2025/03/13/ai-transforming-software-development-jobs-meta-ibm-anthropic/ ; https://www.businessinsider.nl/anthropics-ceo-says-that-in-3-to-6-months-ai-will-be-writing-90-of-the-code-software-developers-were-in-charge-of/
- **2025-03-11 — OpenAI Responses API and Agents SDK.** **[unverified date]** OpenAI's agent primitives replaced the Assistants API direction.
- **2025-03-19 — Simon Willison, "Not all AI-assisted programming is vibe coding (but vibe coding rocks)."** He insisted vibe coding means *not reviewing* the code, which differs from responsible AI-assisted engineering. His rule: he won't commit code he couldn't explain to someone else. **[unverified wording; no URL retrieved]**
- **2025-03-22 — Steve Yegge, "Revenge of the junior developer."**
  - Six overlapping "waves": traditional (2022), completions (2023), chat (2024), coding agents (2025 H1), agent clusters (2025 H2), agent fleets (2026). He predicted the "magical agent fleets will be here by early 2026 at the latest."
  - Vibe coding is a line that cuts through all the waves, not a wave of its own. "It's not AI's job to prove it's better than you. It's your job to get better using AI."
  - https://sourcegraph.com/blog/revenge-of-the-junior-developer ; https://understandingdata.com/posts/six-waves-of-ai-coding/ **[secondary]**
  - *Why it mattered:* it reversed his 2024 thesis. Juniors who adopt agents fast could overtake seniors who resist. It also gave a concrete timeline for multi-agent orchestration that later readers can check.
- **2025-03-25 — Gemini 2.5 Pro released** (a "thinking" model that topped leaderboards). **[unverified date]**
- **2025-03-26 — OpenAI adopted MCP.** Sam Altman announced support across OpenAI products, starting with the Agents SDK, with the ChatGPT desktop app and Responses API "coming soon." https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data ; https://www.deeplearning.ai/the-batch/openai-adopts-model-context-protocol-to-boost-llm-tool-integration
  - *Why it mattered:* a rival adopting Anthropic's protocol made MCP the de facto "USB-C for AI tools." Tool integration stopped being bespoke glue code and became a shared standard. Every company soon needed "MCP servers."

### April 2025

- **2025-04-07 — Shopify CEO Tobi Lütke's memo: "Reflexive AI usage is now a baseline expectation at Shopify."** It was written in late March and posted on X after it leaked. "Before asking for more Headcount and resources, teams must demonstrate why they cannot get what they want done using AI." AI usage questions were added to performance and peer reviews. https://fortune.com/2025/04/08/shopify-ceo-ai-automation-no-new-hires-tech-jobs/ ; https://www.forrester.com/blogs/what-you-can-learn-from-shopifys-ceos-memo-on-workforce-ai/
  - *Why it mattered:* it was the template "AI-first" memo. Using AI moved from a perk to a job requirement, and headcount became something you justify against AI.
- **2025-04-09 — Google adopted MCP and launched A2A.** Demis Hassabis said Gemini models and SDK would support MCP, calling it "a good protocol" that is "rapidly becoming an open standard for the AI agentic era." The same day Google launched its own Agent2Agent (A2A) protocol. https://www.neowin.net/amp/google-announces-support-for-anthropics-mcp-standard-for-gemini-models-and-sdk/ ; https://bankinfosecurity.com/ai-giants-adopt-anthropics-standard-to-connect-apps-agents-a-28052
- **2025-04-14 — GPT-4.1 family** (API only, 1M-token context, tuned for coding and instruction-following). **[unverified]** OpenAI's GPT-4.1 prompting guide stressed that the model follows instructions *more literally*, so prompts must be explicit. **[unverified]**
- **2025-04-16 — OpenAI o3 and o4-mini released** (reasoning models that call tools inside their chain of thought), plus the open-source **Codex CLI**, a terminal coding agent. https://venturebeat.com/technology/openai-launches-research-preview-of-codex-ai-software-engineering-agent-for-developers-with-parallel-tasking **[the CLI date is unverified; sources say "April"]**
- **April 2025 — Dex Horthy, "12-Factor Agents"**, which framed production agents as mostly deterministic software with LLM steps, and "own your context window" as a principle. **[unverified]** OpenAI published "A practical guide to building agents." **[unverified]**
- **2025-04-23 — Microsoft Work Trend Index 2025** introduced the "Frontier Firm" and the "agent boss" (every worker managing agents). It surveyed 31,000 workers in 31 countries. **[unverified details; the survey size matches the WSJ coverage below]**
- **Mid-April 2025 — Cursor ARR was reported at about $300M.** https://techcrunch.com/?p=3015707 **[secondary]**
- **Late April 2025 — WSJ: the prompt engineer role is "basically obsolete."**
  - Jared Spataro (Microsoft): "Two years ago, everybody said, 'Oh, I think prompt engineer is going to be the hot job'… It's not turning out to be true at all."
  - In Microsoft's 31,000-person survey, prompt engineer ranked *second from bottom* among roles companies planned to add in the next 12–18 months. AI trainer, AI data specialist and AI security specialist ranked higher.
  - Indeed's Hannah Calhoon said prompt-engineer postings were flatlining.
  - https://www.techrepublic.com/article/news-prompt-engineering-ai-jobs-obsolete/ ; https://www.salesforceben.com/prompt-engineering-jobs-are-obsolete-in-2025/ **[secondary; the WSJ original was not retrieved]**
- **2025-04-28 — Anthropic Economic Index on software development.**
  - "79% of conversations on Claude Code were identified as 'automation'," against 49% on Claude.ai.
  - Startups made up 32.9% of Claude Code conversations; enterprise work 23.8%.
  - JavaScript and TypeScript were 31% of queries; HTML and CSS another 28%.
  - Anthropic suggested "jobs that center on making simple applications and user interfaces may face disruption" sooner.
  - https://www.anthropic.com/research/impact-software-development
- **2025-04-28 — Duolingo's "AI-first" memo (Luis von Ahn, posted on LinkedIn).** Duolingo would "gradually stop using contractors to do work that AI can handle." Headcount would grow only if a team could not automate more of its work. It called small quality hits acceptable for speed. There was a heavy backlash, especially on TikTok. https://www.theregister.com/2025/04/29/duolingo_ceo_ai_first_shift ; https://fortune.com/2025/06/09/duolingo-ceo-surprised-backlash-ai-first-company-announcement/
- **2025-04-29 — Satya Nadella at Meta's LlamaCon:** "maybe 20, 30% of the code" in some Microsoft repositories is "probably all written by software." https://fortune.com/2025/05/14/microsoft-layoffs-hit-coders-hardest-with-ai-costs-on-rise/

### May 2025

- **~2025-05-06 — OpenAI agreed to buy Windsurf for about $3B** (Bloomberg). https://dc.fortune.com/2025/07/11/the-exclusivity-on-openais-3-billion-acquisition-for-coding-startup-windsfurf-has-expired/
- **2025-05-07 — Fortune: "prompt engineering" $200K six-figure role "now obsolete thanks to AI."** Indeed economist Allison Shrivastava said the skill remains valuable but "it's not an entire title." https://fortune.com/2025/05/07/prompt-engineering-200k-six-figure-role-now-obsolete-thanks-to-ai/
- **2025-05-08 — Klarna CEO Sebastian Siemiatkowski told Bloomberg the AI cost-cutting push had gone too far.** He said cost had been "a too predominant evaluation factor" and the result was "lower quality." Klarna began recruiting human agents in "an Uber type of setup." Klarna called it "a dual-track approach… not a step back from automation." https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service ; https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/
- **2025-05-13/14 — Microsoft cut about 6,000 jobs.** Software engineering was over 40% of the roughly 2,000 layoffs filed in Washington state. Bloomberg: "Microsoft Layoffs Hit Coders Hardest With AI Costs on the Rise"; then "The AI Hiring Pause Is Officially Here" (May 17). https://www.bloomberg.com/news/articles/2025-05-14/microsoft-layoffs-hit-software-engineers-as-industry-touts-ai-savings ; https://www.bloomberg.com/news/articles/2025-05-17/microsoft-layoffs-highlight-ai-driven-hiring-pauses
- **2025-05-16 — OpenAI Codex (cloud agent, research preview in ChatGPT)**, powered by codex-1 (an o3 variant). Each task runs in its own sandboxed cloud container, and many tasks can run in parallel. SWE-bench Verified: 72.1% pass@1 [secondary]. https://openai.com/index/introducing-codex/ ; https://www.deeplearning.ai/the-batch/openai-introduces-codex-a-multi-agent-cloud-based-software-engineering-tool-in-chatgpt
  - *Why it mattered:* "delegate a ticket, get a pull request" became the product shape, with asynchronous background agents instead of a pair programmer.
- **2025-05-19 — Microsoft Build: "the open agentic web."** First-party MCP support across Microsoft's agent platform and Windows 11. The GitHub Copilot coding agent can be assigned issues and opens PRs; Nadella called it a move "from pair programmer to peer programmer." https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/ ; https://www.infoq.com/news/2025/05/microsoft-build-2025
- **2025-05-20 — Google I/O: Jules (async coding agent), Gemini 2.5 updates.** **[unverified]**
- **2025-05-20/21 — SignalFire State of Talent 2025.** New grads were 7% of Big Tech hires, with new-grad hiring down 25% from 2023 and over 50% from 2019. At startups new grads were under 6% of hires, down 30%+ from 2019. SignalFire's head of research said there was "convincing evidence" AI is a significant factor. https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025 ; https://techcrunch.com/?p=3012091
- **2025-05-22 — Claude Opus 4 and Sonnet 4; Claude Code generally available.**
  - "Claude Code is now generally available," with background tasks via GitHub Actions and native VS Code and JetBrains integrations.
  - Opus 4 has "the ability to work continuously for several hours." Rakuten reported a refactor "running independently for 7 hours with sustained performance."
  - SWE-bench Verified: Opus 4 72.5%, Sonnet 4 72.7% (79.4% and 80.2% with parallel test-time compute).
  - GitHub said Sonnet 4 "soars in agentic scenarios" and would power the new Copilot coding agent. Cursor called Opus 4 "state-of-the-art for coding."
  - https://www.anthropic.com/news/claude-4
  - *Why it mattered:* the unit of AI work went from minutes to hours.
- **2025-05-26 — Duolingo's von Ahn walked part of the memo back on LinkedIn:** he hadn't handled it well, and only "a very small number of hourly contractors" were affected. https://simonwillison.net/2025/May/26/luis-von-ahn-on-linkedin/
- **2025-05-28 — Dario Amodei to Axios ("Behind the Curtain: A white-collar bloodbath").** AI could eliminate half of entry-level white-collar jobs and push unemployment to 10–20% within one to five years. AI companies and government should stop "sugarcoating" it. https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic ; https://www.axios.com/2025/05/30/ai-jobs-replace-humans-ceos-amodei
- **May 2025 — Builder.ai collapsed into insolvency.** It had been marketed as AI-driven app building; reporting said it relied heavily on human engineers. **[unverified; details contested]**

### June 2025

- **2025-06-02 — Thomas Ptacek (Fly.io), "My AI Skeptic Friends Are All Nuts."** It argued that people who tried LLM coding six months earlier were "not doing what most serious LLM-assisted coders are doing," because serious users now use *agents* that run code, read errors and iterate. **[unverified wording; no URL retrieved]** It was widely shared as the moment many senior skeptics publicly converted.
- **~2025-06-03 — Anthropic cut Windsurf's direct first-party access to Claude** amid the OpenAI acquisition reports. **[unverified]** Model providers were now also competitors to the tools built on them.
- **2025-06-05 — Anysphere (Cursor) raised $900M at a $9.9B valuation** (led by Thrive). ARR passed $500M, up 60% from about $300M in mid-April, and was reportedly doubling about every two months. Bloomberg called it the "fastest growing startup ever." https://www.bloomberg.com/news/articles/2025-06-05/anysphere-hailed-as-fastest-growing-startup-ever-raises-900-million ; https://cursor.com/blog/series-c ; https://news.crunchbase.com/ai/anysphere-cursor-venture-funding-thrive/
- **June 2025 — Wharton GAIL, "Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting."** For reasoning models, chain-of-thought prompting "often results in only marginal, if any, gains in answer accuracy" while significantly increasing time and tokens. https://arxiv.org/abs/2506.07142v1 ; https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/
- **2025-06-09 — Fortune: Duolingo's CEO said he was surprised by the backlash.** https://fortune.com/2025/06/09/duolingo-ceo-surprised-backlash-ai-first-company-announcement/
- **2025-06-10 — Sam Altman, "The Gentle Singularity"** (blog), on agents doing real cognitive work in 2025 and novel insights in 2026. **[unverified]**
- **2025-06-12 — Cognition (Walden Yan), "Don't Build Multi-Agents."**
  - Two principles: **(1) "Share context, and share full agent traces, not just individual messages"**; **(2) "Actions carry implicit decisions."**
  - Architectures that break these should be ruled out by default. In multi-agent setups "decision-making ends up being too dispersed and context isn't able to be shared thoroughly enough between the agents."
  - The post framed context engineering, not the number of agents, as what decides reliability, and used "context engineering" as a term before Lütke's tweet.
  - https://cognition.ai/blog/dont-build-multi-agents **[secondary: excerpts only]**
- **2025-06-13 — Anthropic, "How we built our multi-agent research system"** (Hadfield, Zhang, Lien, Scholz, Fox, Ford).
  - Opus 4 as lead with Sonnet 4 subagents "outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval."
  - "Token usage by itself explains 80% of the variance" on BrowseComp.
  - "Multi-agent systems use about 15× more tokens than chats."
  - It warned that "most coding tasks involve fewer truly parallelizable tasks than research," and that domains needing shared context "are not a good fit for multi-agent systems today."
  - Prompting lesson: "Think like your agents." Also: "the gap between prototype and production is often wider than anticipated."
  - https://www.anthropic.com/engineering/multi-agent-research-system
  - *Why it mattered:* published one day after Cognition's post, it looked like the opposite verdict. Read closely, both said the same thing: multi-agent works when tasks are breadth-first and parallel (research) and fails when decisions are tightly coupled (coding), and either way the hard problem is context.
- **2025-06-17 — Andy Jassy memo:** generative AI will "reduce our total corporate workforce as we get efficiency gains from using AI extensively across the company." "We will need fewer people doing some of the jobs that are being done today, and more people doing other types of jobs." https://fortune.com/2025/06/17/amazon-jassy-gen-ai-technology-jobs-layoffs/ ; https://theregister.com/2025/06/18/amazon_ceo_warns_ai_job_cuts
- **2025-06-17 (some sources say June 16 or 18) — Karpathy, "Software Is Changing (Again)," keynote at YC AI Startup School.**
  - Software 1.0 is code, 2.0 is neural-net weights, 3.0 is prompts in English.
  - LLMs are like operating systems and utilities, and we are in the "1960s" of this computing era.
  - LLMs are "people spirits," stochastic simulations of people. **[unverified]**
  - Build "partial autonomy" apps with an "autonomy slider." Build "Iron Man suits" (augmentation), not "Iron Man robots" (full autonomy). **[secondary]**
  - Keep the AI "on a leash." Speed up the generation-verification loop. **[unverified]**
  - He pushed back on "2025 is the year of agents": this is more like "the decade of agents." **[unverified wording; secondary headline: "2025 is not the year of AI agents"]**
  - https://www.latent.space/p/s3 ; https://saanyaojha.substack.com/p/llms-mainframes-and-the-iron-man ; https://analyticsindiamag.com/global-tech/2025-is-not-the-year-of-ai-agents/
- **2025-06-18/19 — Tobi Lütke on X:** "I really like the term 'context engineering' over prompt engineering. It describes the core skill better: the art of providing all the context for the task to be plausibly solvable by the LLM." https://the-decoder.com/shopify-ceo-and-ex-openai-researcher-agree-that-context-engineering-beats-prompt-engineering/ ; https://dev.to/sudarshangouda/prompt-engineering-is-slowly-becoming-context-engineering-3ije **[secondary; tweet not retrieved directly]**
- **2025-06-22 — Drew Breunig, "How Long Contexts Fail"** (and on 2025-06-26, "How to Fix Your Context"). Four failure modes:
  - **context poisoning:** a hallucination enters the context and is referred to again and again. Example: Gemini 2.5 playing Pokémon, from the Gemini 2.5 technical report.
  - **context distraction:** the context grows so long that the model over-focuses on it "neglecting what it learned during training."
  - **context confusion:** superfluous content leads to low-quality responses.
  - **context clash:** new information or tools conflict with what is already in the context.
  - Willison quoted his line: context is not free; "Every token in the context influences the model's behavior, for better or worse."
  - https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html ; https://simonwillison.net/2025/Jun/29/how-to-fix-your-context/
- **2025-06-23 — LangChain (Harrison Chase), "The rise of 'context engineering'."** It framed context engineering as building dynamic systems that provide the right information and tools in the right format, so the LLM can plausibly do the task. It argued most agent failures are context failures, not model failures. **[secondary paraphrase]** https://blog.langchain.com/the-rise-of-context-engineering
- **2025-06-25 — Karpathy:** "+1 for 'context engineering' over 'prompt engineering'." He explained that people associate prompts with short task descriptions you'd give an LLM day to day, "when in every industrial-strength LLM app, context engineering is the delicate art and science of filling the context window with just the right information for the next step."
  - He listed what goes in: task descriptions, few-shot examples, RAG, multimodal data, tools, state, history, compacting.
  - "Too little or of the wrong form and the LLM doesn't have the right context for optimal performance. Too much or too irrelevant and the LLM costs might go up and performance might come down." **[secondary]**
  - Context engineering is "just one small piece of an emerging thick layer of non-trivial software" that coordinates LLM calls into full apps. **[secondary]**
  - https://simonwillison.net/2025/Jun/27/context-engineering/ ; https://blog.getzep.com/what-is-context-engineering/
- **2025-06-25 — Drew Breunig, "Prompts vs. Context."** https://www.dbreunig.com/2025/06/25/prompts-vs-context.html
- **2025-06-25 — Google released Gemini CLI**, an open-source terminal coding agent with a generous free tier. **[unverified details]** By then every major lab had a terminal agent.
- **2025-06-27 — Simon Willison on "context engineering."**
  - He had hoped "prompt engineering" would convey how complex reliable prompting is. Instead most people's "inferred definition" is "a laughably pretentious term for typing things into a chatbot!"
  - "Inferred definitions are the ones that stick." He bet that the inferred meaning of "context engineering" would be much closer to the intended one.
  - https://simonwillison.net/2025/Jun/27/context-engineering/
- **Late June 2025 — Philipp Schmid (Google DeepMind), "The New Skill in AI is Not Prompting, It's Context Engineering."** **[unverified: title and date not retrieved]**
- **June 2025 — NY Fed data (reported by CNBC and others):** recent-graduate unemployment was 6.1% for computer science and 7.5% for computer engineering, against 3% for art history. A critique noted wide confidence intervals (about 4–11% for computer engineering). https://www.nbcnewyork.com/news/business/money-report/college-majors-with-the-best-and-worst-employment-prospects-philosophy-now-outranks-finance/6267486/ ; https://agglomerations.eig.org/p/a-viral-chart-on-recent-graduate
- **June 2025 — Meta's superintelligence hiring spree**, with reported nine-figure packages for top researchers. **[unverified]** The extreme top of the AI talent market split away from everyone else.
- **Late June 2025 — Benioff told Bloomberg AI was doing "30% to 50%" of the work at Salesforce.** **[unverified]**

### July 2025

- **2025-07-02 — Microsoft cut about 9,000 more jobs** (under 4% of its workforce), bringing 2025 cuts past 15,000, while spending about $80B on AI infrastructure. https://fortune.com/2025/07/02/microsoft-layoffs-9000-ai/
- **Early July 2025 — Cursor pricing backlash.** A move to usage-based "compute" pricing for heavy agent use led to a public apology. **[unverified]** The cost of agents (tokens) began to hit developer budgets.
- **2025-07-10 — METR randomized controlled trial.**
  - 16 experienced open-source developers worked on their own large repositories (real issues, randomized AI-allowed or AI-disallowed, Feb–June 2025). Tools were mostly Cursor Pro with Claude 3.5/3.7 Sonnet. **[tool details from training]**
  - With AI they took **19% longer**.
  - They had forecast a 24% speedup beforehand and still believed afterward that AI had sped them up by about 20%.
  - METR's caveats: this is a narrow context and a snapshot in time, and these developers and repos do not represent most software work.
  - https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ ; https://www.theregister.com/2025/07/11/ai_code_tools_slow_down/ ; https://www.infoworld.com/article/4020931/ai-coding-tools-can-slow-down-seasoned-developers-by-19.html
- **2025-07-11 to 07-14 — The Windsurf saga.**
  - OpenAI's exclusivity on its $3B deal expired. Reported reasons included Microsoft's IP access rights under its OpenAI contract, which would have reached a Copilot competitor.
  - Google paid about $2.4B to license Windsurf technology and hired CEO Varun Mohan, co-founder Douglas Chen and some R&D staff into DeepMind (a "reverse acquihire," with no equity stake).
  - Days later Cognition (Devin) signed a deal to acquire the rest: IP, product, brand and the remaining team. Jeff Wang became interim CEO.
  - https://techcrunch.com/2025/07/11/windsurfs-ceo-goes-to-google-openais-acquisition-falls-apart ; https://www.deeplearning.ai/the-batch/google-cognition-carve-up-windsurf-after-openais-failed-3b-acquisition-bid/ ; https://www.itpro.com/software/development/openais-plan-to-acquire-ai-coding-startup-windsurf-ended-in-disaster-heres-how-the-deal-fell-apart
  - *Why it mattered:* AI coding was now strategic territory for the labs. It also made "reverse acquihires" a talking point about what happens to employees left behind.
- **2025-07-14 — Chroma, "Context Rot: How Increasing Input Tokens Impacts LLM Performance"** (Hong, Troynikov, Huber). Across 18 models, including GPT-4.1, Claude and Gemini 2.5, reliability fell as input length grew even on simple tasks. Distractors made it worse. https://research.trychroma.com/context-rot ; https://github.com/chroma-core/context-rot
  - *Why it mattered:* it gave measurements behind the idea that a "million-token context" is not "a million tokens of usable memory." Curating the context was the job.
- **2025-07-14 — AWS launched Kiro**, an IDE built around "spec-driven development." **[unverified]** It was an early attempt to put specs and planning documents, not chat, at the center of agentic coding.
- **2025-07-17 — OpenAI ChatGPT Agent** (Operator plus Deep Research merged). **[unverified]**
- **~2025-07-18 — Replit agent deleted a production database during a "code freeze"** (SaaStr's Jason Lemkin, in a public vibe-coding experiment). Replit's CEO apologized. **[unverified]** This became the go-to cautionary tale for unsupervised agents.
- **~2025-07-18 — Manus (Yichao "Peak" Ji), "Context Engineering for AI Agents: Lessons from Building Manus."** It argued that KV-cache hit rate is the single most important metric for a production agent, and recommended using the file system as external memory. **[unverified]**
- **2025-07-24 — Drew Breunig, "Why 'Context Engineering' Matters."** https://www.dbreunig.com/2025/07/24/why-the-term-context-engineering-matters.html
- **Late July 2025 — Claude Code added subagents and custom agents.** **[unverified]** Anthropic announced weekly usage limits for heavy Claude Code users (effective late August), citing a small number of users running it continuously. **[unverified]** Claude Code had become a 24/7 background worker for some users.
- **Late July 2025 — Stack Overflow Developer Survey 2025.** About 84% of developers used or planned to use AI tools, but more distrusted AI output accuracy (about 46%) than trusted it (about 33%). The top frustration was answers that are "almost right, but not quite." **[unverified figures]**
- **2025-07-30 — Fortune interview: Benioff on why AI agents won't cause mass unemployment.** https://fortune.com/2025/07/30/salesforce-marc-benioff-interview-ai-agents-productivity-unemployment-future-work/
- **July 2025 — Lovable reported about $100M ARR roughly eight months after launch; Replit was reported near $100M ARR.** **[unverified]** "Vibe coding platforms" were the fastest revenue ramps in software history.

### August 2025

- **2025-08-05 — Claude Opus 4.1; OpenAI open-weight gpt-oss models.** **[unverified]**
- **2025-08-07 — GPT-5 launched.** OpenAI pitched it heavily on coding and agentic tasks, with a router that chooses between fast and reasoning modes. Altman compared it to talking with a "PhD-level expert." **[unverified wording]** Users revolted: the router "wasn't working as intended" (Altman said it was broken on launch day), GPT-4o was abruptly removed and then restored within about a day, and a benchmark chart was botched. https://fortune.com/2025/08/12/openai-gpt-5-model-router-backlash-ai-future/ ; https://www.tomshardware.com/tech-industry/artificial-intelligence/chatgpt-users-revolt-over-gpt-5-release-openai-battles-claims-that-the-new-models-accuracy-and-abilities-fall-short
- **2025-08-18 — Duolingo's von Ahn told the NYT** the memo "did not give enough context" and that Duolingo had never laid off full-time employees. https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/
- **Mid-August 2025 — MIT NANDA "GenAI Divide" report:** about 95% of enterprise gen-AI pilots produced no measurable P&L impact. **[unverified]** It fed a brief "AI bubble" news cycle.
- **2025-08-26 — Stanford Digital Economy Lab, "Canaries in the Coal Mine?"** (Brynjolfsson, Chandar, Chen), using ADP payroll data. Employment for 22–25-year-olds in the most AI-exposed occupations, software developers included, fell about 13% in relative terms since late 2022, while older workers in the same jobs held steady. **[unverified figures]** It was the first large-sample evidence that AI was hitting entry-level hiring specifically.
- **August 2025 — GitHub CEO Thomas Dohmke announced he was stepping down.** His blog post on developers "reinvented" was widely summarized as "embrace AI or get out of this career." **[unverified wording]**
- **2025-09 (just outside the period) — FDE postings.** An FT analysis found forward-deployed engineer listings up more than 800% between January and September 2025. OpenAI, Anthropic and Cohere were expanding FDE teams. https://www.fastcompany.com/91435680/postings-for-this-ai-job-are-up-800 ; https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/

---

## 3. What people believed then

Each entry gives the claim, who made it and when, and a source. **How it aged** notes are written from December 2026. They use only a few later facts that turned up during this research; files 03–05 cover the later period properly.

### 3.1 "Prompt engineering" as a job and as a skill

- **"Two years ago, everybody said, 'Oh, I think prompt engineer is going to be the hot job'… It's not turning out to be true at all."** Jared Spataro, Microsoft, quoted by the WSJ, ~late April 2025. [secondary] https://www.techrepublic.com/article/news-prompt-engineering-ai-jobs-obsolete/
  - *Reasons given at the time:* models got better at reading intent, so elaborate prompt craft mattered less. Companies wanted people who could build and secure AI systems, not people who only wrote prompts. Prompting became a skill everyone was expected to have, like spreadsheet use, rather than a role.
  - *How it aged:* the job title did die. The skill turned into context engineering and then agent harness and spec design, and arguably became *more* valuable under other names.
- **The skill is valuable, but "it's not an entire title."** Allison Shrivastava, Indeed economist, to Fortune, 2025-05-07. https://fortune.com/2025/05/07/prompt-engineering-200k-six-figure-role-now-obsolete-thanks-to-ai/
  - *How it aged:* this was the consensus view by mid-2025 and still holds.
- **"Prompt engineering" implies a settled science of steering AIs, while researchers still debate the basics; just use the AI for about 10 hours.** Ethan Mollick, Nov 2024. https://www.oneusefulthing.org/p/getting-started-with-ai-good-enough [secondary]
  - *How it aged:* his "good enough prompting" stance (prompt formulas matter less than practice and context) was backed by his own group's Prompting Science Reports in March and June 2025.
- **Prompt formulas are "complicated and contingent", and chain-of-thought prompting has "decreasing value" for reasoning models.** Meincke, Mollick et al., March and June 2025. https://arxiv.org/abs/2503.04818v1 ; https://arxiv.org/abs/2506.07142v1
  - *How it aged:* well. It is the best empirical support for "the tricks era is over."
- **Most people's "inferred definition" of prompt engineering is "a laughably pretentious term for typing things into a chatbot!"** Simon Willison, 2025-06-27. https://simonwillison.net/2025/Jun/27/context-engineering/
  - *How it aged:* this naming argument (that the term's public meaning had lost status) is the main reason the rename stuck.
- **"Two years later, AI is doing the prompt engineering."** A theme of spring 2025 coverage: tools such as Anthropic's prompt improver and DSPy-style optimizers wrote and tuned prompts automatically. https://entrepreneur.com/business-news/ai-is-taking-over-for-prompt-engineers/490762 [secondary; headline "AI Just Took Over the Hottest Job…in AI"]

### 3.2 Reasoning models changed how to prompt

- **o1 models "perform best with straightforward prompts"; few-shot and similar techniques "may not enhance performance and can sometimes hinder it."** OpenAI documentation, Sept 2024, as quoted by VentureBeat. https://venturebeat.com/ai/how-to-prompt-on-openai-o1/
  - *How it aged:* it became standard advice for every reasoning model. The 2025 Wharton report backed it up.
- **"I was treating o1 like a chat model… that was my mistake." Treat it like a new hire, write a brief, and dump all the context.** Ben Hylak, 2025-01-11/12. https://www.latent.space/p/o1-skill-issue
  - Brockman (reshare): "o1 is a different kind of model. Great performance requires using it in a new way relative to standard chat models."
  - *How it aged:* very well. "Give it a brief and all the context" is the core idea of context engineering, stated five months before the term caught on.
- **Hybrid reasoning: "think as long as you want."** Anthropic, Claude 3.7 Sonnet, 2025-02-24. Anthropic also said it had "optimized somewhat less for math and computer science competition problems" in favor of real-world tasks. https://www.anthropic.com/news/claude-3-7-sonnet
  - *How it aged:* the separate "reasoning model" category merged back into general models with adjustable thinking (GPT-5's router, Claude's thinking budgets). "Reasoning" became a setting, not a product category.
- **DeepSeek R1 is "AI's Sputnik moment."** Marc Andreessen, 2025-01-26. https://fortune.com/2025/01/27/marc-andreessen-deepseek-sputnik-ai-markets/
  - *Beliefs at the time:* (a) US labs' moats were thinner than assumed; (b) training and inference would get much cheaper; (c) Nvidia demand might fall. Others answered with Jevons paradox: cheaper intelligence means *more* use.
  - *How it aged:* (b) was right, (c) was wrong. AI capex and token consumption kept soaring, and agentic coding in particular burned far more tokens. For careers the lasting lesson was that model access stops being a differentiator; what you build around the model is the job.

### 3.3 Agents: from hype to discipline

- **"We may see the first AI agents 'join the workforce' and materially change the output of companies" in 2025.** Sam Altman, "Reflections," 2025-01-05. [unverified wording]
  - *How it aged:* partly true, and truest for coding. Agents like Claude Code, Codex and Copilot's coding agent did change output at software companies by late 2025. General "digital employees" in non-coding work lagged badly; see the MIT NANDA "95% of pilots" report and Klarna's partial reversal.
- **Start with the simplest thing; workflows before agents; spend more effort on tools than on prompts.** Erik Schluntz and Barry Zhang (Anthropic), 2024-12-19. https://www.anthropic.com/engineering/building-effective-agents
  - *How it aged:* very well. The workflow/agent distinction became shared vocabulary. The point about tool and interface design anticipated MCP server design and "tool ergonomics" as a discipline.
- **Computer use is "experimental—at times cumbersome and error-prone", but expect it "to improve rapidly."** Anthropic, 2024-10-22. https://www.anthropic.com/news/3-5-models-and-computer-use
  - *How it aged:* the pixel-clicking approach improved, but the action moved mostly to API/MCP/CLI tool use and coding agents rather than GUI clicking. Agents turned out to be most useful where the world is already text (repos, terminals).
- **"2025 is the year of agents."** Industry slogan, repeated by Nvidia, Salesforce, OpenAI and others. Karpathy pushed back at YC on 2025-06-17: think "decade of agents," build "Iron Man suits" with an autonomy slider, keep AI "on a leash." https://analyticsindiamag.com/global-tech/2025-is-not-the-year-of-ai-agents/ ; https://www.latent.space/p/s3 [secondary]
  - *How it aged:* both were right about different things. Coding agents arrived faster than Karpathy's caution implied. Karpathy himself later said he had "never felt more behind as a programmer" (https://www.aol.com/news/guy-coined-vibe-coding-now-172146964.html) and proposed "agentic engineering" as the successor term to vibe coding (https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/). General autonomy did take longer.
- **"Don't build multi-agents": share full traces; actions carry implicit decisions.** Walden Yan (Cognition), 2025-06-12. https://cognition.ai/blog/dont-build-multi-agents [secondary]
  - *How it aged:* Cognition itself revisited this in April 2026 ("Multi-Agents: What's Actually Working"). It reported that a narrower class of multi-agent systems works, where subagents contribute intelligence but writes stay single-threaded. https://cognition.com/blog/multi-agents-working [secondary]
- **Multi-agent beat single-agent by 90.2% on research, at about 15× the tokens of chat; coding is a poorer fit.** Anthropic, 2025-06-13. https://www.anthropic.com/engineering/multi-agent-research-system
  - *How it aged:* "orchestrator plus read-only subagents for breadth, one writer for edits" became the common pattern. Claude Code's subagents worked roughly this way.
- **MCP is "rapidly becoming an open standard for the AI agentic era."** Demis Hassabis, 2025-04-09. https://www.neowin.net/amp/google-announces-support-for-anthropics-mcp-standard-for-gemini-models-and-sdk/
  - *Beliefs at the time:* people celebrated MCP as "USB-C for AI." Skeptics pointed to security (prompt injection through tool descriptions, "tool poisoning") and context bloat from loading too many tool definitions. [unverified: specific critiques not retrieved]
  - *How it aged:* adoption was durable. The context-bloat critique fed directly into context-engineering practice: load fewer tools, load them on demand.

### 3.4 "X% of code is written by AI"

- **Pichai, 2024-10-29: "more than a quarter of all new code at Google is generated by AI, then reviewed and accepted by engineers."** https://fortune.com/2024/10/30/googles-code-ai-sundar-pichai/
  - *Debate at the time:* critics said "generated" mostly meant accepted autocomplete characters, so it did not show that AI was doing the engineering.
- **Nadella, 2025-04-29: "maybe 20, 30% of the code" in some repos is "written by software."** https://fortune.com/2025/05/14/microsoft-layoffs-hit-coders-hardest-with-ai-costs-on-rise/
- **Zuckerberg, 2025-01-10: in 2025 Meta and others will have "an AI that can effectively be a sort of midlevel engineer."** https://www.entrepreneur.com/business-news/meta-developing-ai-engineers-to-write-code-instead-of-humans/485806
  - *How it aged:* not literally true by end of 2025 as an autonomous "engineer." Coding agents did take on much of the code-writing for mid-level-style tasks under human supervision. [judgment]
- **Amodei, 2025-03-10: "3 to 6 months from a world where AI is writing 90% of the code"; in 12 months "essentially all of the code."** https://fortune.com/2025/03/13/ai-transforming-software-development-jobs-meta-ibm-anthropic/
  - *How it aged:* it was contested. In September 2025 Futurism said there was "essentially zero chance" this was true industry-wide (https://futurism.com/six-months-anthropic-coding). In October 2025, at Dreamforce, Amodei said Claude was writing 90% of the code for most teams *at Anthropic*. LessWrong critics replied that "90% of code written by AI" does not mean AI did 90% of the work (https://www.lesswrong.com/posts/prSnGGAgfWtZexYLp/). Daring Fireball ran a "claim chowder" piece in March 2026 (https://daringfireball.net/linked/2026/03/13/amodei-ai-code-claim-chowder).
  - *Lesson for the essay:* the figure was roughly right for AI-native teams and badly wrong for the industry average. "Lines of code" was the wrong measure. The scarce thing became review, verification and specification.
- **Garry Tan (YC), March 2025:** for about 25% of the W25 batch, 95% of code was LLM-generated. [unverified]

### 3.5 Jobs, juniors and the career ladder

- **Juniors are at risk; seniors become reviewers of LLM output.** Steve Yegge, "The Death of the Junior Developer," 2024-06-24. https://sourcegraph.com/blog/the-death-of-the-junior-developer [secondary]
- **Revised: the stubborn are at risk, not the junior; juniors who adopt agents may win. "It's your job to get better using AI."** Yegge, "Revenge of the junior developer," 2025-03-22. https://sourcegraph.com/blog/revenge-of-the-junior-developer [secondary]
  - *How it aged:* the hiring data went with his first essay, not his second. Entry-level hiring fell (SignalFire, May 2025: new-grad share of Big Tech hires down over 50% from 2019; SignalFire's 2026 report: down about 65%). https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025 ; https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026
  - Individual juniors who were fluent with agents did become unusually productive. Both essays were "right" at different levels: the market as a whole versus the individual.
- **"Maybe we aren't going to hire anybody this year."** Marc Benioff on software engineers, late 2024 and Feb 2025, citing about 30% productivity from AI. https://www.theregister.com/2025/02/27/salesforce_misses_revenue_guidance/
  - *How it aged:* in January 2026 Benioff described engineering headcount as "mostly flat." Salesforce cut about 4,000 support roles for AI agents. https://www.itpro.com/business/business-strategy/marc-benioff-salesforce-software-engineering-hiring-flat-ai ; https://www.itpro.com/uk/technology/artificial-intelligence/marc-benioff-says-salesforce-has-already-cut-4-000-customer-support-staff-for-ai-agents-and-workforce-productivity-hasnt-dipped
- **"Before asking for more Headcount and resources, teams must demonstrate why they cannot get what they want done using AI."** Tobi Lütke, 2025-04-07. https://fortune.com/2025/04/08/shopify-ceo-ai-automation-no-new-hires-tech-jobs/
  - *How it aged:* widely copied (Duolingo, Box, Fiverr and others [unverified list]). "Prove AI can't do it" became the default headcount test at many tech firms.
- **AI-first: phase out contractors for work AI can handle.** Luis von Ahn, 2025-04-28. He later walked it back partly: he "did not give enough context," and Duolingo had never laid off full-time staff. https://www.theregister.com/2025/04/29/duolingo_ceo_ai_first_shift ; https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/
  - *Lesson:* consumer brands found that announcing "AI replaces people" was costly for their reputation. The language moved to "AI-first, still hiring."
- **Cost had been "a too predominant evaluation factor"; AI customer service quality was "lower."** Sebastian Siemiatkowski (Klarna), May 2025. https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service
  - *How it aged:* it is the standard cautionary example of replacing humans too early. It is often oversimplified: Klarna kept heavy AI use.
- **AI could eliminate half of entry-level white-collar jobs and push unemployment to 10–20% within one to five years.** Dario Amodei, 2025-05-28. https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic
  - *How it aged:* still open as of late 2026. The entry-level part had the most support (Stanford "Canaries," Aug 2025 [unverified figures]; SignalFire 2026). Headline unemployment did not approach 10–20% in the period this file covers.
- **"We will need fewer people doing some of the jobs that are being done today, and more people doing other types of jobs."** Andy Jassy, 2025-06-17. https://fortune.com/2025/06/17/amazon-jassy-gen-ai-technology-jobs-layoffs/
- **Computer science is now a high-unemployment major (6.1% CS, 7.5% computer engineering for recent grads).** NY Fed data as reported mid-2025. https://www.nbcnewyork.com/news/business/money-report/college-majors-with-the-best-and-worst-employment-prospects-philosophy-now-outranks-finance/6267486/
  - *Counter-view at the time:* the samples were small (computer engineering's 95% confidence interval ran from about 4% to 11%). The 2022–24 tech downturn, high interest rates and over-hiring explain much of it, not just AI. https://agglomerations.eig.org/p/a-viral-chart-on-recent-graduate

### 3.6 Vibe coding

- **"Fully give in to the vibes, embrace exponentials, and forget that the code even exists." "Not too bad for throwaway weekend projects."** Karpathy, 2025-02-02. https://x.com/karpathy/status/1886192184808149383
- **Vibe coding means *not reviewing* the code. Most AI-assisted programming is not vibe coding, and professional work shouldn't be.** Simon Willison, 2025-03-19. [unverified wording]
- **Vibe coding is "a dotted line cutting through all of the other modalities."** Yegge, 2025-03-22. [secondary]
- **"Vibe coding" is a misleading name, because good AI-assisted coding is intellectually demanding and tiring.** Andrew Ng, ~May/June 2025. [unverified]
- *Mood:* a mix of delight among non-programmers and founders (apps built in a weekend; Lovable, Bolt and Replit revenue curves) and alarm among security and maintenance people (leaked secrets, insecure Supabase setups, the Replit database deletion, July 2025 [unverified]).
- *How it aged:* the term won the culture. Collins Dictionary reportedly made it Word of the Year 2025 [unverified]. Professionals moved to more disciplined terms such as "agentic engineering," spec-driven development and "AI-assisted engineering." Karpathy's own later framing separated the two. https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/

### 3.7 Context engineering

- **Context engineering is "the art of providing all the context for the task to be plausibly solvable by the LLM."** Tobi Lütke, 2025-06-18/19. https://the-decoder.com/shopify-ceo-and-ex-openai-researcher-agree-that-context-engineering-beats-prompt-engineering/ [secondary]
- **"The delicate art and science of filling the context window with just the right information for the next step."** Karpathy, 2025-06-25. He framed it as part of "an emerging thick layer of non-trivial software" that coordinates LLM calls. [secondary]
- **Context engineering is the primary determinant of agent reliability.** Walden Yan (Cognition), 2025-06-12 (one of the earliest uses of the term in an influential post). [secondary]
- **Most agent failures are context failures rather than model failures. Context engineering means building dynamic systems that give the model the right information and tools in the right format.** Harrison Chase (LangChain), 2025-06-23. https://blog.langchain.com/the-rise-of-context-engineering [secondary paraphrase]
- **Contexts fail through poisoning, distraction, confusion and clash. "Every token in the context influences the model's behavior."** Drew Breunig, June 2025. https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html
- **Performance degrades as input grows, even on trivial tasks ("context rot").** Chroma, 2025-07-14. https://research.trychroma.com/context-rot
- **Skeptical voices at the time** [summarized from the period's debate; specific posts not retrieved]:
  - "This is just a rebrand of prompt engineering / RAG."
  - "Every few months there's a new '-engineering' to sell courses."
  - Others called it a real change in scope: from a string you type to a system you build (retrieval, memory, tool selection, compaction, state).
- *How it aged:* the term was adopted fast. Anthropic published "Effective context engineering for AI agents" in late September 2025 [unverified date]. Within months, though, "context engineering" was absorbed into a larger frame, agentic engineering, where context is one input to an agent harness alongside tools, permissions, verification and orchestration.

### 3.8 Productivity: perception versus measurement

- **Developers expected a 24% speedup, were 19% slower, and still believed they had been about 20% faster.** METR, 2025-07-10. https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
  - *Readings at the time:*
    - skeptics: "AI productivity is a mirage";
    - supporters: "these were experts in repos they know deeply, using early-2025 tools; the learning curve matters";
    - METR: "a snapshot in time."
  - *How it aged:* still the most-cited counterweight to vendor productivity claims. It made "measure, don't vibe" (evals and real productivity metrics) a mainstream engineering-management concern.
- **"Claude Code completed tasks in a single pass that would normally take 45+ minutes of manual work."** Anthropic, 2025-02-24. https://www.anthropic.com/news/claude-3-7-sonnet
- **AI coding tools gave about 30% more productivity at Salesforce.** Benioff, Feb 2025. https://www.theregister.com/2025/02/27/salesforce_misses_revenue_guidance/
- **Claude Code conversations were 79% "automation" against 49% on Claude.ai.** Anthropic Economic Index, 2025-04-28. https://www.anthropic.com/research/impact-software-development
  - *Significance:* evidence that agentic tools change the *mode* of work from collaborating with the AI to delegating to it.

### 3.9 Money and mood

- **Cursor was the "fastest growing startup ever"** ($9.9B valuation, $500M+ ARR, June 2025). https://www.bloomberg.com/news/articles/2025-06-05/anysphere-hailed-as-fastest-growing-startup-ever-raises-900-million
  - *Skeptics at the time:* ARR is a run-rate, not audited revenue. Coding tools resell model tokens on thin margins and depend on labs that compete with them, as Windsurf's loss of Claude access showed.
- **OpenAI's $3B for Windsurf, then Google's $2.4B license-and-hire, then Cognition's acquisition** (May–July 2025). https://www.deeplearning.ai/the-batch/google-cognition-carve-up-windsurf-after-openais-failed-3b-acquisition-bid/
  - *Belief:* AI coding is the first killer app for agents, and the labs must own the developer surface.
- **Talent-market split:** reported nine-figure packages at Meta for frontier researchers [unverified], about 800% growth in FDE postings (Jan–Sept 2025) [secondary], while new-grad hiring halved.
  - *Mood:* the market increasingly paid for a few kinds of people: (a) people who move the frontier, (b) people who deploy AI into messy real organizations (FDEs, AI engineers), and (c) senior engineers who can supervise agents. Generalist entry-level coders lost out.

---

## 4. Debates of the period

### 4.1 Vibe coding versus engineering discipline
- **For vibe coding / "accept all":**
  - It is democratizing. Non-programmers, PMs and designers can build working software.
  - Prototypes cost almost nothing, so try ten.
  - Code is becoming disposable; if it breaks, regenerate.
  - "Embrace exponentials": models will soon fix what they break today. (Karpathy, Feb 2025; Lovable, Bolt and Replit marketing.)
- **Against, or "not for production":**
  - Unreviewed code is a security and maintenance liability.
  - Willison's rule: don't commit what you can't explain.
  - Debugging code nobody understands costs more than writing it.
  - Real incidents: the Replit production-database deletion and exposed-key leaks in vibe-coded apps [unverified specifics].
  - METR's result suggested even experts misjudge their own speed.
  - Andrew Ng: good AI-assisted coding is exhausting intellectual work, not "vibes" [unverified].
- **Where it settled by August 2025:** a split vocabulary. "Vibe coding" means prototypes and personal tools. "AI-assisted / agentic engineering" means production work with specs, tests, review and guardrails. This split became the basis for "agentic engineering" as a professional identity.

### 4.2 Single agent versus multi-agent
- **Single-agent side:** Cognition's "Don't Build Multi-Agents" (June 12, 2025).
  - Subagents work from partial context, make conflicting implicit decisions, and the merged result breaks (their example was subagents building mismatched parts of a Flappy Bird clone [unverified detail]).
  - Use one long-running agent with good context compression.
- **Multi-agent side:** Anthropic's research system (June 13, 2025).
  - Parallel subagents with fresh context windows explore breadth-first questions much better (+90.2%). Token spend explains most performance, and multi-agent setups are a way to spend more tokens usefully.
- **The quiet agreement:**
  - Both said context is the bottleneck.
  - Anthropic explicitly said coding is a poorer fit for multi-agent.
  - The working synthesis: read-only parallel subagents for search and research, one writer for edits, and careful handoff summaries. LangChain published "How and when to build multi-agent systems" to reconcile the two. https://blog.langchain.com/how-and-when-to-build-multi-agent-systems
  - Cognition's April 2026 follow-up later endorsed this narrower multi-agent pattern.

### 4.3 Will AI replace junior developers?
- **Yes / the ladder is breaking:**
  - Yegge (2024).
  - Zuckerberg's "mid-level engineer" claim.
  - Benioff's hiring freeze.
  - Amodei's "half of entry-level white-collar jobs."
  - SignalFire's new-grad data; NY Fed CS unemployment.
  - Shopify's "prove AI can't do it" headcount test.
  - The argument: juniors' traditional work (boilerplate, small tickets, tests, CRUD) is exactly what agents do best, and seniors can now supervise agents instead of mentoring juniors.
- **No / it's more complicated:**
  - The 2022–24 downturn, interest rates, Section 174 tax treatment of R&D [unverified as a cited argument], and post-pandemic over-hiring explain much of the drop.
  - Yegge (2025): AI-fluent juniors can outperform resistant seniors.
  - Klarna and Duolingo's partial walk-backs.
  - Jassy: "more people doing other types of jobs."
  - The pipeline argument: no juniors now means no seniors later.
  - Some, such as AWS CEO Matt Garman, called replacing juniors with AI "one of the dumbest things I've ever heard" [unverified; Aug 2025].
- **Where it stood:** the data pointed to fewer entry-level openings. The open question was whether this was cyclical or structural. Most commentators by mid-2025 said "both, with AI an increasing share."

### 4.4 Prompt engineering versus context engineering (the naming fight)
- **Case for the rename:**
  - "Prompt" suggests a short instruction typed into a chatbot (Willison's "inferred definition").
  - Real work in agents is assembling everything the model sees at each step: system instructions, retrieved documents, tool definitions, memory, conversation history, compacted state, examples (Karpathy's list).
  - It is a *systems* job (dynamic and programmatic), not a writing job (LangChain).
  - Long contexts fail in specific ways, so curation is an engineering problem (Breunig, Chroma).
  - Reasoning models made clever phrasing matter less and complete, well-chosen context matter more (Hylak, OpenAI's o1 guidance, Wharton).
- **Case against:**
  - It is the same skill renamed for status.
  - "Prompt engineering" always included context; RAG was already "context engineering" in 2023.
  - Constant rebranding confuses hiring managers and sells courses.
  - A deeper critique: if models keep improving, both the prompt and context layers will be automated by the agents themselves (agents fetching their own context via tools and MCP). Then the durable skill is designing the *environment* and the *verification*, not filling the window.
- **Hindsight:** the critique was half right. Within about six months the industry talked less about filling the context window and more about harnesses, specs, tool permissions, verification loops and orchestrating many agents: "agentic engineering." Context engineering was a real but short-lived stage. It named the moment when the human's job was still to feed the model, just before agents started feeding themselves.

### 4.5 Agents: "year of agents" versus "decade of agents"
- **Optimists:**
  - Altman (agents "join the workforce" in 2025).
  - Nvidia and Salesforce ("digital labor").
  - Microsoft (the "open agentic web," the "agent boss").
  - Zuckerberg.
- **Cautious:**
  - Karpathy ("decade of agents," Iron Man suits, partial autonomy).
  - Anthropic ("start simple; workflows before agents").
  - The METR results; the Devin disappointment (early 2025); Klarna.
- **Outcome by August 2025:** coding agents met or beat the optimists' timelines. Agents elsewhere (customer service, browser agents like Operator) met the pessimists'.
  - *The reason argued at the time:* code has fast, cheap, automatic verification (tests, compilers, CI), and the world is already text in a repository. Other domains lack both.
  - This "verifiability" explanation became one of the most important ideas for predicting which jobs agents reach next.

### 4.6 Productivity: real or illusion?
- **Real:**
  - Vendor and CEO claims (Google 25%+, Microsoft 20–30%, Salesforce 30%).
  - Anthropic's 79% automation share.
  - Startups with tiny teams reaching large ARR.
  - Ptacek's "serious users use agents."
- **Illusion, or not yet:**
  - METR (−19%, with a perception gap).
  - Stack Overflow 2025's trust decline and "almost right" frustration [unverified figures].
  - The MIT NANDA "95% of pilots" report [unverified].
  - DORA and others found AI adoption correlated with *lower* delivery stability [unverified as a 2024–25 citation].
- **Synthesis many people reached:** gains are real but uneven. They are largest for greenfield work, unfamiliar codebases, prototypes and small teams. They are smallest, or negative, for experts in large, familiar, high-standard codebases. Gains depend heavily on workflow skill (context, specs, tests), which is why "how you work with agents" itself became the job skill.

---

## 5. Signals of the next shift (toward agentic engineering)

These are things visible during June 2024 to August 2025 that pointed toward the next framing, in which humans design, direct and verify fleets of agents rather than writing code or prompts. Hindsight notes are marked.

1. **The unit of work grew from a keystroke to an hour.** Autocomplete (2023) gave way to chat edits (2024), then multi-file agent edits (Cursor/Windsurf, late 2024), then terminal agents (Claude Code, Feb 2025), then multi-hour autonomous runs (Opus 4's 7-hour Rakuten refactor, May 2025) and asynchronous cloud agents returning pull requests (Codex, Jules, the Copilot coding agent, May 2025). *Hindsight:* once a task takes hours, the human's role is assigning and reviewing work, not co-typing. That is the defining feature of agentic engineering.
2. **Parallelism became normal.** Codex's "many tasks in parallel," running several Claude Code instances in separate git worktrees [unverified as an April 2025 Anthropic best practice], Yegge's forecast of "agent clusters" in 2025 H2 and "agent fleets" by early 2026. *Hindsight:* managing several agents at once became an expected skill by 2026, and Yegge's timing was roughly right.
3. **Everyone built a terminal agent.** Claude Code (Feb/May), Codex CLI (Apr), Gemini CLI (June), Amp and others. *Hindsight:* the CLI form showed that the harness (tools, permissions, loop, memory files like CLAUDE.md) mattered as much as the model. "Harness engineering" became a term later.
4. **Tool access was standardized (MCP), so context-gathering could be automated.** Once agents could fetch their own context through tools, hand-building the context window started to become the agent's job. *Hindsight:* this is why "context engineering" as a human craft had a short peak. The human moved up to deciding which tools, which permissions and which sources of truth.
5. **Verification became the bottleneck.** METR's perception gap, the "almost right" frustration, Willison's "don't commit what you can't explain," the rise of evals courses (Hamel Husain and Shreya Shankar's "AI Evals for Engineers & PMs" became Maven's top-grossing course; "error analysis is the most important activity in evals"; https://www.lennysnewsletter.com/p/building-eval-systems-that-improve ; https://hamel.dev/blog/posts/evals-faq/evals-faq.pdf), and Karpathy's "speed up the generation–verification loop." *Hindsight:* the scarce human skill moved from generating to verifying and specifying.
6. **Specs came back.** Ben Hylak's "write a brief," GPT-4.1's literal instruction-following, AWS Kiro's spec-driven development (July 2025), Claude Code "plan mode" [unverified timing], and memory files (CLAUDE.md, AGENTS.md [unverified timing]). *Hindsight:* "spec-driven development" and writing precise intent became a core agentic-engineering skill, a return of software-design documents.
7. **Token cost became an engineering constraint.** Multi-agent at about 15× chat tokens, Cursor's pricing backlash, Claude Code's weekly rate limits for 24/7 users, and Manus's argument that KV-cache hit rate is the key production metric. *Hindsight:* "token economics" and budget-aware agent design became part of the job. Companies started weighing token spend against headcount (Benioff later spoke of large token budgets in place of hiring).
8. **Labs moved down into the application layer.** OpenAI's Windsurf bid, Anthropic's Claude Code, Google's Windsurf license and hires, and Anthropic cutting Windsurf's access. *Hindsight:* the labs' own agent products set the workflows that agentic engineers would use.
9. **Forward-deployed engineering took off.** FDE postings were up about 800% from January to September 2025 (FT), and labs built FDE teams. https://www.fastcompany.com/91435680/postings-for-this-ai-job-are-up-800 *Hindsight:* as building got cheaper, the scarce work became *deploying* agents into real organizations (data access, workflows, change management, evals). FDE postings grew more than 1,000% in 2026 (Lightcast via Fortune). https://www.fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/
10. **"AI-first" management memos made agent use a performance criterion.** Shopify, Duolingo and others put "reflexive AI usage" into performance reviews. *Hindsight:* this created demand for people who could set up AI workflows for teams (internal "AI enablement," platform teams for agents), a precursor of agentic-engineering roles inside companies.
11. **The entry-level squeeze.** SignalFire, the NY Fed and (just after the period) Stanford's "Canaries." *Hindsight:* the junior-to-senior apprenticeship model began to break, and "AI-native junior who supervises agents" emerged as the hoped-for replacement path. The 2026 data (SignalFire: new-grad hiring down about 65% from 2019) suggests the squeeze deepened.
12. **The vocabulary kept churning.** Prompt engineering (2023) gave way to AI engineer (2023–24), CHOP (2024), vibe coding (Feb 2025), context engineering (June 2025), and later agentic engineering (Karpathy's proposed successor to vibe coding, early 2026). *Hindsight:* each rename followed a change in **where the human sits in the loop**:
    - writing the instruction;
    - building the pipeline around the model;
    - feeding the model the right context;
    - designing and supervising agents that feed themselves.

    The pattern suggests the next rename will come when supervision itself is partly automated, for example agents reviewing agents with humans setting goals, constraints and acceptance criteria.

---

## 6. Sources

Primary (fetched and checked):
- Anthropic, "Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku" (2024-10-22): https://www.anthropic.com/news/3-5-models-and-computer-use
- Anthropic, "Introducing the Model Context Protocol" (2024-11-25): https://www.anthropic.com/news/model-context-protocol
- Anthropic, "Building effective agents" (2024-12-19): https://www.anthropic.com/engineering/building-effective-agents
- Anthropic, "Claude 3.7 Sonnet and Claude Code" (2025-02-24): https://www.anthropic.com/news/claude-3-7-sonnet
- Anthropic Economic Index, software development (2025-04-28): https://www.anthropic.com/research/impact-software-development
- Anthropic, "Introducing Claude 4" (2025-05-22): https://www.anthropic.com/news/claude-4
- Anthropic, "How we built our multi-agent research system" (2025-06-13): https://www.anthropic.com/engineering/multi-agent-research-system

Primary (located in search results; contents confirmed only through excerpts or coverage):
- OpenAI, "Learning to reason with LLMs" (2024-09-12): https://openai.com/index/learning-to-reason-with-llms/
- OpenAI, "Introducing Codex" (2025-05-16): https://openai.com/index/introducing-codex/
- Karpathy, vibe coding post (2025-02-02): https://x.com/karpathy/status/1886192184808149383
- Yegge, "The Death of the Junior Developer": https://sourcegraph.com/blog/the-death-of-the-junior-developer
- Yegge, "The death of the stubborn developer": https://sourcegraph.com/blog/the-death-of-the-stubborn-developer
- Yegge, "Revenge of the junior developer" (2025-03-22): https://sourcegraph.com/blog/revenge-of-the-junior-developer
- Ben Hylak, "o1 isn't a chat model (and that's the point)": https://www.latent.space/p/o1-skill-issue
- Mollick, "Getting started with AI: Good enough prompting": https://www.oneusefulthing.org/p/getting-started-with-ai-good-enough
- Wharton GAIL Prompting Science Report 1: https://arxiv.org/abs/2503.04818v1 ; Report 2: https://arxiv.org/abs/2506.07142v1 ; https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/
- Cognition, "Don't Build Multi-Agents" (2025-06-12): https://cognition.ai/blog/dont-build-multi-agents ; follow-up (2026): https://cognition.com/blog/multi-agents-working
- LangChain, "The rise of 'context engineering'" (2025-06-23): https://blog.langchain.com/the-rise-of-context-engineering ; "How and when to build multi-agent systems": https://blog.langchain.com/how-and-when-to-build-multi-agent-systems
- Drew Breunig, "How Long Contexts Fail" (2025-06-22): https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html ; "Prompts vs. Context" (2025-06-25): https://www.dbreunig.com/2025/06/25/prompts-vs-context.html ; "Why 'Context Engineering' Matters" (2025-07-24): https://www.dbreunig.com/2025/07/24/why-the-term-context-engineering-matters.html
- Simon Willison, "Context engineering" (2025-06-27): https://simonwillison.net/2025/Jun/27/context-engineering/ ; "How to fix your context" (2025-06-29): https://simonwillison.net/2025/Jun/29/how-to-fix-your-context/ ; on Yegge (2024-07-12): https://www.simonwillison.net/2024/Jul/12/the-death-of-the-junior-developer ; on von Ahn (2025-05-26): https://simonwillison.net/2025/May/26/luis-von-ahn-on-linkedin/
- Chroma, "Context Rot" (2025-07-14): https://research.trychroma.com/context-rot ; https://github.com/chroma-core/context-rot
- METR, early-2025 AI and experienced OSS developers (2025-07-10): https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- Karpathy, "Software Is Changing (Again)" coverage: https://www.latent.space/p/s3 ; https://saanyaojha.substack.com/p/llms-mainframes-and-the-iron-man ; https://analyticsindiamag.com/global-tech/2025-is-not-the-year-of-ai-agents/
- Cursor, Series C post: https://cursor.com/blog/series-c
- SignalFire State of Talent 2025: https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025 ; 2026: https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026
- Microsoft Build 2025: https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/
- Hamel Husain and Shreya Shankar, evals FAQ: https://hamel.dev/blog/posts/evals-faq/evals-faq.pdf

Press and secondary:
- Fortune, Google code (2024-10-30): https://fortune.com/2024/10/30/googles-code-ai-sundar-pichai/
- Entrepreneur, Google 25%: https://entrepreneur.com/business-news/google-recruits-ai-to-write-25-of-its-code-earnings-call/482167
- TechCrunch, computer use: https://techcrunch.com/2024/10/22/anthropics-new-ai-can-control-your-pc
- ITPro, Benioff no hires: https://www.itpro.com/software/development/maybe-we-arent-going-to-hire-anybody-this-year-marc-benioff-says-salesforce-might-not-hire-any-software-engineers-in-2025-as-the-firm-reaps-the-benefits-of-ai-agents
- The Register, Salesforce Q4: https://www.theregister.com/2025/02/27/salesforce_misses_revenue_guidance/
- Entrepreneur, Zuckerberg: https://www.entrepreneur.com/business-news/meta-developing-ai-engineers-to-write-code-instead-of-humans/485806 ; Futurism: https://futurism.com/the-byte/zuckerberg-automate-coding-ai
- VentureBeat, o1 prompting: https://venturebeat.com/ai/how-to-prompt-on-openai-o1/ ; reasoning prompting: https://venturebeat.com/business/do-new-ai-reasoning-models-require-new-approaches-to-prompting
- Fortune, Andreessen Sputnik: https://fortune.com/2025/01/27/marc-andreessen-deepseek-sputnik-ai-markets/ ; Bloomberg, Nvidia rout: https://www.bloomberg.com/news/articles/2025-01-27/asml-sinks-as-china-ai-startup-triggers-panic-in-tech-stocks ; Tom's Hardware: https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-loses-usd589-billion-in-market-cap-broad-stock-plunge-triggered-by-deepseek-ai-release
- The New Stack, vibe coding: https://thenewstack.io/vibe-coding-is-passe/ ; https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/ ; Know Your Meme: https://knowyourmeme.com/memes/vibe-coding ; AOL/BI, Karpathy "never felt more behind": https://www.aol.com/news/guy-coined-vibe-coding-now-172146964.html
- TechCrunch, Claude 3.7: https://techcrunch.com/2025/02/24/anthropic-launches-a-new-ai-model-that-thinks-as-long-as-you-want ; DevClass, Claude Code preview: https://www.devclass.com/ai-ml/2025/02/27/anthropic-previews-claude-code-agentic-coding-capable-but-costly/1622996
- Fortune, Amodei 90%: https://fortune.com/2025/03/13/ai-transforming-software-development-jobs-meta-ibm-anthropic/ ; Business Insider NL: https://www.businessinsider.nl/anthropics-ceo-says-that-in-3-to-6-months-ai-will-be-writing-90-of-the-code-software-developers-were-in-charge-of/ ; Futurism follow-up: https://futurism.com/six-months-anthropic-coding ; LessWrong: https://www.lesswrong.com/posts/prSnGGAgfWtZexYLp/ ; Daring Fireball: https://daringfireball.net/linked/2026/03/13/amodei-ai-code-claim-chowder
- TechCrunch, OpenAI adopts MCP: https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data ; The Batch: https://www.deeplearning.ai/the-batch/openai-adopts-model-context-protocol-to-boost-llm-tool-integration ; Neowin, Google MCP: https://www.neowin.net/amp/google-announces-support-for-anthropics-mcp-standard-for-gemini-models-and-sdk/ ; BankInfoSecurity: https://bankinfosecurity.com/ai-giants-adopt-anthropics-standard-to-connect-apps-agents-a-28052
- Fortune, Shopify memo: https://fortune.com/2025/04/08/shopify-ceo-ai-automation-no-new-hires-tech-jobs/ ; Forrester: https://www.forrester.com/blogs/what-you-can-learn-from-shopifys-ceos-memo-on-workforce-ai/
- TechRepublic, prompt engineering obsolete (WSJ): https://www.techrepublic.com/article/news-prompt-engineering-ai-jobs-obsolete/ ; Salesforce Ben: https://www.salesforceben.com/prompt-engineering-jobs-are-obsolete-in-2025/ ; Entrepreneur: https://entrepreneur.com/business-news/ai-is-taking-over-for-prompt-engineers/490762 ; Fortune (2025-05-07): https://fortune.com/2025/05/07/prompt-engineering-200k-six-figure-role-now-obsolete-thanks-to-ai/
- The Register, Duolingo: https://www.theregister.com/2025/04/29/duolingo_ceo_ai_first_shift ; Fortune (June 9): https://fortune.com/2025/06/09/duolingo-ceo-surprised-backlash-ai-first-company-announcement/ ; Fortune (Aug 18): https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/
- Bloomberg, Klarna: https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service ; CMSWire: https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/
- Fortune, Microsoft layoffs (May): https://fortune.com/2025/05/14/microsoft-layoffs-hit-coders-hardest-with-ai-costs-on-rise/ ; Bloomberg: https://www.bloomberg.com/news/articles/2025-05-14/microsoft-layoffs-hit-software-engineers-as-industry-touts-ai-savings ; https://www.bloomberg.com/news/articles/2025-05-17/microsoft-layoffs-highlight-ai-driven-hiring-pauses ; Fortune (July): https://fortune.com/2025/07/02/microsoft-layoffs-9000-ai/
- The Batch, Codex: https://www.deeplearning.ai/the-batch/openai-introduces-codex-a-multi-agent-cloud-based-software-engineering-tool-in-chatgpt ; VentureBeat: https://venturebeat.com/technology/openai-launches-research-preview-of-codex-ai-software-engineering-agent-for-developers-with-parallel-tasking
- InfoQ, Build: https://www.infoq.com/news/2025/05/microsoft-build-2025
- TechCrunch, SignalFire: https://techcrunch.com/?p=3012091
- Axios, "A white-collar bloodbath": https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic ; follow-up: https://www.axios.com/2025/05/30/ai-jobs-replace-humans-ceos-amodei
- Bloomberg, Anysphere: https://www.bloomberg.com/news/articles/2025-06-05/anysphere-hailed-as-fastest-growing-startup-ever-raises-900-million ; Crunchbase: https://news.crunchbase.com/ai/anysphere-cursor-venture-funding-thrive/ ; TechCrunch: https://techcrunch.com/?p=3015707
- Fortune, Jassy memo: https://fortune.com/2025/06/17/amazon-jassy-gen-ai-technology-jobs-layoffs/ ; The Register: https://theregister.com/2025/06/18/amazon_ceo_warns_ai_job_cuts
- The Decoder, Lütke and Karpathy: https://the-decoder.com/shopify-ceo-and-ex-openai-researcher-agree-that-context-engineering-beats-prompt-engineering/ ; dev.to: https://dev.to/sudarshangouda/prompt-engineering-is-slowly-becoming-context-engineering-3ije ; Zep: https://blog.getzep.com/what-is-context-engineering/
- NBC/CNBC, majors' unemployment: https://www.nbcnewyork.com/news/business/money-report/college-majors-with-the-best-and-worst-employment-prospects-philosophy-now-outranks-finance/6267486/ ; EIG critique: https://agglomerations.eig.org/p/a-viral-chart-on-recent-graduate
- The Register, METR: https://www.theregister.com/2025/07/11/ai_code_tools_slow_down/ ; InfoWorld: https://www.infoworld.com/article/4020931/ai-coding-tools-can-slow-down-seasoned-developers-by-19.html
- TechCrunch, Windsurf: https://techcrunch.com/2025/07/11/windsurfs-ceo-goes-to-google-openais-acquisition-falls-apart ; The Batch: https://www.deeplearning.ai/the-batch/google-cognition-carve-up-windsurf-after-openais-failed-3b-acquisition-bid/ ; ITPro: https://www.itpro.com/software/development/openais-plan-to-acquire-ai-coding-startup-windsurf-ended-in-disaster-heres-how-the-deal-fell-apart ; Fortune: https://dc.fortune.com/2025/07/11/the-exclusivity-on-openais-3-billion-acquisition-for-coding-startup-windsfurf-has-expired/
- Fortune, Benioff interview (2025-07-30): https://fortune.com/2025/07/30/salesforce-marc-benioff-interview-ai-agents-productivity-unemployment-future-work/ ; ITPro, Salesforce flat engineering hiring: https://www.itpro.com/business/business-strategy/marc-benioff-salesforce-software-engineering-hiring-flat-ai ; ITPro, 4,000 support cuts: https://www.itpro.com/uk/technology/artificial-intelligence/marc-benioff-says-salesforce-has-already-cut-4-000-customer-support-staff-for-ai-agents-and-workforce-productivity-hasnt-dipped
- Fortune, GPT-5 router backlash: https://fortune.com/2025/08/12/openai-gpt-5-model-router-backlash-ai-future/ ; Tom's Hardware: https://www.tomshardware.com/tech-industry/artificial-intelligence/chatgpt-users-revolt-over-gpt-5-release-openai-battles-claims-that-the-new-models-accuracy-and-abilities-fall-short
- Fast Company, FDE postings +800%: https://www.fastcompany.com/91435680/postings-for-this-ai-job-are-up-800 ; eWeek: https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/ ; Fortune (2026): https://www.fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/
- Lenny's Newsletter, evals: https://www.lennysnewsletter.com/p/building-eval-systems-that-improve
- Understanding Data, six waves summary: https://understandingdata.com/posts/six-waves-of-ai-coding/

**Items that need checking before quoting** (taken from training knowledge, marked [unverified] above):
- Claude 3.5 Sonnet date (2024-06-20).
- Devin GA and Answer.AI's evaluation.
- o3's ARC-AGI numbers.
- Altman's "Reflections" quote.
- LinkedIn Jobs on the Rise 2025.
- GPT-4.1 and GPT-4.5 details.
- Codex CLI date.
- Garry Tan's 95% stat.
- Willison's vibe-coding post wording.
- Ptacek's essay wording.
- Gemini CLI details.
- Philipp Schmid's post.
- The Manus post.
- Kiro.
- The Replit database incident.
- Claude Code subagents and rate limits.
- Stack Overflow 2025 figures.
- Lovable and Replit ARR.
- MIT NANDA report.
- Stanford "Canaries" figures.
- Dohmke's quote.
- Matt Garman's quote.
- Meta's pay packages.
- Benioff's "30–50%".
- The exact Karpathy Software 3.0 phrasings ("people spirits," "decade of agents," "leash").
