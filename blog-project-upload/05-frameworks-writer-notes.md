# Writer notes

## What shaped my thinking most

- **The Make entry and the spread of durations in the summary tables** (part 01): one day (Make) to a decade (Kubernetes). That turned "lived experience means time" into "lived experience means linked recurrence", which drives both documents.
- **Part 01, section 4.5, point 3** ("the first version is defined by what it omits"). This gave me the weights-versus-list distinction, which explains why second-hand experience is only a partial substitute.
- **LibraryDesignBench** (part 04, 4.6). Agents design competent libraries when told what to build, so the open question is discovering the need. It also supplied the downstream-agent scorer.
- **The 2026 continual-learning results**, which ruled out "just add memory".
- **Naur, Project Vend and Lawson** produced the amnesia paradox; **Next.js, Hono, Svelte and Tailwind** the split loop.

## Where my view changed

- I started out expecting "agents lack memory, so add memory." The evidence that in-context learning matches skill libraries, and that product memory stores facts, moved me to "what is missing is consolidation driven by a cost signal and a stake."
- I expected the lock-in thesis (agents freeze React in place) to be central. Lawson's bakeoff, where Hono plus htmx and Astro were cheapest, showed it was too simple. I replaced it with "Hyrum's law moves into the weights": migrating old code is cheap, while new idioms are expensive.
- I first treated strategic frameworks only as the failure mode. Tailwind's economics and vendor-held session logs made me see the strategic route returning, this time with lived experience attached.
- I assumed agents over-abstract. "Library Learning Doesn't" and MiniCode say they under-consolidate. I reconciled the two as mis-timing: early within a task, never across tasks.

## Weak spots in the evidence

- **Survivorship bias.** Origin stories record winners. Failed extractions, and developers who suffered for years and built nothing, are invisible, so "lived experience precedes durable frameworks" is partly a selection effect.
- **Post-hoc retellings.** Many quotes come via secondary write-ups or auto-captions (DHH at RailsConf, Dahl, McClanahan). I paraphrased the unverified Make anecdote.
- **Classification.** The "about half extracted" tally is the researcher's own judgement.
- **Post-cutoff papers read through abstracts.** This includes LibraryDesignBench. Its 48.9/46.6/34.4 figures were independently confirmed, but its methods were not.
- **Small or self-reported studies.** Lawson tested one app, one model, five runs per framework, with large variance. Vercel's 100% versus 79% and Tailwind's revenue drop are self-reported.
- **Weak sources, flagged in the text.** The FutureSearch fact sheet, and METR's November "judgment gap" finding, which came via snippets and coverage.
- **My own numbers.** The predictions and pilot cost estimates are mine, loosely anchored on Lawson's costs. The predicted benchmark result is a bet.
- **Left out because unverified:** Feldman's exact words and the "one weekend" detail, the MapReduce introduction's wording, Davidson's regret about Ant, the Netflix Prize link to Spark, dates for the Blaze diaspora, and the exact wording of Dwarkesh Patel's essay.
