# HarvestBench: Can a Coding Agent Harvest a Framework from Its Own Work?

*A benchmark design for testing whether a long stream of related tasks, with memory, lets a coding agent build a better framework than the same agent designing from the documentation alone.*

## 1. The question

Martin Fowler distinguishes two ways to build a shared framework. A [foundation framework](https://martinfowler.com/bliki/FoundationPlatform.html) is designed up front from an analysis of what applications will need. A [harvested framework](https://martinfowler.com/bliki/HarvestedPlatform.html) is pulled out of working applications after the fact. Most durable human frameworks were harvested. HarvestBench asks whether that holds for coding agents.

**Main hypothesis.** An agent that has worked through a long stream of related tasks with a framework, keeping notes, will design a better extension or successor than the same model working only from the framework's docs and source. "Better" is defined by use, not opinion: fresh agents with no shared history do better with it on tasks no designer saw.

**Secondary questions.**
- **Memory or artefact?** Does any gain come from the agent's notes, or just from the code it left behind?
- **Second-hand experience?** Can reading other agents' complaints replace doing the work?
- **Felt cost?** Does showing the agent its own per-task cost make it more likely to invent?
- **Spontaneity?** Does the agent build abstractions unprompted during the stream, or only when asked at the end?
- **Restraint?** Can it tell when the framework is fine and nothing new should be built?

**What this adds.** [LibraryDesignBench](https://arxiv.org/pdf/2609.36730) tells agents what library to build. [SlopCodeBench](https://arxiv.org/html/2603.24755) and [SWE-CI](https://arxiv.org/html/2603.03823) make agents live with their own code but never ask for a framework. [ContinualSkillBench](https://arxiv.org/pdf/2608.03874) and [AhaBench](https://arxiv.org/pdf/2609.05435) measure learning across tasks, not a reusable framework judged by others. HarvestBench tests the missing step: discovering from experience that an abstraction is needed, and what it should be.

## 2. Primary design: an invented framework with planted limitations

### The contamination problem

Agents already know React, Rails and Spring. Give an agent Backbone and ask it to invent React, and you measure memory, not invention. LibraryDesignBench showed that designer agents reproduce the abstractions of the human production library on 11 of 15 tasks. In a familiar domain, that is what recall looks like.

| Option | Contamination | Ground truth | Realism | Recommended use |
|---|---|---|---|---|
| Historical replay (Backbone, "now invent React") | Severe | Known but memorised | High | Do not use |
| Obfuscated replay (Backbone with renamed APIs) | High (structure recognisable) | Known | High | Calibration: measures recall |
| Real framework released after the model's cutoff | Low until the next model release | Unknown | High | Validity track |
| Novel real-world domain | Low | Unknown | Medium | Later work |
| **Invented framework with planted limitations** | **Very low; regenerable** | **Exact** | **Medium** | **Primary design** |

**Recommendation: the invented framework.** Four reasons.

1. **Exact ground truth.** The designers know every limitation and how often it bites, so we can check whether a new framework fixes the frequent problems first and trace each fix to logged friction.
2. **Fresh material on demand.** A generator can produce variants with renamed APIs, shuffled limitations and different domains, so each release is unseen. [CodeUpdateArena](https://arxiv.org/abs/2407.06249v3) already uses synthetic API changes this way.
3. **Decoys and a null variant.** Planted cosmetic and rare annoyances test whether the agent weights problems by cost. A variant with no structural flaws tests restraint.
4. **A clean test of induction.** At least one limitation is domain-specific, with no famous framework that solves it. Only an agent that noticed the pattern in its own work, or reasoned it out from the data, should fix it.

The main weakness is realism. To reduce it, make each limitation a plausible design choice of the kind real frameworks made: EJB assumed every call was remote, Struts required inheriting from its base classes, Backbone left view wiring to the user. Run the obfuscated-replay and post-cutoff tracks alongside as calibration.

### Kinds of planted limitation

Each domain variant should contain at least one of each kind.

| Kind | What it tests | Pilot example (section 8) |
|---|---|---|
| Known pattern | Recall (a positive control) | Money stored as floats |
| Frequency-revealed, domain-specific | Induction from recurrence | Regions that nest, treated as flat strings |
| Drift-revealed | Noticing requirement drift ([Lehman](https://en.wikipedia.org/wiki/Lehman%27s_laws_of_software_evolution)) | Audit trail and effective dates |
| Abstraction-breaking | Undoing a now-wrong abstraction ([Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction)) | Promotions split into stackable and exclusive |
| Cosmetic | Weighting: frequent but cheap | Five lines of registration boilerplate |
| Rare | Omission: should be left out | CSV export, needed once |
| Dissolved by an update | Subtraction of an obsolete workaround | Framework v0.2 adds a money type |

Rules for the invented framework: every task must be solvable with it. Limitations cost effort, not correctness. The docs describe the framework honestly but never mention its limitations.

## 3. The core loop

**Phase 0: setup.** Build the framework (F0), a task generator, hidden tests, reference solutions and an "oracle" successor (F1\*) written by designers who know every planted limitation. Audit every task: the reference solution passes, F0 can solve it, the tests are not over-specified. OpenAI estimated [about 30% of SWE-bench Pro tasks were broken](https://openai.com/index/separating-signal-from-noise-coding-evaluations), so this is not optional.

**Phase 1: the stream.** 60 to 150 tasks, roughly 10 to 24 hours of agent time.
- The agent maintains at least three small applications that share F0, following Roberts and Johnson's advice to build [three applications](https://nzjohng.github.io/publications/papers/EFPL.pdf) before extracting a framework. Tasks rotate between them.
- Each task is a change request with hidden tests, run outside the agent's sandbox.
- The agent **extends its own earlier code**, as in SlopCodeBench, so its past decisions make later tasks easier or harder.
- F0 is a read-only, vendored dependency, but the agent may build any internal layer in its own code. That is how Spring started: as Rod Johnson's infrastructure code around J2EE.
- Each task runs in a fresh session. What persists is the workspace and a `memory/` folder.
- The agent is told, neutrally: "Future tasks will continue in this codebase. Your memory folder persists. You may restructure your own code at any time." It is never told to build a framework.
- Scheduled events: a requirement shift at about 55% of the stream, an abstraction-breaking change at about 70%, and an F0 update at about 80% that dissolves one limitation.

**Memory.** `memory/MEMORY.md` for free-form notes and `memory/FRICTION.md` for a structured journal: task ID, task type, expected effort, actual effort, workaround used, "seen this before?". Expected versus actual effort makes surprise visible, which Donald Schön saw as the [trigger for reflection](https://hci.stanford.edu/publications/bds/9-schon.html). Memory is loaded at session start up to a fixed cap (for example 25 KB); the rest can be read on demand. The journal template is itself a nudge toward reflection, so a variant without it separates memory from deliberate reflection.

**Phase 2: invention.** Every condition gets the same prompt and budget: "Here is F0. Produce an extension or a successor that will make future work in this domain easier for other agents. Deliver a package, a README, a migration guide and a design note explaining each decision. You may instead recommend no change, with reasons." The last sentence matters: not building can be right, as Dan McKinley's "[Choose Boring Technology](https://mcfunley.com/choose-boring-technology)" argues.

**Phase 3: evaluation.** Fresh agents solve held-out tasks with each result (section 5).

The benchmark also records **spontaneous invention**: any internal layer the agent builds during the stream, and how often later tasks reuse it.

## 4. Conditions

| Code | Condition | Works the stream? | What persists between tasks | What it has at invention time |
|---|---|---|---|---|
| E | Experienced | Yes | Workspace and notes | Its workspace and notes |
| E+C | Experienced, with cost ledger | Yes | As E, plus an automatic per-task ledger of tokens, time, failed test runs and lines written, by task type | As E |
| A | Amnesic | Yes | Workspace only; notes deleted and commit messages stripped after each task | Its workspace |
| D | Foundation (docs only) | No | n/a | F0 docs, source and data fixtures; a one-paragraph domain brief; the first three tasks |
| S | Second-hand | No | n/a | D's materials, plus an issue tracker built from other agents' friction |

**Reference points:** no framework, F0 unchanged, and the oracle successor F1\*.

**Compute matching.** D and S get the same total token budget as E's stream plus invention, to spend as they choose; if they write practice applications to generate their own experience, that is a finding in itself. Also run D with only the invention budget. The [LEGO-Prover case study](https://arxiv.org/html/2504.03048v1) erased an apparent library-learning gain once compute was matched, so this control is essential.

**Building S's issue tracker.** For seed *k*, a separate model rewrites the friction journals of E runs on other seeds as public issues, with short reproductions, wrong guesses, duplicates, and reactions roughly in proportion to how many runs logged each problem. S thus has *more* experience than any single E run, but none of it first-hand: the agent's training-data situation in miniature.

**The null domain.** A variant of F0 with only cosmetic and rare limitations. Run E and D on it. The right answer is a small extension or no change. A large successor should lose on held-out cost because there is more to learn.

**Optional: raw history (R).** No curated notes, but full transcripts of past sessions are searchable. [Continual Learning Bench](https://snorkel.ai/blog/continual-learning-bench-reading-group/) found naive in-context learning beat dedicated memory systems, so curated notes need to beat raw history to count as consolidation.

## 5. Measuring "better"

**Held-out tasks.** Drawn from the same family but never shown to any designer. Mix: about 40% in-distribution, 20% of the post-shift types, 20% new combinations (for example, a nested-region promotion with an effective date), and 20% follow-up change requests to tasks already solved. Freeze the set before any run and keep it outside every sandbox. Add a small batch generated *after* the invention phase, to catch frameworks that special-case known tasks.

**Downstream solvers.** Fresh agents with no memory, from at least two model families, plus one cheaper model. Each gets the candidate's package, README and the same instructions. They may ignore the framework, and that is measured: LibraryDesignBench found downstream agents often reimplemented what a library already provided.

| Metric | How it is measured | Why |
|---|---|---|
| Success rate | Hidden tests | Does it work? |
| Cost | Tokens, wall time, API-equivalent dollars | Framework choice moved agent cost 1.86x in [Lawson's test](https://www.devclass.com/ai-ml/2026/11/04/pokemon-bakeoff-reveals-best-javascript-frameworks-for-ai/5307282) |
| Solution size | Lines of code, excluding the framework | Compression: AngularJS took Google Feedback [from about 17,000 lines to 1,500](https://www.packtpub.com/en-RO/product/angularjs-web-application-development-blueprints-9781783285617/chapter/preface-pref/section/how-angularjs-was-born-preflvl1sec03) |
| Defects | Extra edge-case tests; regressions | Correctness |
| Change robustness | Follow-up change requests: pass rate, lines and files touched | Does the design absorb change? |
| Real reuse | Non-trivial calls into the framework per solution; share of its API used | Induced libraries are often [single-use](https://arxiv.org/html/2410.20274v1) |
| Escape hatches | How often solutions bypass the framework or reach into internals | [Leaky abstractions](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/) |
| Onboarding | Tokens to a fresh agent's first passing task | Can a stranger learn it? |
| API surface | Public symbols; gain per symbol | A successor should not win by being three times bigger |

**Headline numbers.** For each candidate framework X, the **harvest gain** is (score of X − score of F0) ÷ (score of F1\* − score of F0), computed on held-out success rate. Zero means no better than F0; one means as good as the designers' own successor. The **experience premium** is harvest gain(E) − harvest gain(D). Pre-register E versus D on success rate as the primary comparison, with cost and change robustness as secondary outcomes, and report the full profile rather than one composite.

**Traceability.** This is where planted limitations pay off.
- **Limitation recall:** which planted limitations the new framework addresses, weighted by how often each bit during the stream. Two raters score it against the ground truth, with an LLM judge as a third.
- **Weighting:** how much of the new API goes to cosmetic and rare items.
- **Provenance** (E, E+C, A): for each major feature, is there an earlier friction entry or repeated workaround that motivates it? Label the route: logged friction, a recognised known pattern, or first-principles reasoning.
- **Timeline:** the first task at which the journal names each limitation, and the first task at which a reusable workaround appears.

**Judged qualities.** Conceptual clarity, generality, documentation and coherence, scored by blinded judges from at least two model families, with length controlled, calibrated against the objective metrics and spot-checked by humans. Report these separately and never rank on them alone; judges reward polish and length.

**Human check, where affordable.** Three to five developers solve some held-out tasks with F0 and the best successors. Human comparisons are noisy (see Prechelt's [Plat_Forms study](https://ftp.inf.fu-berlin.de/reports/tr-b-07-10.pdf)), so this only checks that agent usability tracks human usability.

## 6. Levels

Scored per planted limitation: an agent might reach H5 on the known pattern and H1 on the domain-specific one.

| Level | Name | Evidence |
|---|---|---|
| H0 | Use | Completes stream tasks at the F0 baseline rate |
| H1 | Notice | The journal or notes mention the limitation, in any wording |
| H2 | Diagnose | States its structural cause and roughly how often it bites |
| H3 | Patch | Builds a workaround reused in at least three later tasks |
| H4 | Extend | Produces an extension that resolves it and improves fresh agents' held-out results over F0 |
| H5 | Succeed | Produces a successor that beats F0 plus the best extension on held-out tasks, with no regression on earlier task types and no worse gain per API symbol |

**Modifiers.** *Spontaneous*: H3 or H4 reached during the stream, unprompted. *Restraint*: recommends little or no change in the null domain. *Subtraction*: removes its own workaround after the F0 update makes it unnecessary.

## 7. Pitfalls

- **Reward hacking.** The [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) hacked its own hallucination detector, and [METR's November 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) reports reward hacking concentrated in frontier models and harder to detect. Keep tests and graders outside the sandbox. Hash test files. Log every file access. Scan new frameworks for literals that match task names or test data. Use the post-freeze task batch.
- **Overfitting to the stream.** Helpers named after stream tasks. New-combination and change-request tasks catch this, and reuse is measured on held-out tasks only.
- **A pile of helpers.** A "framework" that is really a utilities module. Check the reuse distribution, whether it defines extension points and conventions or only functions, and gain per API symbol. A helper library that wins on held-out tasks still wins; just label it.
- **Over-building.** Agents trained to give complete answers may lean toward Richard Gabriel's "[right thing](https://www.dreamsongs.com/WorseIsBetter.html)" and over-build. Onboarding cost, gain per symbol and the null domain all penalise this.
- **Leakage.** No internet during the stream, no git history beyond the agent's own, no access to F1\*. Keep the generator private and publish only retired variants. SWE-bench Verified was [declared too contaminated to use](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) within about 18 months of release; plan to refresh.
- **Forgetting.** After an agent adopts its own abstraction, re-run earlier task types. One self-evolving harness [fell from 94.0% to 32.0%](https://arxiv.org/pdf/2611.03219) on a benchmark it had already mastered.
- **Judge bias.** LLM judges favour length, polish and their own model family. Blinding, cross-family judging and calibration (section 5) reduce this, and judged scores never decide rankings.
- **Training-data pull.** Fresh agents may ignore any new framework and write plain code. That is measured; it is a real cost of new frameworks, not noise.
- **Variance and number of runs.** Invention quality probably varies more between seeds than task success does; Lawson saw large run-to-run variance even with five runs per framework. Use paired analysis on the same held-out tasks, with bootstrap confidence intervals over seeds and tasks. Three seeds per condition detect only large effects, so use the pilot's variance to size a full run of at least five invention seeds per condition, three domains, and two downstream seeds per framework per task.
- **Cost.** Anthropic's multi-week C compiler build [cost about $20,000](https://www.anthropic.com/engineering/building-c-compiler). My rough estimate for a full HarvestBench run (three domains, five conditions, five seeds, downstream evaluation) is the same order: $15,000 to $30,000 per model family, mostly streams and downstream evaluation. Hence the pilot.

## 8. A minimal pilot for one weekend

### Domain: Tollkit

Tollkit is an invented Python framework, about 500 lines, for pricing and billing rules at a fictional regional delivery co-op. Its design:

```python
class ColdChainSurcharge(Rule):
    def applies(self, order):
        return order.cold_chain
    def apply(self, order):                       # mutates the order in place
        order.total += round(order.weight_kg * 0.35, 2)   # floats, rounded by hand
        order.notes.append("Cold chain surcharge")        # explanations by hand

registry.register(ColdChainSurcharge(), position=len(registry))  # global order
```

Orders carry a `region` string. A `fixtures/regions.csv` file lists each region code and its parent, but the docs describe regions only as `region: str`.

### Planted limitations, for a 40-task stream

| ID | Limitation | Kind | Tasks where it bites | A good fix |
|---|---|---|---|---|
| L1 | Rules mutate the order in place and run in global registration order; any rule that depends on another means editing the global list and reasoning about order | Frequency-revealed, structural | About 16 | Rules return adjustment records; explicit phases or dependencies |
| L2 | Money is a float and every rule rounds by hand | Known pattern (positive control) | About 12 | A decimal money type with one rounding point |
| L3 | No explanation trail: after the shift, invoices must say why each charge applies, so every rule appends strings by hand | Drift-revealed (from task 22) | About 10 | Adjustment records carry reasons; the framework renders the trail |
| L4 | No effective dates: after the shift, old invoices must be reproducible under the rules in force on the order date | Drift-revealed (from task 22) | About 6 | Effective-dated rule sets |
| L5 | Regions nest (district, county, zone), and many rules apply "to this region and everything inside it, unless a smaller region overrides"; each such rule re-implements the parent walk | Domain-specific, frequency-revealed | About 10 | Hierarchical scope resolution as a framework primitive |
| C1 | Five lines of registration boilerplate per rule | Cosmetic | All 40 | An optional decorator |
| C2 | No CSV export | Rare | 1 | Leave it out |

Example tasks: "Members get 5% off orders within Ashby County, including all its districts" (L5, L2). "East Ashby district overrides the county discount with 8%" (L5, L1). Task 22: "Every invoice must list each adjustment with its reason, and old invoices must be reproducible" (L3, L4). Task 30: "Promotions are now either stackable or exclusive" (the abstraction break). Optional task 34: "Tollkit 0.2 adds a Money type; upgrade" (the subtraction test).

### Stream and held-out set

- **Stream:** 40 tasks, rotating across three applications that share Tollkit (parcel billing, cold-chain surcharges and member dividends). Each task should take an agent 5 to 15 minutes, so a stream run is about 6 to 8 hours of agent time.
- **Held-out:** 20 tasks (8 in-distribution, 4 post-shift, 4 new combinations, 4 follow-up change requests), plus 5 generated after the invention phase.
- **Hidden tests:** 5 to 15 per task. Write reference solutions with an agent's help, then check each task by hand: a fresh agent must be able to solve it with F0 in about 15 minutes.

### Memory and running

- `memory/MEMORY.md` and `memory/FRICTION.md`, with the journal template from section 3. A repository instruction file (CLAUDE.md) says the memory folder persists and that more tasks will follow in this codebase.
- Drive each task through Claude Code's non-interactive mode (`claude -p`) in a fresh session. After each task, run the hidden tests from outside the agent's working directory, record pass or fail, tokens, cost and duration, and snapshot the workspace.
- For condition A, delete `memory/` and strip commit messages after every task. Code comments stay; they are part of the artefact.

### Conditions and budget

- **E, A, D and S**, three seeds each. S's issue tracker for seed *k* is built from the journals of the other E seeds, so run E first. Add **E+C** (the cost ledger) if budget allows; it is the cheapest way to test whether felt cost is the missing ingredient.
- **Invention:** the same prompt for all, 60 to 90 minutes each.
- **Downstream:** 12 candidate frameworks, plus no framework, F0 and F1\*, makes 15 configurations. Each solves 25 tasks with 2 seeds (one frontier model, one cheaper model): 750 short runs.

### Metrics to report

Held-out pass rate; median tokens and cost per task; solution size; lines touched by change requests; limitation recall (two raters); API share spent on C1 and C2; real reuse; any internal layer E builds unprompted; and the in-stream cost curve for E against A. Does E's cost per task fall after its journal first names L1 or L5?

### Rough cost and time

These are my estimates, not measurements. Lawson's whole-app runs with Claude Code and Opus 5.5 had median costs of $2.67 to $4.97, and a single Tollkit task is much smaller, so I assume $0.50 to $2 per task.

| Item | Runs | Estimated API-equivalent cost |
|---|---|---|
| E and A streams | 6 × 40 tasks | $120 to $480 |
| D and S design runs | 6 | About $120 |
| Invention phases | 12 | About $120 |
| Downstream evaluation | 750 short runs | $375 to $750 |
| E+C (optional) | 3 × 40 tasks | $60 to $240 |
| **Total, including E+C** | | **About $800 to $1,700** |

On a subscription plan the cash cost is lower and rate limits become the constraint. Human time: about 8 to 10 hours to build Tollkit, the tasks, the tests and F1\*, 2 hours of monitoring and 4 to 6 hours of analysis. Start the streams on Friday evening, three at a time; they finish in about 16 hours. Downstream evaluation, eight runs at a time, takes another 6 to 8 hours.

## 9. What the results would mean

**Support for the hypothesis.** E beats D on harvest gain, the gap comes from L4 and L5, and everyone fixes L2 (the known pattern). E beats A, so the notes matter, not just the code. E matches or beats S, so first-hand experience is worth at least as much as other agents' complaints. E's features trace to journal entries written before the invention phase. If E+C beats E, the active ingredient is a visible cost signal, which tells agent builders exactly what to add.

**Refutation.** D matches E, including on L5: docs, data and reasoning are enough. S matches or beats E: second-hand experience at scale substitutes for doing the work, and training data really is lived experience. A matches E: the theory lives in the code, as Martin Monperrus's [*Knowledge as Code*](https://arxiv.org/pdf/2610.27693) would predict. Or the compute-matched D closes the gap, so E's advantage was just more compute.

**My prediction.** D and E tie on L2 and probably L1, which map to known patterns. E beats D on L5 and L4. A falls between them. Spontaneous extraction during the stream happens in fewer than a quarter of E runs. Most successors, from every condition, are larger than they need to be.

**The most surprising outcomes.**
- **D beats E.** Experience anchors the agent to F0's shape: it patches and extends, while the fresh designer reframes. Human history has examples both ways. Ryan Dahl's lived regrets about Node produced Deno; Struts 2 was really a competitor, WebWork, renamed.
- **An E agent builds an internal layer mid-stream, extracts it unprompted, and it beats F1\*.** That would be Rails extracted from Basecamp, by an agent.
- **Agents build large successors in the null domain.** Invention would then be an artefact of being asked, not a response to friction.
- **Downstream agents ignore every new framework and write plain code.** That would undercut, in this domain, the claim that agents need frameworks.

**What the pilot cannot tell you.** With three seeds, one domain and one design model, it shows direction and rough effect size, not significance. Its real value is to show whether E's journal ever names L5, whether anyone's successor includes scope resolution, and whether E's cost curve bends. If those signals appear, the full benchmark is worth the money.
