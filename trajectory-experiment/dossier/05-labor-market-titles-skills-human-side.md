# 05 — Cross-period trajectory: job titles, skills, the software-engineering labor market, productivity evidence, and the human side (March 2023 → December 2026)

*Research file 5 of 5. Compiled 12 December 2026. Cross-period by design: each theme runs chronologically from GPT-4 (14 March 2023) to today, with time series wherever the data allowed.*

## How to read this file (provenance legend)

This file is meant to show **trajectories**, not snapshots. Every figure is dated. Provenance markers:

- **[S]**: found in web search results during this session (12 Dec 2026), with the source named. Many of these come from secondary coverage of a primary report; where that is so, it is said.
- **[bk]**: from the researcher's background knowledge (training data through about mid-2026). It was **not re-verified** in this session. The general fact is believed reliable; treat exact figures as **[unverified]** until checked.
- **[unverified]**: a claim that came up but could not be confirmed, or where sources conflict.

**Research limits (be honest with the writer):** WebFetch could not reach any domain from this sandbox (every host failed DNS resolution), so no primary page was opened directly; all [S] items come from search-result summaries. The shared web-search budget for the session ran out after about 27 searches, well short of the 35–50 planned. As a result some well-known 2023–2025 numbers are carried as [bk], and some gaps remain (named below). Figures from **July–December 2026** (the writing model's blind spot) are marked **★ post-cutoff** so they stand out.

---

## 1. Job titles over time

### 1.1 The arc of "prompt engineer" (2023 → 2026): from hottest job to a skill everyone is assumed to have

**What people believed at the time.** In early 2023 "prompt engineer" was sold as the new job ChatGPT would create: a role for non-programmers who could "talk to" models. Andrej Karpathy's tweet of January 2023, "The hottest new programming language is English," became its slogan [bk]. Anthropic's job ad for a "Prompt Engineer and Librarian," paying **$175,000–$335,000**, was cited in nearly every story [bk; widely reported by Bloomberg, Washington Post and others in Feb–Mar 2023. The $335k ceiling could not be re-confirmed in this session's search, which surfaced "$200K+" framings instead (Fortune, May 2025)].

**Peak and decline, as data:**

| Date | Metric | Value | Source |
|---|---|---|---|
| Jan 2023 | Indeed job-seeker searches for "prompt engineer," per million searches | ~2 per million | [S] People Matters, citing WSJ citing Indeed |
| Apr 2023 | Same metric, peak | **144 per million** | [S] same |
| Apr 2023 | Google Trends "prompt engineering": abrupt spike | peak (Diginomica's reading) | [S] Diginomica |
| 23 Jul 2023 | Google Trends "prompt engineering" index | 100 (peak in one Datawrapper reading) | [S] Datawrapper chart |
| 30 Nov 2023 | Bloomberg headline: "A Year After ChatGPT, Everybody Still Wants Prompt Engineers" | qualitative peak of the hype | [S] Bloomberg |
| Mar 2024 | IEEE Spectrum: "AI Prompt Engineering Is Dead" (argument: models optimize their own prompts better than humans do) | qualitative turn | [S] title; [bk] date |
| 14 Apr 2024 | Google Trends "prompt engineering" index | 38 (down from 100) | [S] Datawrapper |
| 2024–25 | Indeed search interest for the role | "flatlining at about 20 to 30 searches per million" | [S] People Matters/WSJ |
| 2025 | Indeed prompt-engineer postings | ~3,000, described by Indeed VP of AI Hannah Calhoon as "minimal"/"flatlining" | [S] Entrepreneur; SalesforceBen citing WSJ |
| 2025 | LinkedIn study of 20,662 AI postings (arXiv 2506.00058) | 72 were prompt-engineer roles (**<0.5%**) | [S] arXiv |
| 7 May 2025 | Fortune: "prompt engineering, the $200K six-figure role, now obsolete thanks to AI" | headline | [S] Fortune |
| 2025 | Microsoft survey (reported by Fortune/Korn Ferry): prompt engineer ranked **second to last** among new AI roles companies were considering adding; AI trainers, AI data specialists and AI security roles near the top | ranking | [S] Korn Ferry "The Hottest Job of the Year Goes Cold". The survey's size (reportedly 31,000 workers in 31 countries, i.e. the 2025 Work Trend Index) is **[unverified]** |
| 2025 | Indeed economist (via Fast Company): the title "was never large enough to track mathematically" | qualitative | [S] Fast Company |
| Jun 2025 | Tobi Lütke and then Andrej Karpathy publicly prefer "context engineering" to "prompt engineering" | renaming moment | [bk] (Lütke: "the art of providing all the context for the task to be plausibly solvable by the LLM") |
| 2026 | "Context engineer" appears as a real title. Guides call it "the AI job title replacing prompt engineers in 2026" | see 1.4 | [S] Interview Guys; GitHub title-tracking issue |

**Key interpretive points for the writer:**
1. **The job was always small; the idea was big.** Even at the peak, Indeed's own economist says the title was too rare to track statistically. The prompt-engineer boom was mostly a *narrative* boom: search interest rose about 70x in four months, while postings never became a measurable share of jobs. This matters for forecasting: the next "hot title" may be similarly loud and thin.
2. **It did not die; it was absorbed.** The consensus framing by 2025 (TechSpot, Fortune, WSJ) was "prompt engineering is no longer a job but a skill." Red Hat's Tim Cramer (IEEE Spectrum) argued the work would continue under other names [S]. The rename chain is visible: prompt engineering (2023) → part of "AI engineering" (2023–24) → "context engineering" (mid-2025) → part of "agentic engineering"/harness design (2026).
3. **The half-life was about 18–24 months** from peak (Apr 2023) to the "obsolete" headlines (2024–May 2025).

### 1.2 The rise of "AI engineer" (2023 → 2026)

**Origin of the frame.** On 30 June 2023 Shawn "swyx" Wang published "The Rise of the AI Engineer" (Latent Space). It argued that a new class of software engineer, building on foundation-model APIs rather than training models, would become the most in-demand engineering role, and would greatly outnumber ML engineers [bk]. The first AI Engineer Summit followed in October 2023 [bk]. Chip Huyen's O'Reilly book *AI Engineering* (Jan 2025) made the term official [bk].

| Date | Metric | Value | Source |
|---|---|---|---|
| Jan 2024 | LinkedIn Jobs on the Rise (US) 2024 | AI-related roles on the list; exact rank of "AI engineer" not confirmed | [unverified] |
| Jan 2025 | LinkedIn Jobs on the Rise (US) 2025 | **AI engineer #1**, AI consultant/strategist also high | [bk]; consistent with LinkedIn's 2026 statement that AI engineer is the fastest-growing title for young people "for the second year in a row" [S] |
| Mar 2024 | Median US "AI engineer" total comp (Levels.fyi-based summary) | **$295K** (peak) | [S] secondary summary of Levels.fyi |
| Jan 2025 | Same | $228,500 (−22%) | [S] same |
| Mar 2025 | Same | $277K (rebound) | [S] same |
| 2025 | Carta: AI-engineer salaries up 8.8% in six months | +8.8% | [S] Carta (headline) |
| Q3 2025 | Levels.fyi AI premium over non-AI peers, by level | Entry **6.2%**, engineer 11.9%, senior 14.2%, staff **18.7%** | [S] secondary summary of Levels.fyi Q3 2025 |
| 2024 → 2025 | Entry-level AI premium | ~11% → ~6% (shrinking); staff 16% → 19% (growing) | [S] secondary |
| H2 2025 | US software-engineer median total comp (all SWE) | $195,000 (+2.36% vs H1's $190,500) | [S] Levels.fyi 2025 End of Year Pay Report |
| Jul 2025 | Lightcast: postings asking for AI skills offer a salary premium | **28% (~$18,000)** | [S] Fortune (27 Jul 2025, URL slug) |
| 7 Jan 2026 | LinkedIn Jobs on the Rise (US) 2026 (job starts 1 Jan 2023–31 Jul 2025) | **AI engineer #1**, AI consultants & strategists #2, "founder" #9 (first time on list), data annotators on list, Head of AI growth noted | [S] LinkedIn/Dice/CBS/allwork.space |
| Jan 2026 | LinkedIn Skills on the Rise 2026 | **"AI engineering" #1** fastest-growing skill | [S] Yahoo/KATU |
| late 2024 → mid 2026 | Levels.fyi analysis for Let's Data Science: L3 ML/AI engineer pay vs non-AI peer | 1.34x → **1.29x**: "the AI pay premium has stopped growing" (AI Engineer title excluded for small samples) | [S] letsdatascience.com ★ |
| 22 Jan 2026 | Axios: AI jobs are "the labor market's surprising bright spot" | qualitative | [S] Axios |

**The pattern in pay is the most important part.** The AI premium is **growing at the top and shrinking at the bottom**: the entry-level premium roughly halved between 2024 and 2025 while the staff-level premium rose. By mid-2026 the overall premium for junior AI engineers had stopped growing. Read with the entry-level data in §3, this suggests "AI engineer" is becoming the default label for software work generally, not a scarce specialty, except at senior levels, where judgment about AI systems is still rare.

### 1.3 Forward-deployed engineer (FDE): the breakout title of 2025–26

A Palantir-born title (engineers placed with customers to build on the product) that OpenAI, Anthropic, Cohere, Salesforce and others took up in 2025 to get agents into production at enterprises.

| Date | Metric | Value | Source |
|---|---|---|---|
| Jan–Oct 2024 → Jan–Oct 2025 | FDE postings (Bloomberry/Revealera, ~1,000 postings) | **+1,165%** | [S] Scaler/Bloomberry |
| Jan → Sep 2025 | FDE postings (Indeed, reported by FT) | **+800%** | [S] Fast Company "Postings for this AI job are up 800%"; Interview Query |
| Q1 2025 → Q1 2026 | FDE demand (Paraform) | +350% ("quadrupled") | [S] Paraform |
| Apr 2025 → Apr 2026 | Indeed FDE postings | 643 → **5,330** (+729%) | [S] |
| ~2025–26 | India FDE postings | ~19x in a year | [S] Analytics India Mag; IBTimes |
| Jan–Aug 2026 vs Jan–Aug 2025 | Lightcast "forward-deployed" engineer postings | **>+1,000%**, vs +13% YoY for tech postings overall | [S] Fortune, 3 Sep 2026 ★ |
| 2026 | Pragmatic Engineer: "Is the FDE role becoming less desirable?" | early sign of backlash (content not read) | [S] title only ★ |
| 2026 | KDnuggets: "AI's Hottest New Career, or Consulting With a Better Title?" | skeptical framing | [S] title |

**Interpretation:** FDE growth is the clearest market signal that in 2025–26 the bottleneck moved from *building models* to *deploying agents into messy organizations*. That is the same story as the MIT NANDA "95% of pilots" finding (§6). Absolute numbers are still small (thousands of postings), and by late 2026 skeptical pieces had appeared, which echoes the 2023–24 arc of prompt engineering.

### 1.4 The newer titles: context engineer, agent engineer, evals engineer, AI product engineer

| Date | Title / signal | Evidence | Source |
|---|---|---|---|
| 2023 | "LLM engineer," "applied AI engineer," "AI product engineer" emerge at startups; "ML engineer" postings start asking for LLM experience | qualitative | [bk] |
| Mar 2024 | Hamel Husain, "Your AI Product Needs Evals." Evals start to become a named discipline | essay | [bk] |
| 2024–25 | "AI solutions architect," "AI consultant/strategist," "Head of AI," "Director of AI" rise | LinkedIn 2026 list includes AI consultants & strategists (#2); Australia list has director of AI at #4 | [S] |
| Aug 2025 | Cognizant announces plan to hire/train ~1,000 "context engineers" | statement of intent, not measured postings | [S] via 2026 title guide |
| Jun–Sep 2025 | "Context engineering" named (Lütke, Karpathy June 2025; Anthropic engineering post "Effective context engineering for AI agents," Sept 2025) | renaming | [bk] |
| Feb 2026 | Vibe-coding jobs report: **181 listings, $160K median**; tool mentions Cursor 40, Claude Code 26, GitHub Copilot 20 | small-sample job-board count | [S] vibehackers.io |
| 2026 | "Agentic coding" appears in **~5% of Hacker News "Who Is Hiring" posts** | headline claim | [S] Refolk (title only; [unverified] detail) |
| Oct 2026 | "Context engineer" postings at USAA, Accenture Federal Services (15 Oct), n8n ("Internal Context Engineer," 14 Oct), Doctronic. Variants: "Agentic Context Engineer," "Principal AI Engineer, Context." 11 distinct postings in 60 days in one community tracker | small but real | [S] GitHub ai-curriculum-project issue #7 ★ |
| Nov 2026 | ZipRecruiter "Context Engineering" jobs pay band | **$116k–$190k** | [S] ZipRecruiter ★ |
| late Nov 2026 | Velza: 642 listings mention "context engineering" (skills field, not title) | count | [S] ★ |
| Sep 2026 | Agentic AI Foundation and Linux Foundation Education launch **Model Context Protocol Associate (MCPA)** certification | credentialing of agent-era skills | [S] ★ |
| Nov 2026 | "MCP engineer" is rarely a standalone title; MCP sits inside AI, platform and integration roles; BLS does not track it | qualitative | [S] eseospace ★ |

**Pattern:** Each new term goes through the same sequence within roughly 6–12 months: coined by a respected practitioner → adopted in vendor blog posts → appears as a skill keyword → appears as a niche title (a dozen postings) → certifications and courses arrive → skeptics say it is relabeled older work. "Context engineer" reached the certification stage (MCPA) within about 15 months of the term being popularized. This compression is itself evidence of how fast things now move.

### 1.5 The "expert AI trainer" economy: coding experts as data labelers

The lowest-status and fastest-growing "AI job" is not engineering: it is **domain experts, including software engineers, paid to write and grade training data** for frontier labs (Scale AI/Outlier, Surge AI, Mercor, Turing, Invisible, xAI "tutors").

| Date | Signal | Source |
|---|---|---|
| 2023–24 | Shift from low-wage generalist labeling to paid expert work (coders, PhDs) for RLHF and reasoning data | [bk] |
| Jun 2025 | Meta invests ~$14.3B for 49% of Scale AI; labs including Google and OpenAI reportedly cut back their work with Scale afterward | [bk] |
| Sep 2025 | xAI lays off ~500 generalist annotators while saying it will expand "specialist AI tutors" about 10x | [bk] |
| Oct 2025 | Mercor valued ~$10B; says it pays experts large sums daily (figure reported around $1.5M/day) | [bk; figure **[unverified]**] |
| Jan 2026 | **Data annotators** appear on LinkedIn Jobs on the Rise 2026 (US) | [S] |
| 2026 | Postings for senior engineers to "judge the quality of answers from coding agents," with written feedback and video walkthroughs (AI-evaluation contracts) | [S] job-board sample |
| 2025 | Microsoft survey: AI trainers among the *most* likely new roles companies are considering (prompt engineer second to last) | [S] Korn Ferry/Fortune |

**Why this matters for the essay:** for a laid-off or junior engineer in 2025–26, one of the most available "AI jobs" was teaching models to do the work that had displaced them. That is an unsettling and under-discussed piece of the human picture.

### 1.6 Aggregate AI-postings share: two time series

**Series A: Indeed AI Tracker (share of US Indeed postings mentioning AI/GenAI terms)**

| Date | Value | Source |
|---|---|---|
| 2023–2024 | AI-related language in **1.8%–2.4%** of US postings | [S] Dataconomy summary of Indeed |
| Jan 2025 (approx.) | GenAI terms in ~3 of every 1,000 postings (0.3%) | [S] Indeed Hiring Lab via search |
| Sep 2025 | **3.6%** | [S] Dataconomy citing Indeed Hiring Lab |
| End 2025 | **4.2%** (then a high) | [S] Indeed AI Tracker via search |
| 31 Aug 2026 | 6.74% | [S] secondary ★ |
| Sep 2026 | **7.2%** (another source: 7.3% on 30 Sep) | [S] Dataconomy ★ |
| mid-Nov 2026 | **7.8% (record)** | [S] Dataconomy, 7 Dec 2026; KuCoin/CryptoBriefing ★ |
| 2026 | 63% of US job titles linked to AI fall *outside* traditional tech occupations | [S] Indeed via search ★ |

Caveat noted in coverage: AI is mentioned in twice the *share* of ads; that does not mean twice as many AI jobs [S, digidai Nov 2026].

**Series B: Lightcast / Stanford AI Index (share of US postings requiring ≥1 of 400+ AI skills)**

| Data year (report) | Value | Source |
|---|---|---|
| 2022 (AI Index 2024) | ~2.0% | [bk] |
| 2023 (AI Index 2024) | ~1.6% (dip during the 2023 tech hiring slump) | [bk] |
| 2024 (AI Index 2025) | **1.8%**; US AI-skill demand +20% vs 2023; GenAI-skill demand ~4x 2023 (66,000+ GenAI postings in 2024 vs ~16,000 in 2023) | [S] Lightcast |
| 2025 (AI Index 2026, Apr 2026) | **2.5%** (Lightcast blog; 2.6% in Stanford's country table): +55% YoY, +72% vs 2022, ~+300% over a decade. Singapore leads at ~4.8% | [S] Lightcast "Four Takeaways from the 2026 Stanford AI Index" |
| 2024 → 2025 | **Agentic-AI skill cluster**: 0.06% → **0.23%** of postings (~90,000 US postings, +280%). Single term "agentic AI" in US AI jobs: 151 (2024) → 16,541 (2025) | [S] Lightcast; DEV.co graphic on Lightcast data |
| 2025 | **Chatbot-focused skills (ChatGPT, conversational AI) declined** in postings | [S] Lightcast |
| 2025 | Python in 258,674 US AI-related postings | [S] |
| Jan 2021 → May 2025 | Unique monthly postings requiring GenAI skills: 55 → ~10,000 | [S] Lightcast 2025 GenAI insights |

---

## 2. Skills demanded over time

Job ads are a lagging but honest indicator. The sequence below combines posting data with the tooling timeline.

### 2.1 Era table

| Period | What postings and hiring managers asked for | What was fading | Evidence |
|---|---|---|---|
| **H1 2023** | "Prompt engineering," "ChatGPT," OpenAI API, "creative writing + technical aptitude"; LangChain (released Oct 2022); vector DBs (Pinecone, Weaviate, Chroma); embeddings; "LLM experience" grafted onto ML-engineer postings | — | [bk]; LinkedIn prompt-engineer study lists prompting plus communication soft skills [S arXiv 2506.00058] |
| **H2 2023–2024** | RAG pipelines; LlamaIndex/LangChain; fine-tuning (LoRA/PEFT) on open models (Llama 2/3, Mistral); guardrails; "LLMOps"; vector search; evaluation begins to be listed; Python + TypeScript full-stack | Standalone "prompt engineer"; ChatGPT-as-skill | [bk]; Lightcast: GenAI-skill demand ~4x in 2024 [S] |
| **2025** | **Agents**, tool use and function calling; **MCP** (released Nov 2024, adopted by OpenAI in Mar 2025 and Google in Apr 2025 [bk]); **evals**; observability/tracing; "context engineering"; multi-agent orchestration; AI coding tools (Cursor, Copilot, Claude Code, Codex); RAG now assumed rather than a differentiator | Fine-tuning becomes niche for app builders; chatbot skills decline [S Lightcast]; LangChain-style frameworks criticized as overabstracted [bk] | Lightcast agentic cluster 0.06%→0.23% [S]; McKinsey 23% scaling agents [S] |
| **2026** | **Agent orchestration** and harness design; "daily-driver" fluency with Claude Code/Codex/Cursor (postings ask for a "power user, not someone who has only experimented") [S]; spec writing; evals as CI; sandboxing and agent security; MCP server building (MCPA cert, Sep 2026) [S]; reviewing agent output at scale; FDE skills (customer-facing deployment) [S] | Hand-written boilerplate; junior "ticket-taker" tasks; framework-specific prompt tricks | Stack Overflow 2026: 66% use coding assistants/agents, 26% use automated agent workflows; among agent users Claude Code 66%, Copilot 59% [S] ★ |

### 2.2 Notes on the 2026 skills picture

- **AI-tool fluency moved from "nice to have" to an explicit requirement within about 18 months.** In 2024 job ads rarely named coding assistants. By 2026 job boards had entire categories ("Claude Code Jobs: 1,000+ open roles," findmejobs; "350 Claude Code jobs," timoscout) [S]. Many postings still frame it as a "huge plus" rather than a hard requirement [S]. One national lab posting asked for people who can "use coding agents to plan and complete multi-step software engineering tasks" [S].
- **Candidate profiles vs job listings diverge.** A Feb 2026 job-board count had Cursor ahead of Claude Code in listings (40 vs 26). A Refolk analysis of US candidate profiles found Claude Code mentioned 4.5x as often as Cursor [S]. Candidates relabel themselves faster than employers rewrite job descriptions.
- **Interviews.** No reliable data was found on how often AI-tool use is tested in interviews [S: explicitly not found]. Anecdotally [bk], 2025–26 saw a split: some companies (e.g. Meta, reportedly from late 2025) allowed or required AI in coding interviews, while others went back to in-person whiteboards to prevent AI cheating. **[unverified]** as to scale.
- **Skills that rose in value as coding fell in cost (practitioner consensus, 2025–26) [bk]:** problem decomposition, specification writing, code review and verification, system design, testing and evals, domain knowledge, and "taste." This is the substance of Kent Beck's April 2023 remark: "90% of my skills just went to $0 and the leverage for the remaining 10% went up 1000x" [bk].

---

## 3. The software-engineering labor market

### 3.1 Overall SWE postings: Indeed software-development postings index (1 Feb 2020 = 100)

| Date | Index | Comment | Source |
|---|---|---|---|
| early 2022 | ~200+ (pandemic hiring peak) | roughly double the pre-pandemic level | [bk] |
| 2023 | fell steadily below 100 | post-ZIRP correction, layoffs | [bk] |
| mid-2025 | ~64–65; Indeed July 2025 coverage: tech postings ~**36% below** pre-pandemic | the trough period | [bk]/[S] (index "64–65 a year earlier" than Oct 2026) |
| May 2025 | **61.1** (reported low) | trough | [S] secondary (bluelinesearch/stackchief) |
| Aug 2026 | **74.4** (~26% below baseline); all postings just above pre-pandemic | software lags the overall market | [S] Indeed Hiring Lab US Labor Market Snapshot, Aug 2026 ★ |
| 9 Oct 2026 | 78.1 (~22% below) | +~21% YoY | [S] secondary ★ |
| 16 Oct 2026 | 78.9 | | [S] secondary ★ |
| Jul–Sep 2026 | *New* software postings (posted in past week) averaged 82.8, **down 6.6%** vs Apr–Jun while total postings rose | possible stalling | [S] DEV Community only; **[unverified]** ★ |

**The recovery is senior-only:**

| Date | Metric | Value | Source |
|---|---|---|---|
| Q2 2022 → Q2 2025 | Share of tech postings requiring 5+ years' experience | ~37% → ~42% | [bk; **unverified**] |
| Q1 2026 | Seniority mix of US software postings | **Senior ~69.3%; entry-level 4.5%** (the lowest entry-level share of any sector Indeed tracks; personal care is 91.3%) | [S] secondary citing Indeed |
| May 2025 → May 2026 | Share of the *increase* in software postings from senior roles | **71%** | [S] Indeed Hiring Lab, "The Labor Market Is Tilting Toward Seniority" (23 Jul 2026), via CNBC ★ |

### 3.2 Entry-level and new-grad hiring

| Date | Metric | Value | Source |
|---|---|---|---|
| 2023 → 2024 | Big Tech new-grad hiring | −25% YoY; **>−50% vs 2019** | [S] SignalFire State of Talent 2025 (20 May 2025) |
| 2024 | New grads' share of Big Tech hires | **~7%** (startups <6%) | [S] SignalFire 2025 |
| 2019 → 2025/26 | Entry-level hiring | **−65% at 12 "Tech Majors," −76% at early-stage startups** vs 2019. Total hiring at big tech −25% vs 2019, but *engineering* hiring only −11% | [S] SignalFire State of Talent 2026 (22 Jun 2026); TechCrunch 24 Jun 2026: "AI was supposed to kill engineering jobs but new data suggests they're the most resilient" |
| 2025–26 | "No-hire, no-fire" labor market; firms still hiring for growth do so "at around half their former rate, especially in roles like engineering" | qualitative | [S] Axios 25 Jan 2026; Entrepreneur; Computerworld |

**The tension the writer should keep:** SignalFire's 2026 data cuts *against* the simple "AI is replacing engineers" story (engineering hiring held up better than other functions) while *supporting* the "AI is closing the entry door" story (entry-level −65%). Both are true at once. The damage is concentrated at the bottom rung.

### 3.3 Academic evidence on juniors and AI

**Stanford "Canaries in the Coal Mine?" (Brynjolfsson, Chandar, Chen; ADP payroll data)**

| Date | Finding | Source |
|---|---|---|
| 26 Aug 2025 (v1) | Workers aged 22–25 in the most AI-exposed occupations saw a **13% relative employment decline** since late 2022 (Stanford's own later materials cite 15% at the July 2025 data vintage; some coverage uses 16% with firm controls). **Software developers aged 22–25: down nearly 20% from late-2022 peak.** Older workers in the same jobs were stable or growing. The decline is concentrated where AI *automates* rather than *augments*. Adjustment came through fewer hires, not layoffs; little wage effect | [S] The Register; LeadDev; Stanford DEL |
| 2025–26 | Monthly "Canaries Dashboard" launched | [S] |
| 22 Jun 2026 | Randal Olson analysis: "In AI-exposed jobs, only the youngest workers are losing ground" | [S] |
| 12 Aug 2026 (revision) | **Gap widened to 19%** as of June 2026 data. "We still don't see any widespread job displacement due to AI, but the earlier trends we identified hold up or even grow" (Brynjolfsson on X). Trend kept widening well after interest rates peaked, which weakens the "it's just rates" explanation | [S] Stanford DEL "No Widespread Displacement, but the AI Employment Gap for Young Workers Has Widened to 19%" ★ |
| Sep 2026 | Dashboard: US software developers aged 22–25 index **81.4** vs peak **101.6** (Oct 2022), down almost a fifth; the only age group below its starting level | [S] datahub.io analysis of dashboard ★ |
| 2026 | One blog claims the AI-exposed decline only becomes statistically clean from 2024 onward | [S] blog; **[unverified]** |

**Harvard: "Generative AI as Seniority-Biased Technological Change" (Hosseini & Lichtinger)**
- Résumé data on ~62 million workers at ~285,000 firms, 2015–2025. Adoption is identified by firms posting "GenAI integrator" jobs. **From 2023Q1, junior employment at adopting firms fell sharply relative to non-adopters, while senior employment kept rising** [S]. Presented at Stanford DEL on 22 Sep 2025; revised May 2026 [S].
- A specific magnitude often quoted in coverage (~7.7% relative junior decline within about six quarters) could **not be confirmed** [unverified]. The mechanism reported in coverage [bk]: fewer junior *hires* rather than more separations, concentrated in wholesale/retail and similar sectors.

**Other:** The Dallas Fed (separate data) also finds the young-worker decline comes from a collapse in hiring rather than layoffs [S, via datahub summary]. S&P Global (Dec 2025): "AI eliminating entry-level tech jobs, with effects still in early stages" [S, title].

### 3.4 CS graduates and enrollment

**NY Fed "Labor Market for Recent College Graduates"**

| Release (data year) | Computer science unemployment | Computer engineering unemployment | All recent grads | Source |
|---|---|---|---|---|
| Feb 2025 (2023 data) | **6.1%** | **7.5%** | ~5.8% (approx.) | [S] described as older figures; [bk] overall |
| Feb 2026 (2024 data) | **7.0%** (tied 4th-highest of 73 majors); underemployment 19.1%; early-career median wage $87,000 | **7.8%** (2nd-highest, behind anthropology 7.9%; fine arts 7.7%); underemployment 15.8%; median $90,000 | — | [S] multiple secondary readings of the NY Fed table |
| Nov 2026 (Q3 2026 headline) | — | — | **5.2%** recent-grad unemployment (lowest in more than a year) vs 4.0% all workers; underemployment **42.5%** | [S] ★ |

**The paradox to keep:** CS grads have *high unemployment but low underemployment and high pay*. Those who land jobs land good ones; more fail to land at all. That fits a market that stopped hiring juniors rather than one that cut pay.

**Enrollment:**

| Date | Metric | Value | Source |
|---|---|---|---|
| 2010s → 2023 | CS undergrad enrollment boom (roughly doubled over the decade) | — | [bk] |
| Fall 2025 | NSC: undergrad computer & information science enrollment at four-year colleges | **−8.1%** (≈659,700 → 606,100), steepest drop of any field; graduate CIS **−14.0%** (~190,000) | [S] National Student Clearinghouse via search |
| 2025–26 | CRA survey: share of computing units reporting enrollment declines | **62%** (19% steady, 13% up), ~130 units | [S] |
| 2025–26 | Jacob Light (Stanford): CS course enrollment across 1,019 institutions | **−4.6%**, first decline in about 20 years; "a warning sign rather than proof" | [S] TheNextWeb; Startup Fortune ★ (spring 2026) |
| Fall 2025 | Students shifting into adjacent AI/data programs: >35,000 enrolled, up from a few hundred in 2020 (NSC's Sarah Karamarkovich) | — | [S] |

### 3.5 Layoffs

**layoffs.fyi (tech, global)**

| Year | Employees laid off | Source |
|---|---|---|
| 2022 | ~165,000 | [bk] |
| 2023 | **~262,000–266,000 (record)** | [S] |
| 2024 | ~152,000–154,000 | [S] |
| 2025 | **~122,600** | [S] |
| 2026 (1 Jan–27 Nov) | **150,717 at 375 companies**, already 23% above all of 2025; the tracker page later showed 163,748 across 395 companies | [S] ★ |

**Challenger, Gray & Christmas: US announced job cuts *citing AI* (all industries)**

| Period | AI-cited cuts | Source |
|---|---|---|
| 2023–2024 | AI first tracked as a stated reason (2023); small numbers | [bk] |
| 2025 (full year) | ~55,000 | [bk; **unverified**] |
| Jan–Sep 2026 | **120,136 (21% of all cuts; the most common stated reason)** | [S] Challenger 1 Oct 2026 report via search ★ |
| Oct 2026 | "Market/economic conditions" overtook AI as the top reason for the month; YTD AI 121,401 (~20%) | [S] ★ |
| Nov 2026 | **20,992 (28% of the month's cuts)**; insurers and consumer products (P&G, Allstate) cited; YTD reportedly 142,393 | [S] ★ (YTD figure **[unverified]**) |
| — | Caveat repeated in coverage: "AI-cited" ≠ AI-caused ("AI washing") | [S] |

### 3.6 What companies said about engineering headcount, by date

| Date | Who | Statement | Source |
|---|---|---|---|
| Aug 2024 | Matt Garman (AWS CEO), leaked internal talk | In about 24 months, most developers may not be coding; the job shifts to understanding customers | [bk] |
| Oct 2024 | Sundar Pichai | More than a quarter of new code at Google is AI-generated (then reviewed by engineers) | [bk] |
| Dec 2024–Feb 2025 | Marc Benioff | Salesforce would hire no new software engineers in 2025, citing AI productivity gains (~30%) | [bk] |
| Jan 2025 | Mark Zuckerberg (Joe Rogan podcast) | In 2025 Meta will have AI that can act as a "mid-level engineer" | [bk] |
| Mar 2025 | Dario Amodei (CFR) | In 3–6 months AI writes 90% of code; in 12 months "essentially all" | [bk] |
| Apr 2025 | Tobi Lütke (Shopify memo) | "Reflexive AI usage is now a baseline expectation"; teams must show why AI can't do the work before asking for headcount | [bk] |
| Apr 2025 | Duolingo (Luis von Ahn) | "AI-first" memo: phase out contractors for work AI can do | [bk] |
| Apr 2025 | Satya Nadella | 20–30% of code in Microsoft repos written by AI | [bk] |
| Apr 2025 | Pichai | "Well over 30%" of new Google code AI-generated | [bk] |
| May 2025 | Amodei (Axios) | AI could eliminate half of entry-level white-collar jobs and push unemployment to 10–20% within 1–5 years | [bk] |
| Jun 2025 | Andy Jassy memo | Amazon's corporate workforce expected to shrink over the next few years because of AI | [bk] |
| Jun 2025 | Pichai (Lex Fridman) | ~10% engineering-velocity gain from AI at Google | [bk] |
| Aug 2025 | Garman | Replacing junior staff with AI is "the dumbest thing I've ever heard"; juniors are cheapest and most AI-native | [bk] |
| Oct 2025 | Amazon | ~14,000 corporate cuts | [S] (video caption) / [bk] |
| Jan 2026 | Amazon | ~16,000 more corporate cuts | **[unverified]** (search could not confirm) |
| 2025–26 | Amazon, Microsoft, Meta | AI cited as a reason for layoff rounds; analysts call some of it "AI washing" | [S] Fast Company/Built In |
| Nov 2026 | P&G, Allstate and others | AI-linked multi-year headcount plans (2027) | [S] Challenger coverage ★ |

---

## 4. Productivity evidence over time

The evidence runs in a recognizable sequence: **(1) lab RCTs on toy tasks show big speedups (2023) → (2) field experiments show moderate gains, concentrated in juniors (2024) → (3) a careful RCT on experts in mature codebases shows a *slowdown* plus a perception gap (Jul 2025) → (4) organizational data shows throughput up but review load, instability and churn also up (2024–25) → (5) by 2026 the tools improved so much and became so embedded that clean RCTs broke down (METR Feb 2026).**

| Date | Study / claim | Design | Result | Source |
|---|---|---|---|---|
| Feb 2023 (study run May–Jun 2022) | Peng, Kalliamvakou, Cihon, Demirer: "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot" | RCT, 95 professional devs, write an HTTP server in JavaScript | **55.8% faster** (71.17 vs 160.89 min; 95% CI 21–89%); completion 78% vs 70% | [S] arXiv 2302.06590; GitHub blog |
| 2023 | GitHub marketing: devs "up to 55% faster" | the RCT, widely generalized | — | [bk] |
| 2024 (Sep) | Cui, Demirer, et al.: "The Effects of Generative AI on High-Skilled Work" | 3 field experiments (Microsoft, Accenture, a Fortune 100 firm), ~4,800 devs | ~**26% more completed tasks**; larger gains for less experienced and newer devs | [bk; **unverified** in this session] |
| 2024 | Google internal RCT (~96 engineers, enterprise task) | RCT | ~21% faster | [bk; **unverified**] |
| Oct 2024 | DORA 2024 Accelerate State of DevOps | survey ~3,000 | ~76% use AI for at least one task; every 25% rise in AI adoption is associated with **−7.2% delivery stability** and **−1.5% throughput**; ~39% report little or no trust in AI code | [bk] |
| Feb 2025 | GitClear code-quality report | repo analytics | duplicated/copy-pasted code rising sharply; "moved" (refactored) code falling | [bk; magnitudes **unverified**] |
| Apr 2025 | Anthropic Economic Index (software dev): 79% of Claude Code conversations are "automation" (vs 49% on Claude.ai); startups overrepresented | usage data | shows the move from assist to delegate | [bk] |
| 10 Jul 2025 | **METR RCT**: 16 experienced open-source devs, 246 real tasks in their own mature repos (Feb–Jun 2025, mostly Cursor + Claude 3.5/3.7) | RCT | **19% slower** with AI. Devs *expected* 24% faster and *afterwards believed* they had been ~20% faster | [S] METR; ScienceBlog |
| Jul 2025 | Faros AI "AI Productivity Paradox" (telemetry, ~10,000 devs) | observational | high-AI teams complete ~21% more tasks and merge ~98% more PRs, but **PR review time up ~91%**; no company-level gains | [bk; figures **unverified**] |
| Sep 2025 | **DORA 2025 "State of AI-assisted Software Development"** (~5,000 respondents, survey Jun 13–Jul 21 2025) | survey | **90% use AI at work (+14 pts)**; >80% report productivity gains; **~30% little or no trust** in AI code; "AI is an amplifier" of existing strengths and dysfunctions; throughput no longer hurt but stability still is | [S] Google blog; Splunk; TechTarget |
| Dec 2025 | Anthropic internal study "How AI is transforming work at Anthropic" (survey + interviews with its own engineers) | self-report | Claude used in ~60% of work, self-reported ~50% productivity gain; ~27% of AI-assisted work would not otherwise have been done; worries about losing deep skills and mentorship | [bk; figures **unverified**] |
| Jan 2026 | Anthropic Fellows RCT on skill formation (devs learning a new Python library with or without AI) | RCT | AI group scored notably lower (~17 points) on later comprehension quizzes, with little speed gain; those who used AI to *ask for explanations* did better than those who delegated | [bk; figures **unverified**] |
| 24 Feb 2026 | **METR update**: "We are Changing our Developer Productivity Experiment Design" | RCT redesign, 57 devs, 800+ tasks | The 2025 slowdown is "now outdated. Speedups now seem likely, but changes in developer behavior make our new results unreliable." Returning devs ~18% faster, but confidence intervals cross zero. **Many devs refused to take part because they did not want to work without AI**; 30–50% admitted withholding tasks they didn't want to do without AI | [S] METR Substack; METR on X ★ (Feb is pre-cutoff but late) |
| 2026 | InfoQ (Mar 2026) on DORA AI report | — | continued "amplifier" framing | [S] title |
| Oct 2026 | Stack Overflow 2026 (see §5) | survey | trust conditional on verifiability | [S] ★ |

**Vendor and executive claims (share of code written by AI), for contrast:** Google >25% (Oct 2024) → "well over 30%" (Apr 2025) [bk]; Microsoft 20–30% (Apr 2025) [bk]; Amodei's forecast of 90% within 3–6 months (Mar 2025) [bk]. By late 2025 and 2026, Claude Code's creator Boris Cherny and other lab engineers said publicly that nearly all their own code was agent-written [bk; **unverified** exact wording]. **Share of code written by AI is not productivity**, and the DORA, METR and Faros results show why: writing gets faster, while review, integration and stability absorb the gains.

**The perception gap is the single most important productivity finding for the essay:** in July 2025 experts *felt* 20% faster while being 19% slower. By February 2026 the same lab could not run the experiment, because developers would not work without the tools. The subjective change ran ahead of the measured one, and then made measurement impossible.

---

## 5. The human side

### 5.1 Adoption up, trust down: Stack Overflow Developer Survey time series

| Survey (pub. date) | Using or planning to use AI | Currently using | Favorable sentiment | Trust in AI accuracy | Other | Source |
|---|---|---|---|---|---|---|
| 2023 (Jun 2023) | ~70% | ~44% | ~77% | ~42% trust | first year AI asked | [bk]; trust figure [S] |
| 2024 (Jul 2024) | ~76% | ~62% | ~72% | ~43% trust | ~70% of professional devs did not see AI as a threat to their job | [bk]; trust [S] |
| 2025 (29 Jul 2025) | **84%** (Stack Overflow's blog: 80% using in workflows) | — | **60%** | **33% trust vs 46% distrust** (another reading: 29%); ~3% "highly trust" | **66% frustrated by "almost right, but not quite" answers**; 45.2% say debugging AI code is more time-consuming | [S] Stack Overflow blog; InfoWorld; VentureBeat |
| **2026 (6 Oct 2026)** | — | **66% use coding assistants or agents; 26% use automated agent workflows** | — | **48% trust output when they can easily verify it; 6.6% would trust AI for important decisions**; 16% extend trust to most non-critical tasks; source attribution needed to trust (93% in one reading, 79% in another) | Agent tools of choice: **Claude Code 66%, GitHub Copilot 59%** | [S] stackoverflow.blog 6 Oct 2026; The Register 10 Oct 2026 ("devs hooked on AI, but not totally sold on its judgment") ★ |

**Interpretation:** usage rose every year while favorability fell from about 77% to 60% (2023→2025), and by 2026 trust had become explicitly *conditional*: trust if I can verify, distrust for anything that matters. The emotional stance shifted from excitement (2023) to dependence with suspicion (2025–26). The Register's headline sums up 2026: "hooked on AI, but not totally sold on its judgment."

### 5.2 Work Trend Index and employer expectations

| Date | Finding | Source |
|---|---|---|
| May 2024 | Microsoft/LinkedIn Work Trend Index 2024: ~75% of knowledge workers use GenAI at work; ~78% bring their own AI tools ("BYOAI"); **66% of leaders would not hire someone without AI skills; 71% would rather hire a less experienced candidate with AI skills than a more experienced one without** | [bk] |
| Apr 2025 | Work Trend Index 2025: "Frontier Firm," "human-agent teams," every worker becomes an "agent boss"; new roles such as AI trainer and AI agent specialist | [bk]; prompt-engineer ranking [S] |
| Jan 2025 | WEF Future of Jobs 2025: 170M jobs created and 92M displaced by 2030 (net +78M); **39% of core skills expected to change by 2030**; AI/big data the fastest-growing skill; AI and ML specialists among the fastest-growing roles; ~40% of employers expect to cut staff where AI can automate tasks | [bk] |
| Nov 2025 | McKinsey State of AI 2025: 32% of respondents expect headcount decreases from AI next year, 43% no change, 13% increases | [S] |
| 2026 | McKinsey State of AI 2026 ("On the road to ROI"): **39%** expect AI-related declines (up from 32%), *but reported reductions over the past year "fell well short" of what last year's respondents anticipated* | [S] ★ |

That last McKinsey finding deserves emphasis: **expectations of job loss rise each year faster than actual job loss.** Workers experience the anticipation (hiring freezes, "prove AI can't do it" memos) before, and more than, the displacement itself.

### 5.3 Identity, meaning, skill atrophy, review burnout: dated qualitative record

| Date | Voice | What was said / found | Source |
|---|---|---|---|
| Apr 2023 | Kent Beck | "90% of my skills just went to $0 and the leverage for the remaining 10% went up 1000x" | [bk] |
| Jun 2024 | Steve Yegge, "The Death of the Junior Developer" | AI threatens the junior role first; seniors become reviewers of AI output | [bk] |
| Dec 2024 | Addy Osmani, "The 70% problem" | AI gets non-experts 70% of the way; the last 30% needs expertise that AI-dependent juniors may never build | [bk] |
| Feb 2025 | Karpathy coins "vibe coding": "fully give in to the vibes… forget that the code even exists" | throwaway-project framing that became a movement | [bk] |
| Feb 2025 | Microsoft Research/CMU (CHI 2025) survey of knowledge workers | higher confidence in GenAI is associated with *less* critical thinking; effort shifts to verification and "stewardship" | [bk] |
| Mar 2025 | Yegge, "Revenge of the Junior Developer" | reversal: AI-native juniors who adopt agents fastest may beat resistant seniors | [bk] |
| Mar 2025 | Annie Vella, "The Software Engineering Identity Crisis" | developers who identify as *builders* feel reduced to *reviewers/orchestrators*; grief over losing the craft | [bk] |
| Jun 2025 | MIT Media Lab, "Your Brain on ChatGPT" (EEG, essay writing) | "cognitive debt": lower engagement and recall in LLM-assisted writers | [bk] |
| Jun 2025 | Karpathy, YC AI Startup School "Software 3.0" talk | build "Iron Man suits, not Iron Man robots"; keep AI "on a leash"; "autonomy slider" | [bk] |
| Jul 2025 | Stack Overflow 2025 | 66% frustrated by "almost right" code; debugging AI code takes longer (45%) | [S] |
| Jul 2025 | METR | experts felt faster while being slower: the perception gap | [S] |
| Jul 2025 | Faros AI | PR review time up ~91% on high-AI teams: the *review burden* | [bk; unverified] |
| Oct 2025 | Simon Willison, "vibe engineering" | separate disciplined professional agent use from vibe coding; the work is managing agents with tests, specs and review | [bk] |
| Dec 2025 | Anthropic internal study | engineers report a productivity gain but worry about skill atrophy, fewer chances to mentor juniors, and an uncertain future ("automating myself out of a job" sentiments quoted) | [bk; quotes **unverified**] |
| late Dec 2025 | Karpathy | "I've never felt this much behind as a programmer. The profession is being dramatically refactored…": the most-quoted expression of speed anxiety from someone at the frontier | [bk; wording approximately as recalled, **unverify before quoting**] |
| Jan 2026 | Anthropic Fellows skill-formation RCT | delegating to AI while learning lowers comprehension; asking AI conceptual questions preserves it | [bk] |
| early 2026 | Karpathy proposes "agentic engineering" as the professional term (vs "vibe coding") | renaming toward discipline | [bk] |
| Jan 2026 | Steve Yegge, "Gas Town" (orchestrating dozens of coding agents) | the "manage a fleet" picture goes mainstream among enthusiasts; also widely described as exhausting and chaotic | [bk] |
| Feb 2026 | METR: devs refuse to work without AI even for pay | dependence as a behavioral fact | [S] |
| Oct 2026 | Stack Overflow 2026: only 6.6% trust AI for important decisions | trust is conditional | [S] ★ |
| Nov 2026 | Indeed: AI job ads double while worker reviews sour (digidai analysis) | widening gap between employer enthusiasm and worker sentiment | [S] title ★ |

**Recurring themes across 2023–2026:**
1. **Grief over craft.** "I miss writing code" and "I became a code reviewer for a machine." This intensified in 2025–26 as agents moved from autocomplete to doing whole tasks [bk; qualitative].
2. **Review burnout.** Output volume rose faster than review capacity: Faros's review-time finding, DORA's stability penalty, and "almost right" frustration [S/bk].
3. **Skill atrophy and the apprenticeship problem.** Juniors historically learned by doing the work AI now does. Evidence: the Anthropic skill-formation RCT, the MIT "cognitive debt" study, Osmani's 70% problem. The labor data in §3 shows the apprenticeship *pipeline* shrinking at the same time (entry-level 4.5% of software postings; −65% entry-level hiring at big tech).
4. **The senior/junior split.** The premium rises with seniority (Levels.fyi), 71% of the software-postings recovery is senior roles (Indeed), and 22–25-year-old developer employment is down about a fifth (Stanford). Yet some executives (Garman, Aug 2025) and writers (Yegge, Mar 2025) argued juniors are the *most* adaptable. The data so far favors seniors.
5. **Perpetual "behind-ness."** Even frontier practitioners (Karpathy, Dec 2025) described feeling unable to keep up. The tools, terms and best practices changed roughly every 6–9 months (see §6).

### 5.4 Reskilling programs and responses [mostly bk]

- 2023: DeepLearning.AI + OpenAI "ChatGPT Prompt Engineering for Developers" short course (Apr 2023) became one of the most-taken AI courses; universities and bootcamps launched prompt-engineering certificates [bk].
- 2023–24: IBM Institute for Business Value estimated ~40% of the workforce would need reskilling within three years because of AI (Aug 2023) [bk]. Gartner (Oct 2024): GenAI will require **80% of the engineering workforce to upskill through 2027** [bk].
- 2024–25: Big employers (Accenture, Cognizant, Infosys, TCS) announced mass GenAI training. Cognizant's ~1,000 "context engineers" plan (Aug 2025) [S].
- 2025–26: Coursera/edX report surging GenAI enrollments [S: AI Funding Tracker, "Generative AI Courses Drew 14 Enrolments a Minute"]; bootcamps contracted or closed as the junior market weakened [bk].
- 2026: MCPA certification (Sep 2026) [S]; students moved into AI/data programs as CS enrollment fell [S].
- Gap: no rigorous evaluation of whether any reskilling program improved placement for displaced or entry-level engineers was found [not found in this session].

---

## 6. Half-life of skills, and the hype–adoption gap

### 6.1 How fast AI-specific skills went stale (an inferred timeline)

No rigorous measurement of "half-life of AI engineering skills" was found. The often-quoted "tech skills have a half-life of ~2.5 years" (variously attributed to IBM, Deloitte and others) has murky origins and predates LLMs [bk; treat as folklore]. WEF's 39%-of-skills-change-by-2030 figure [bk] and LinkedIn's estimate that job skills will change ~65–70% by 2030 versus 2015 [bk; **unverified**] are the institutional figures.

What *can* be built from dated evidence is a "shelf life" of each headline skill: the time from peak buzz to being called obsolete, absorbed, or assumed.

| Skill / title | Peak buzz | "Absorbed/obsolete" signal | Approx. shelf life as a differentiator | Evidence |
|---|---|---|---|---|
| Prompt engineering (as a job) | Apr–Jul 2023 | Mar 2024 (IEEE "dead") → May 2025 (Fortune "obsolete") | ~12–24 months | §1.1 [S] |
| Prompt tricks ("think step by step," role prompts) | 2023 | reasoning models (o1, Sep 2024) internalize chain-of-thought | ~18 months | [bk] |
| LangChain-style chains | 2023 | 2024–25 criticism; shift to native tool calling and agent SDKs | ~18–24 months | [bk] |
| Fine-tuning for app builders | 2023–early 2024 | long context + RAG + better base models make it niche | ~18 months | [bk] |
| Naive RAG | 2023–24 | 2025: "RAG is assumed"; folded into "context engineering"/agentic search | ~24 months | [bk] |
| ChatGPT/chatbot skills in postings | 2023–24 | declined in 2025 postings | ~24 months | [S] Lightcast |
| "Vibe coding" | Feb–mid 2025 | early 2026 rebranded "agentic engineering"/"vibe engineering" | ~12 months | [bk] |
| Context engineering (term) | Jun–Sep 2025 | 2026: certified (MCPA), titled, and already blending into "harness engineering"/agent orchestration | ongoing | [S]/[bk] |
| FDE | 2025–26 | late 2026: "less desirable?"/"consulting with a better title?" | too early | [S] |

**Inferred pattern:** in this field the shelf life of a *named* skill fell from about 2 years (2023 skills) to about 1 year (2025 skills). The skills that kept their value across all four eras were **not LLM-specific**: software design, testing/verification, debugging, domain knowledge, communication with stakeholders, and evaluating outputs. That pattern is the strongest evidence-based answer to "what can engineers do about the speed of change": invest in the parts that each wave renamed but did not replace (evals ≈ testing; context engineering ≈ information architecture; agent orchestration ≈ delegation and review; FDE ≈ consulting plus engineering).

### 6.2 The hype–adoption gap inside ordinary companies

| Date | Source | Finding |
|---|---|---|
| 2023–24 | Gartner Hype Cycle | GenAI at the "peak of inflated expectations" (2023), entering the "trough of disillusionment" (2024–25) [bk] |
| Jun 2025 | Gartner | **>40% of agentic AI projects will be canceled by end of 2027** (costs, unclear value); "agent washing" widespread [bk] |
| 18 Aug 2025 | **MIT NANDA "The GenAI Divide: State of AI in Business 2025"** (150 interviews, 350-employee survey, 300 public deployments, Jan–Jun 2025) | **~95% of enterprise GenAI pilots deliver no measurable P&L return; ~5% achieve rapid revenue acceleration.** Main cause: systems that don't retain context, adapt or learn ("the learning gap"), not regulation or talent. Widespread "shadow AI" (employees using personal ChatGPT); the "90% of workers" figure often quoted is **[unverified]**. Small sample sizes are an obvious critique [S] |
| Nov 2025 | **McKinsey State of AI 2025** | **23%** scaling an agentic system somewhere; ≤10% in any one function; **39%** report any EBIT impact (mostly <5% of EBIT); ~6% "high performers" [S] |
| 2026 | **McKinsey State of AI 2026: "On the road to ROI"** | Large orgs (>$1B revenue) scaling agents **40% (up from 27%)**; positive EBIT contribution **37%, essentially flat**; 39% expect AI-related headcount declines (vs 32%), but past reductions fell short of expectations [S] ★ |
| 2025 | DORA 2025 | 90% individual adoption, but organizational outcomes depend on platform quality, data and process: "amplifier" [S] |
| 2026 | Indeed | 63% of AI-associated job titles are outside tech: diffusion into ordinary companies is happening through non-tech roles [S] ★ |

**The gap in one sentence:** between 2023 and 2026, *individual* adoption by developers went from ~44% to ~90%+ (Stack Overflow, DORA). *Enterprise-level* financial impact stayed roughly flat at about 4 in 10 companies reporting any EBIT effect (McKinsey 2025: 39%; 2026: 37%). And *labor-market* effects showed up first and most clearly in **who gets hired** (juniors), not in mass layoffs of engineers.

**Implication for the forward-looking essay:** the frontier (labs, AI-native startups, enthusiasts running fleets of agents) runs roughly 1–2 years ahead of the median enterprise. An engineer's anxiety is calibrated to the frontier's discourse; an engineer's job is mostly set by the median employer. That gap is both a source of unease ("I'm behind") and a buffer ("most companies are not there yet"). FDE growth (§1.3) shows the market paying people to close exactly that gap.

---

## 7. Cross-theme synthesis for the writer (patterns visible only as trajectories)

1. **Titles rename faster than work changes.** Prompt engineer → AI engineer → context engineer → agent/agentic engineer took about 3 years, but the underlying work (getting a probabilistic model to do something reliably inside a product) stayed recognizable. Each rename re-weighted it toward *systems and verification* and away from *wording*.
2. **Hot titles are loud and thin.** Prompt engineer peaked at 144 searches per million with never-measurable postings. FDE grew 800–1,165% but from hundreds to thousands. Context engineer: a dozen postings plus a certification. The *aggregate* AI share is what really grew: Indeed 1.8–2.4% (2023–24) → 7.8% (Nov 2026).
3. **The squeeze is age- and seniority-shaped, and it is getting stronger.** Canaries 13% (v1, Aug 2025) → 19% (Aug 2026). SignalFire new-grad −50% vs 2019 (2025 report) → entry-level −65% (2026 report). Indeed entry-level 4.5% of software postings (Q1 2026); 71% of the recovery is senior (2026).
4. **The overall SWE market bottomed in mid-2025 and is recovering slowly** (Indeed index ~61 → ~78 by Oct 2026, still about 22% below Feb 2020), while layoffs *rose* again in 2026 (150k+ by late Nov, above 2025), and AI became the most-cited reason for US job cuts (21% YTD through Sep 2026). Hiring and firing are being driven by different forces.
5. **Productivity evidence flipped twice:** +55% (2023 lab) → −19% (2025 experts) → "speedups likely but unmeasurable" (2026). The perception gap and refusal to work without AI are the durable findings.
6. **Adoption up, trust down, then trust made conditional:** favorability 77% → 72% → 60% (2023–25); 2026: 48% trust only if verifiable, 6.6% for important decisions.
7. **Expectations outrun reality:** McKinsey respondents expected more cuts than happened; the MIT NANDA 95% figure; Gartner's 40% agent-project cancellation forecast. The *anticipation* of displacement shapes hiring behavior (freezes, "prove AI can't do it") before measurable displacement.
8. **The advice changed every year** (see §8), and each piece of advice was half right: what it said to learn became table stakes within about a year.

---

## 8. Advice given to engineers, by date

*The drift in advice is itself data. Dates are of the statement. [bk] items are from background knowledge and should be checked before quoting verbatim.*

| Date | Who | Advice (paraphrase unless quoted) | Implied career bet | Provenance |
|---|---|---|---|---|
| Jan 2023 | Andrej Karpathy | "The hottest new programming language is English." | Natural-language prompting as a core skill | [bk] |
| Feb–Apr 2023 | Media / Anthropic job ad | Prompt engineering is a $175k–$335k job you can get without a CS degree | Become a prompt engineer | [bk]; [S] "$200K" framing |
| Apr 2023 | Andrew Ng / DeepLearning.AI + OpenAI | Take "ChatGPT Prompt Engineering for Developers"; learn to build with LLM APIs | Developers should learn prompting plus APIs | [bk] |
| Apr 2023 | Kent Beck | "90% of my skills just went to $0 and the leverage for the remaining 10% went up 1000x." Figure out which 10% you have | Re-evaluate which skills hold their value | [bk] |
| Jun 2023 | swyx, "The Rise of the AI Engineer" | Software engineers should become AI engineers: build products on foundation-model APIs; you don't need an ML PhD | AI engineering as a new role | [bk] |
| Nov 2023 | Bloomberg | "Everybody still wants prompt engineers" | Prompting is still hot | [S] |
| Feb 2024 | Jensen Huang (World Government Summit) | Kids shouldn't need to learn to program; AI makes "everybody a programmer" | Coding skill loses value | [bk] |
| Mar 2024 | IEEE Spectrum | "Prompt engineering is dead": models optimize prompts themselves | Don't bet on prompt crafting | [S] title |
| Mar 2024 | Hamel Husain | "Your AI product needs evals" | Learn evaluation and error analysis | [bk] |
| 2024 (general) | Practitioner consensus (Latent Space, courses, job ads) | Learn RAG, vector DBs, LangChain/LlamaIndex, fine-tuning basics | RAG/AI app engineer | [bk] |
| May 2024 | Microsoft/LinkedIn WTI 2024 | 66% of leaders won't hire without AI skills; 71% prefer a less experienced candidate with AI skills | AI literacy as a hiring filter | [bk] |
| Jun 2024 | Steve Yegge | "The Death of the Junior Developer": seniors become AI-output reviewers; juniors at risk | Move up to senior/reviewer skills | [bk] |
| Aug 2024 | Matt Garman (AWS) | Within ~24 months most developers may not be coding; learn to understand customers and innovate | Move from coding to product and customer | [bk] |
| Oct 2024 | Gartner | 80% of the engineering workforce must upskill by 2027 (AI engineering roles) | Upskill into AI engineering | [bk] |
| Dec 2024 | Anthropic, "Building effective agents" | Start simple; prefer workflows; use agents only where needed; composable patterns over frameworks | Learn agent design patterns, not frameworks | [bk] |
| Dec 2024 | Addy Osmani, "The 70% problem" | AI gets you 70%; the last 30% needs real engineering knowledge, so keep learning fundamentals | Fundamentals still matter | [bk] |
| Jan 2025 | WEF Future of Jobs 2025 | AI/big-data skills fastest-growing; 39% of skills change by 2030; lifelong learning | Continuous reskilling | [bk] |
| Jan 2025 | Mark Zuckerberg | AI will act as a mid-level engineer at Meta in 2025 | Mid-level coding is automatable | [bk] |
| Jan 2025 | Chip Huyen, *AI Engineering* | Foundation-model application engineering is a discipline: evals, RAG, agents, inference optimization | Systematic AI engineering | [bk] |
| Feb 2025 | Karpathy | "Vibe coding": give in to the vibes for throwaway projects | Natural-language-first building | [bk] |
| Mar 2025 | Dario Amodei | AI will write 90% of code within 3–6 months | Coding as a skill is being commoditized | [bk] |
| Mar 2025 | Steve Yegge | "Revenge of the Junior Developer": juniors who adopt agents fastest will win | Adopt agents aggressively, whatever your seniority | [bk] |
| Apr 2025 | Tobi Lütke (Shopify) | Reflexive AI use is a baseline expectation; prove AI can't do it before asking for headcount | Demonstrate AI leverage to stay employable | [bk] |
| May 2025 | Amodei (Axios) | Warns of half of entry-level white-collar jobs disappearing; urges preparation | Entry level is most at risk | [bk] |
| May 2025 | Fortune / WSJ / Indeed | Prompt engineering is "obsolete"; it's a skill, not a job | Fold prompting into other roles | [S] |
| Jun 2025 | Lütke, then Karpathy | Say "context engineering," not "prompt engineering": supply all the context the task needs | Learn context and information design for LLMs | [bk] |
| Jun 2025 | Karpathy, "Software 3.0" (YC) | Build partial-autonomy "Iron Man suits"; keep AI on a leash; learn all three paradigms (code, weights, prompts) | Human-in-the-loop product engineering | [bk] |
| Jul 2025 | METR | Be skeptical of felt productivity; measure | Calibrate your own AI use | [S] |
| Aug 2025 | Matt Garman (AWS) | Replacing juniors with AI is "the dumbest thing I've ever heard"; keep hiring and teaching juniors; learn how to learn | Juniors remain valuable; build learning skills | [bk] |
| Aug 2025 | MIT NANDA | Most pilots fail for lack of learning and integration: buy from specialized vendors, integrate deeply | Integration and deployment skills (FDE) | [S] |
| Sep 2025 | Anthropic, "Effective context engineering for AI agents" | Treat context as a finite resource; curate tools, memory and retrieval for agents | Context engineering as an agent discipline | [bk] |
| Sep 2025 | DORA 2025 | AI amplifies existing practices: invest in platforms, small batches, version control, clear AI policy | Engineering fundamentals plus platform work | [S] |
| Oct 2025 | Simon Willison, "vibe engineering" | Professional agent use needs tests, specs, code review and research skills: senior skills | Become an expert agent manager | [bk] |
| late 2025 | Andrew Ng (approx.) | Calls "don't learn to code" some of the worst career advice; everyone should learn to code with AI | Learn to code *with* AI | [bk; date approximate] |
| Dec 2025 | Karpathy | Feels "never this much behind"; the profession is being refactored; there is a new layer to master (agents, subagents, prompts, context, memory, tools, MCP, workflows) | Keep up with the agent stack | [bk; **verify wording**] |
| Jan–Feb 2026 | Yegge ("Gas Town"); Karpathy ("agentic engineering"); Claude Code/Codex users | Orchestrate many agents; your job is specifying, supervising and verifying | Agent orchestration / "manager of agents" | [bk] |
| Jan 2026 | LinkedIn Jobs/Skills on the Rise 2026 | AI engineering is the #1 rising skill; AI engineer the #1 rising job; founder appears for the first time | AI engineering; entrepreneurship as a fallback | [S] |
| Feb 2026 | METR | Speedups likely; devs won't work without AI | AI fluency is non-optional | [S] |
| 2026 | Job postings | "Power user" of Claude Code/Codex/Cursor required; agentic workflow experience | Daily-driver agent fluency | [S] |
| Jun 2026 | SignalFire / TechCrunch | Engineering is the most resilient function, but the entry level is down 65% | Get in via non-traditional paths; build proof of work | [S] |
| Aug 2026 | Stanford Canaries revision | No widespread displacement; young AI-exposed workers 19% behind | Early-career workers should seek augmentable rather than automatable work | [S] ★ |
| Sep 2026 | Fortune / Lightcast | FDE postings up >1,000%: combine engineering with customer-facing deployment | Become an FDE | [S] ★ |
| Sep 2026 | Agentic AI Foundation / LF | MCPA certification | Credential agent-integration skills | [S] ★ |
| Oct 2026 | Stack Overflow 2026 | Devs trust AI only when they can verify it | Verification is the core skill | [S] ★ |

**The drift, condensed:** *learn to prompt* (2023) → *learn to build RAG apps / become an AI engineer* (2023–24) → *learn evals and agent patterns* (late 2024) → *learn context engineering* (mid-2025) → *learn to manage, orchestrate and verify agents; be a power user* (2026) → *(late 2026) combine engineering with deployment and customer work (FDE), and make verification your core skill*. Underneath every step, a minority of credible voices (Beck, Osmani, Garman, Ng, DORA) gave the same advice the whole time: **fundamentals, judgment, verification, and the ability to learn**. That steady advice is the one that aged best.

---

## 9. Gaps this file could not fill (for the writer's awareness)

- No hard posting time series for "prompt engineer" from Indeed/LinkedIn after 2025; no reliable counts for "agent engineer" or "evals engineer" titles.
- LinkedIn Jobs on the Rise 2024's exact ranks were not confirmed; the full 2026 list (25 titles) was not retrieved.
- Microsoft/LinkedIn Work Trend Index 2026 and WEF updates for 2026 were not searched (budget ran out).
- Dice tech salary reports (2024–2026), Glassdoor and Upwork AI-freelance data were not retrieved.
- 2026 Google/Microsoft "share of code written by AI" updates were not retrieved (search budget ran out mid-query).
- No developer-anxiety survey with a clean time series (e.g. the share of developers who fear job loss, by year) was found beyond Stack Overflow's 2024 "~70% do not see AI as a threat" [bk].

---

## Sources

*Found via web search on 12 Dec 2026 (pages not opened directly; see the research-limits note).*

**Job titles and pay**
- Fast Company, "Prompt engineering going extinct": https://www.fastcompany.com/91327911/prompt-engineering-going-extinct
- Fortune, 7 May 2025: https://fortune.com/2025/05/07/prompt-engineering-200k-six-figure-role-now-obsolete-thanks-to-ai/
- Korn Ferry, "The Hottest Job of the Year Goes Cold": https://www.kornferry.com/insights/this-week-in-leadership/the-hottest-job-of-the-year-goes-cold
- Entrepreneur, "AI Just Took Over the Hottest Job…in AI": https://entrepreneur.com/business-news/ai-is-taking-over-for-prompt-engineers/490762
- TechRepublic, "Forget Prompt Engineering…": https://www.techrepublic.com/article/news-prompt-engineering-ai-jobs-obsolete/
- IEEE Spectrum, "AI Prompt Engineering Is Dead": https://spectrum.ieee.org/prompt-engineering-is-dead
- arXiv 2506.00058, "Prompt Engineer: Analyzing Skill Requirements in the AI Job Market": https://arxiv.org/html/2506.00058v2
- People Matters (Indeed search data via WSJ): https://sea.peoplemattersglobal.com/article/skilling/why-the-prompt-artist-profession-is-not-as-long-lived-as-it-first-seemed-43799
- Bloomberg, 30 Nov 2023: https://www.bloomberg.com/news/articles/2023-11-30/a-year-after-chatgpt-everybody-still-wants-prompt-engineers
- Datawrapper Google Trends chart: https://datawrapper.dwcdn.net/BSKFD/4
- Diginomica on the prompt engineer career path: https://diginomica.com/de-hyped-and-de-glamorized-prompt-engineer-follows-familiar-career-path
- LinkedIn 2026 Davos release: https://news.linkedin.com/2026/2026-Davos-Press-Release
- Dice on LinkedIn Jobs on the Rise 2026: https://www.dice.com/career-advice/ai-related-jobs-top-linkedins-fastest-growing-roles-list-for-2026
- CBS News on LinkedIn 2026: https://www.cbsnews.com/news/artificial-intelligence-entry-level-role-linkedin-study/
- allwork.space, LinkedIn 25 fastest-growing jobs 2026: https://allwork.space/2026/01/linkedin-reveals-25-fastest-growing-jobs-for-2026
- KATU, LinkedIn Skills on the Rise 2026: https://katu.com/news/nation-world/linkedins-skills-on-the-rise-abilities-in-demand-for-todays-jobs-market-linkedin-skills-on-the-rise-2026-fastest-growing-skills-for-us-employees
- Levels.fyi 2025 End of Year Pay Report: https://levels.fyi/2025/report.md
- Levels.fyi AI Engineer Compensation Trends Q3 2025: https://www.levels.fyi/blog/ai-engineer-compensation-trends-q3-2025.html
- Let's Data Science, "Levels.fyi tells LDS the AI pay premium has stopped growing": https://letsdatascience.com/news/levelsfyi-tells-lds-the-ai-pay-premium-has-stopped-growing-a893d96e
- Carta, AI engineer salaries: https://carta.com/data/linkedin-ai-engineer-salary-rising-fast-2025/
- Axios, 22 Jan 2026: https://www.axios.com/2026/01/22/ai-chatgpt-jobs-market-resume
- Fast Company, FDE postings up 800%: https://www.fastcompany.com/91435680/postings-for-this-ai-job-are-up-800
- Fortune, 3 Sep 2026, forward-deployed engineers: https://www.fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/
- Scaler on Bloomberry FDE 1,165%: https://www.scaler.com/topics/forward-deployed-engineer-jobs-grew-1165-percent/
- Paraform, FDE demand quadrupled: https://www.paraform.com/insights/forward-deployed-engineer-demand-quadrupled
- Pragmatic Engineer, "Is the FDE role becoming less desirable?": https://newsletter.pragmaticengineer.com/p/is-the-fde-role-becoming-less-desirable
- KDnuggets on FDE: https://kdnuggets.com/forward-deployed-engineer-ais-hottest-new-career-or-consulting-with-a-better-title
- Analytics India Mag, FDE in India: https://analyticsindiamag.com/ai-news/forward-deployed-engineer-job-postings-in-india-grew-nearly-19x-in-a-year-report
- The Interview Guys, "What Is a Context Engineer?": https://blog.theinterviewguys.com/what-is-a-context-engineer/
- GitHub title-tracking issue, Context Engineer: https://github.com/ai-curriculum-project/.github/issues/7
- Ivan Turkovic, AI Job Title Reference Guide 2026: https://www.ivanturkovic.com/the-ai-job-title-reference-guide-2026/
- ZipRecruiter Context Engineering jobs: https://www.ziprecruiter.com/Jobs/Context-Engineering
- Velza context engineering jobs: https://www.velza.com/jobs/skills/context-engineering/
- eseospace, MCP engineer salary and jobs: https://eseospace.com/blog/mcp-engineer-salary-and-jobs/
- Vibe coding jobs report Feb 2026: https://vibehackers.io/blog/vibe-coding-jobs-report-2026-02
- Refolk, agentic coding in HN hiring posts: https://www.refolk.ai/candidates/blog/agentic-coding-resume-bullet-hn-hiring

**AI postings share**
- Dataconomy, Indeed AI terms 7.8%: https://dataconomy.com/2026/12/07/indeed-ai-terms-reach-record-78-of-us-job-postings/
- digidai, Indeed AI job ads and worker reviews: https://digidai.github.io/2026/11/21/indeed-ai-job-ads-worker-trust-divide/
- Lightcast, Four Takeaways from the 2026 Stanford AI Index: https://lightcast.io/resources/blog/stanford-ai-2026
- Stanford AI Index 2026, Economy chapter: https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_4_economy.pdf
- Lightcast, Stanford AI Index 2025: https://lightcast.io/resources/research/stanford-ai-index-2025
- Lightcast, Generative AI Job Market 2025: https://lightcast.io/resources/blog/the-generative-ai-job-market-2025-data-insights
- Lightcast, Tracking the Agentic AI Explosion in Jobs: https://lightcast.io/blog/tracking-the-agentic-ai-explosion-in-jobs
- DEV.co graphic on in-demand AI skills: https://dev.co/graphics/most-in-demand-ai-skills
- Fortune, AI skills $18,000 / 28% premium: https://fortune.com/2025/07/27/artificial-intelligence-skills-18000-salaries-28-percent/

**SWE market, juniors, enrollment, layoffs**
- Indeed Hiring Lab, US Labor Market Snapshot Aug 2026: https://hiringlab.indeed.com/2026/08/24/us-labor-market-snapshot-august-2026/
- Indeed Hiring Lab, "The Labor Market Is Tilting Toward Seniority" (23 Jul 2026): https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/
- Blueline Search, software dev postings 26% below pre-pandemic: https://bluelinesearch.ai/insights/software-dev-postings-26-below-prepandemic-indeed-august-2026
- DEV Community, 2026 SWE job market in 6 numbers: https://dev.to/stackchief/the-2026-software-engineer-job-market-in-6-numbers-51ec
- Stanford DEL, Canaries paper: https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine-six-facts-about-the-recent-employment-effects-of-artificial-intelligence/
- Stanford DEL, August 2026 revision: https://digitaleconomy.stanford.edu/news/canariesaug26/
- Stanford Canaries Dashboard: https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/
- Erik Brynjolfsson on X (revision): https://x.com/erikbryn/status/2087553309926416887
- The Register, 26 Aug 2025: https://www.theregister.com/2025/08/26/ai_hurts_recent_college_grads_jobs/
- LeadDev on young devs: https://leaddev.com/hiring/young-devs-steepest-losses-exposed-roles-stanford-study-finds
- datahub.io, junior dev hiring: https://datahub.io/blog/junior-dev-hiring
- Randal Olson, 22 Jun 2026: https://www.randalolson.com/2026/06/22/ai-jobs-hit-youngest-workers
- Hosseini & Lichtinger (Stanford DEL event page): https://digitaleconomy.stanford.edu/event/seyed-m-hosseini-and-guy-lichtinger-generative-ai-as-seniority-biased-technological-change-evidence-from-u-s-resume-and-job-posting-data
- Hosseini & Lichtinger, May 2026 draft: https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf
- SignalFire State of Talent 2025: https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025
- SignalFire State of Talent 2026: https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026
- TechCrunch, 24 Jun 2026: https://techcrunch.com/2026/06/24/ai-was-supposed-to-kill-engineering-jobs-but-new-data-suggests-theyre-the-most-resilient/
- Axios, 25 Jan 2026: https://www.axios.com/2026/01/25/ai-jobs-market-hiring-firing
- S&P Global, Dec 2025: https://www.spglobal.com/market-intelligence/en/news-insights/articles/2025/12/ai-eliminating-entry-level-tech-jobs-with-effects-still-in-early-stages-96010516
- Tech Startups (NY Fed majors), 10 Dec 2026: https://techstartups.com/2026/12/10/the-10-college-degrees-with-the-highest-unemployment-rates-computer-engineering-and-computer-science-among-the-worst/
- National Student Clearinghouse blog: https://www.studentclearinghouse.org/nscblog/changing-landscape-of-postsecondary-education/
- TheNextWeb, CS enrollment falls: https://thenextweb.com/news/computer-science-enrollment-falls-ai-first-time
- Built In, CS degrees losing popularity: https://builtin.com/articles/computer-science-degree-decline-ai
- layoffs.fyi 2026: https://layoffs.fyi/2026-layoffs/
- Free Press Journal, 2026 layoffs overtake 2025: https://www.freepressjournal.in/tech/tech-layoffs-in-2026-have-already-overtaken-last-years-toll-data-shows-123305-tech-jobs-cut-so-far
- Yahoo, Challenger on AI-cited cuts: https://malaysia.news.yahoo.com/challenger-says-ai-isnt-jobpocalypse-174438627.html
- Challenger Nov 2026 coverage: https://www.beri.net/article/challenger-november-2026-ai-cited-job-cuts-20992-28-percent-insurers-consumer-products-procter-gamble-allstate-2027-headcount-plan
- Challenger Oct 2026 coverage: https://aichanging.work/en/blog/challenger-october-2026-economy-overtakes-ai-job-cuts

**Productivity and sentiment**
- Peng et al., arXiv 2302.06590: https://arxiv.org/abs/2302.06590
- METR, Feb 2026 design change: https://metr.substack.com/p/2026-02-24-uplift-update
- METR on X: https://x.com/METR_Evals/status/2026355546673361132
- ScienceBlog on METR 2025: https://scienceblog.com/randomized-trial-metr-found-experienced-developers-completed-real/
- Google blog, DORA 2025: https://blog.google/technology/developers/dora-report-2025/
- DORA 2025 report: https://dora.dev/dora-report-2025/
- Splunk review of DORA 2025: https://www.splunk.com/en_us/blog/learn/state-of-devops.html
- TechTarget on DORA: https://www.techtarget.com/searchsoftwarequality/news/366631712/Google-DORA-Software-delivery-caught-up-to-AI-coding-tools
- InfoQ, Mar 2026 DORA AI report: https://infoq.com/news/2026/03/ai-dora-report/
- Stack Overflow blog, 2025 survey: https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/
- VentureBeat, "almost right" AI code: https://venturebeat.com/ai/stack-overflow-data-reveals-the-hidden-productivity-tax-of-almost-right-ai-code
- Stack Overflow 2026 survey results: https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
- Stack Overflow 2026 AI page: https://survey.stackoverflow.co/2026/ai
- The Register, 10 Oct 2026: https://www.theregister.com/software/2026/10/10/stack-overflow-survey-finds-devs-hooked-on-ai-but-not-totally-sold-on-its-judgment/5301662

**Enterprise adoption**
- McKinsey, State of AI 2025: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025
- McKinsey, State of AI 2026: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
- Fortune, MIT NANDA 95%: https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/
- Campus Technology, MIT report: https://campustechnology.com/articles/2025/08/26/mit-report-most-organizations-see-no-business-return-on-gen-ai-investments.aspx

**Background-knowledge items [bk]** (not re-verified; primary sources to check): swyx, "The Rise of the AI Engineer," Latent Space, 30 Jun 2023; Microsoft/LinkedIn Work Trend Index 2024 and 2025; WEF Future of Jobs Report 2025; DORA 2024 Accelerate State of DevOps; Stack Overflow Developer Surveys 2023 and 2024; Cui et al. 2024 (SSRN/MIT); METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity," 10 Jul 2025; Anthropic, "Building effective agents" (Dec 2024) and "Effective context engineering for AI agents" (Sep 2025); Anthropic Economic Index software-development report (Apr 2025); Gartner press releases (Oct 2024, Jun 2025); Steve Yegge essays (Jun 2024, Mar 2025, Jan 2026); Addy Osmani, "The 70% problem" (Dec 2024); Annie Vella, "The Software Engineering Identity Crisis" (Mar 2025); Karpathy posts (Jan 2023, Feb 2025, Jun 2025, Dec 2025, early 2026); executive statements by Pichai, Nadella, Zuckerberg, Benioff, Lütke, von Ahn, Jassy, Garman and Amodei as dated in §3.6.
