# 00 — Training cutoff, hypothesis and method

## Training cutoff
- The models in this experiment (Claude Opus 5.5) have a knowledge cutoff of **June 2026**. Today is **12 December 2026**, so July–December 2026 comes only from web research.

## The author's hypothesis
Frameworks and libraries are born from **lived experience**. Developers use a tool on real problems for months or years, run into its limits, and build something new: JSP → Struts → Spring; jQuery → Backbone → Angular → React; and so on. Coding agents work differently. They use whatever is in their training data and context to solve the task in front of them, but they do not accumulate experience across tasks. So they never feel the friction that makes someone say "there has to be a better way" and invent the next abstraction.

Questions:
1. Is that right? How do frameworks actually get invented, and how much of it is lived friction versus other forces (new platforms, corporate needs, fashion, a single insight)?
2. What would it take for an agent to have something like lived experience: memory, reflection, task streams, skill libraries, continual learning?
3. What is the "next framework" in the agentic world? Is it a framework *for humans*, *for agents*, or *by agents*, and does the idea of a framework even survive when code is cheap to write?
4. Can we measure it? Design a benchmark where an agent works through a long series of problems with a given framework, discovers its limits, and then extends it or builds a successor, and where we can tell whether the result is actually better.

## Dossier structure
- 01 — Lineages and origin stories of backend, web and general frameworks: the pain each one answered, in its creators' own words
- 02 — Lineages and origin stories of front-end and data/ML frameworks
- 03 — Theory: how abstractions get invented (extraction vs design, rule of three, theory-building, tacit knowledge, leaky abstractions, adoption dynamics)
- 04 — The agent era: how agents use and shape libraries, agent memory and skill learning, library-learning research, self-improving agents, related benchmarks, and the July–Dec 2026 post-cutoff developments
