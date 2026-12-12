# 03 — Theory: how software abstractions and frameworks are invented, evolve and spread

*Research dossier, compiled 12 December 2026. Purpose: give the article writer and the benchmark designer a grounded theory of where frameworks come from, so that the question "can a coding agent invent a framework?" can be broken into specific capabilities that can be tested.*

## How to read this file

- Ideas are grouped into seven clusters. Each entry gives the **author and date**, the **core claim**, a **short quote** where the wording could be confirmed, the **source**, and a paragraph on **what this implies for agents**.
- **Verification markers.** Network access in this session was restricted, so most primary texts could not be opened directly. Quotes are marked:
  - **[verified]**: the wording was confirmed in a primary text or a faithful reproduction of it found during this research (for example a full-text transcription of Naur's essay).
  - **[secondary]**: the wording matches what several secondary sources reproduce, but the primary text was not opened.
  - **[from memory]**: a classic passage quoted from the researcher's training knowledge. It is probably right but was not re-checked. Treat it as a paraphrase until it has been checked against the source.
  - **[unverified]**: a factual claim (a date, a detail, a number) that could not be confirmed.
- No quotes, numbers or URLs have been invented. Where only the gist was available, the text paraphrases and does not use quotation marks.

---

## Cluster 1 — Where the "theory" of a program lives: tacit knowledge and learning from experience

### 1.1 Peter Naur, "Programming as Theory Building" (1985)

**Core claim.** A program is not mainly its text. It is the *theory* that its programmers hold in their heads. Naur takes "theory" in Gilbert Ryle's sense: the knowledge a person needs not only to do something intelligently but also to explain it, answer questions about it and argue about it. The program text and its documentation are incomplete traces of that theory.

**Key passages [verified, from a full-text transcription]:**
- Programming "should be regarded as an activity by which the programmers form or achieve a certain kind of insight, a theory, of the matters at hand."
- "During the program life a programmer team possessing its theory remains in active control of the program."
- "The death of a program happens when the programmer team possessing its theory is dissolved."
- "Revival of a program is the rebuilding of its theory by a new programmer team."
- The programmer's knowledge "transcends that given in documentation in at least three essential areas." Someone who has the theory can (1) explain how the solution relates to the affairs of the world, (2) explain why each part of the program is what it is, and (3) respond constructively to any demand for a modification.

Naur goes further: the theory "is not, and cannot be, expressed" completely in documentation. He argues that modifying a program well depends on seeing how a new demand resembles what the program already does, a judgment of similarity that no rule set captures. Programs whose maintainers lack the theory decay as patches pile up that do not fit the original design.

**Source.** Naur, P. (1985). "Programming as Theory Building." *Microprocessing and Microprogramming* 15(5): 253–261. It began as a 1984 Euromicro keynote and was reprinted in Naur, *Computing: A Human Activity* (ACM Press, 1992). Full text: https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1. Secondary summary: Barn & Clark (2011), https://www.scitepress.org/Papers/2011/36107/36107.pdf.

**What this implies for agents.** This is the single most relevant classic text for the dossier's hypothesis. An agent with no memory between sessions is, in Naur's terms, a fresh team "reviving" a dead program each time: it rebuilds a partial theory from the text, every session. Inventing a framework needs *more* than a theory of one program. It needs a theory of a whole *class* of programs and of how a tool keeps failing across them. That meta-theory builds up only through repeated contact. Two conclusions follow. (a) A benchmark must give the agent a way to keep and grow a theory across tasks: memory files, notes, a skill library, or weights that change. (b) A benchmark can test theory directly, by asking Naur's three questions: can the agent explain how the framework relates to the domain, justify each part, and handle a modification request that was not anticipated? 2025–2026 bloggers have applied Naur to agents directly. Sean Goedecke argues that agents "have to build their theory from scratch every time" (https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building). Others are skeptical that agents build theory at all (Carsten J., 17 December 2025, https://carsten-j.github.io/2025/12/17/programming-as-theory-building.html; "naur vs llms," https://www.ratfactor.com/cards/naur-vs-llms). Martin Monperrus's October 2026 preprint *Knowledge as Code* (arXiv 2610.27693, https://arxiv.org/pdf/2610.27693) takes the opposite position: knowledge can live *in* executable code and be checked by running it, and agents make "learning by execution" visible because their trajectories record every probe. It proposes 13 epistemic properties of knowledge media and argues code is the first medium to have all of them [secondary, abstract-level]; if an agent's theory can be stored as executable, checkable artefacts (tests, specifications, a framework), it survives the end of a session. Whether the preprint cites Naur explicitly is [unverified].

### 1.2 Michael Polanyi, tacit knowledge (1958, 1966)

**Core claim.** Much of what skilled people know cannot be put into words. "We can know more than we can tell" **[secondary; very widely reproduced]**. Explicit knowledge rests on a background of tacit, embodied skill that comes from practice, the way we recognise a face without being able to list its features.

**Sources.** Polanyi, *Personal Knowledge* (1958); *The Tacit Dimension* (1966). David Autor named "Polanyi's paradox" in "Polanyi's Paradox and the Shape of Employment Growth" (NBER working paper, 2014). Autor argued that tasks people cannot articulate are hard to automate, so machines tend to complement such work rather than replace it. Overviews: https://en.wikipedia.org/wiki/Polanyi%27s_paradox ; https://infed.org/dir/michael-polanyi-and-tacit-knowledge/.

**What this implies for agents.** A framework author's sense of where a tool hurts is largely tacit: a feeling that "this is always awkward" before any explicit diagnosis. Large language models are, in a sense, a bet *against* Polanyi's paradox. They pick up tacit regularities from huge amounts of text without anyone stating them. But what they absorb is the *community's* written-down residue of tacit knowledge (blog rants, Stack Overflow questions, GitHub issues), not the felt friction of a particular codebase. For a benchmark, the question becomes whether an agent can *generate new* tacit-like knowledge from its own experience, for example by noticing a recurring awkwardness that nobody has written about. That points to a design rule: use novel or synthetic tools whose pain points are not in the training data. One August 2026 preprint, "PRAXIS: Graph-Grounded Tacit Knowledge for Domain Coding Agent" (arXiv 2608.19784), shows that researchers are already trying to give coding agents tacit domain knowledge. Its contents were not checked [unverified].

### 1.3 Donald Schön, *The Reflective Practitioner* (1983)

**Core claim.** Professionals do not mainly apply theory to problems ("technical rationality"). They engage in *reflection-in-action*, a "reflective conversation with the situation" **[from memory]**: they make a move, the situation "talks back" in an unexpected way, and the surprise prompts them to reframe the problem. Schön also describes *reflection-on-action*, looking back afterwards to find out how one's knowing-in-action contributed to an unexpected outcome **[secondary, p. 26]**. In a 1996 interview he put it simply: "our knowing is in our action" **[secondary]** and tied reflection-in-action to "the experience of surprise."

**Sources.** Schön, D. (1983). *The Reflective Practitioner: How Professionals Think in Action.* Basic Books. Interview: "Reflective Conversation with Materials," in Winograd (ed.), *Bringing Design to Software* (1996), https://hci.stanford.edu/publications/bds/9-schon.html.

**What this implies for agents.** Schön gives a concrete trigger for invention: **surprise**, meaning a gap between what was expected and what happened. Agent loops already have a version of this (a test fails, a type error appears, a step turns out longer than planned), but the signal is usually used for local repair, not for reframing. To reflect in Schön's sense, an agent would need to (1) form expectations explicitly (for example, "this feature should take about 20 lines with this framework"), (2) notice when they are violated *as a pattern* rather than as a one-off bug, and (3) be allowed to change the frame, meaning the tool itself, rather than only the code it is writing. A benchmark could log expected effort against actual effort and check whether the agent's proposals to change the framework line up with where the surprises cluster.

### 1.4 David Kolb, the experiential learning cycle (1984)

**Core claim.** "Learning is the process whereby knowledge is created through the transformation of experience" **[from memory]**. Kolb's cycle has four stages: **concrete experience → reflective observation → abstract conceptualisation → active experimentation**, then back to experience. He drew on Dewey, Lewin and Piaget.

**Source.** Kolb, D. A. (1984). *Experiential Learning: Experience as the Source of Learning and Development.* Prentice Hall.

**What this implies for agents.** Kolb's cycle maps closely onto an agent architecture, and the mapping shows which stage is usually missing:

| Kolb stage | Human framework author | Agent analogue | Typical status in 2026 agents |
|---|---|---|---|
| Concrete experience | Building app after app with the tool | Running tasks in a stream | Present, but each task is usually isolated |
| Reflective observation | "Why does this always hurt?" | Logs, retrospectives, critiques after a task | Weak: rarely runs across tasks |
| Abstract conceptualisation | "The problem is X; the abstraction is Y" | Writing a hypothesis or design note; proposing an API | Possible when prompted; rarely done unprompted |
| Active experimentation | Building the new library inside the next app | Changing the framework and using it on the next tasks | Rare, because benchmarks reset the environment |

The bottleneck is usually **not** the abstraction step, which models do well when asked. It is the cross-task reflective observation and the closed loop back into experimentation. A benchmark that tests Kolb's whole cycle has to keep the environment, and the agent's changes to it, from one task to the next.

### 1.5 K. Anders Ericsson, deliberate practice (1993)

**Core claim.** Expert performance comes from *deliberate practice*, not from experience alone: effortful activity aimed at specific weaknesses, with prompt and informative feedback, at a level just beyond current ability, repeated with correction. Years of routine practice can leave people on a plateau.

**Source.** Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). "The Role of Deliberate Practice in the Acquisition of Expert Performance." *Psychological Review* 100(3): 363–406. Later work: Ericsson & Pool, *Peak* (2016).

**What this implies for agents.** Ericsson's distinction matters for the hypothesis: "lived experience" alone does not produce invention. Most developers use Struts for years without writing Spring. Invention takes *experience plus attention aimed at the friction*. For agents, simply making the task stream longer is not enough. The agent also needs a mechanism that turns a stream of tasks into targeted feedback about its tools. A benchmark control condition could compare an agent that has memory but no reflection step against one that has a structured reflection step. That would separate "experience" from "deliberate practice."

---

## Cluster 2 — Frameworks are harvested, not designed: the object-oriented frameworks literature

### 2.1 Ralph Johnson & Brian Foote, "Designing Reusable Classes" (1988)

**Core claim.** Reusable classes and frameworks come from iterative experience, not from up-front design. The paper defines a framework as a set of classes that embodies an abstract design for solutions to a family of related problems. It gives design rules: use standard protocols, abstract classes, and move from inheritance toward composition as a framework matures. It says designing reusable classes requires "judgement, experience, and taste" **[secondary]**. A line often quoted from the paper is that useful abstractions are usually designed from the bottom up, that is, they are discovered, not invented **[from memory; one search could not confirm the exact wording, so treat it as a paraphrase]**.

**Related.** Brian Foote's 1988 essay "Domain Specific Frameworks Emerge as a System Evolves" argues that designing a system from a fixed specification is deductive, while designing reusable classes and frameworks is *inductive*, and that designers will seldom be able to find the best abstractions on a first attempt **[secondary]**.

**Sources.** Johnson, R. E., & Foote, B. (1988). *Journal of Object-Oriented Programming* 1(2): 22–35. Full text: https://www.laputan.org/drc.html. Foote (1988): https://www.laputan.org/frameworks/norm.html.

**What this implies for agents.** "Inductive" is the key word. Induction needs instances, and the instances have to be *your own* or at least closely observed. An agent can produce a plausible framework in one shot by deduction from the patterns in its training data. That kind of framework is likely to be *conventional*, a mix of existing designs, rather than induced from the specific family of problems in front of it. A benchmark can tell the two apart by using a problem family with a hidden regularity that does *not* match any well-known framework. A deductive agent will miss it. An inductive agent that has worked through enough examples should find it.

### 2.2 Don Roberts & Ralph Johnson, "Evolving Frameworks: A Pattern Language for Developing Object-Oriented Frameworks" (1996/1997)

**Core claim.** Frameworks follow a fairly predictable path, written as a pattern language: **Three Examples → White-Box Framework → Component Library → Hot Spots → Pluggable Objects → Fine-Grained Objects → Black-Box Framework → Visual Builder → Language Tools.** The patterns describe *processes developers carry out*, not static structures.

**Key passages [secondary, reproduced by several sources]:**
- Problem for *Three Examples*: how do you start designing a framework? One of the forces: "We develop abstractions by generalizing from concrete examples."
- Solution: "Develop three applications that you believe that the framework should help you build. These applications should pay for their own development."
- The paper calls this a special case of the "Rule of Three," citing Will Tracz (1988), and warns that the first version of the framework is not final.
- *White-Box Framework*: when you start the second application, build a framework that is reused mainly through **inheritance**, generalising from the classes of the first.
- Later stages move toward a *black-box* framework, reused mainly through **composition** and parameterisation, where users plug together objects instead of subclassing.
- Many frameworks stop before the end of the path, and that does not make them failures.

**Source.** Roberts, D., & Johnson, R. (1997). In Martin, Riehle & Buschmann (eds.), *Pattern Languages of Program Design 3*, Addison-Wesley. First presented at PLoP 1996. The exact original title on the PLoP version, "Patterns for Evolving Frameworks," is [unverified]. Copies: https://nzjohng.github.io/publications/papers/EFPL.pdf ; https://scispace.com/papers/evolving-frameworks-a-pattern-language-for-developing-object-u9rpgxh4tz. Background on the Rule of Three: Tracz, W. (1988), "Software Reuse Myths," *ACM SIGSOFT Software Engineering Notes* [details unverified].

**What this implies for agents.** This is the closest thing the literature has to a ready-made benchmark protocol. (1) **Three examples first**: an agent should not be credited for a framework drawn from one task. (2) **"Pay for their own development"**: the examples must be real, useful applications, not toy probes. (3) **The white-box to black-box path** gives *observable stages*, so a benchmark can score how far an agent's framework has matured: does it start with inheritance or copy-and-modify, find hot spots (the places where applications differ), then turn those into pluggable parameters? (4) **Hot spots** are a concrete measure: is the agent's framework flexible exactly where the problem family varies, and fixed where it does not? Precision and recall of hot spots against a known ground-truth set of variation points could be scored.

### 2.3 Brian Foote & William Opdyke, lifecycle patterns (1994/95); Foote & Yoder, "Big Ball of Mud" (1997)

**Core claim.** Object-oriented abstractions go through three phases: a **prototype phase** (quick, loosely structured, with expedient code borrowing through inheritance), an **expansionary phase** (subclasses added for new requirements, not yet general), and a **consolidation phase** (refactoring that recasts inheritance as composition and pulls shared behaviour into abstract classes). Foote's talk slides call consolidation the stage where "entropy reduction" happens **[secondary]**. Foote and Yoder's "Big Ball of Mud" adds that most real systems are haphazardly structured, and that piecemeal growth, throwaway code and periodic reconstruction are rational responses to uncertainty, not just failures of discipline.

**Sources.** Foote, B., & Opdyke, W. (1995). "Lifecycle and Refactoring Patterns that Support Evolution and Reuse," in *Pattern Languages of Program Design* (presented at PLoP '94): https://www.laputan.org/lifecycle/Lifecycle.html. Foote, "A Fractal Model of the Lifecycle of Reusable Objects": https://www.laputan.org/frameworks/fractal.html. Foote, B., & Yoder, J. (1997/1999). "Big Ball of Mud": https://www.laputan.org/mud/.

**What this implies for agents.** Agents are very good at the *expansionary* phase: adding one more special case, one more flag, one more subclass. Consolidation is what usually goes missing. It needs a reason (accumulated mess), a view across many changes, and permission to make changes that do not add features. The work William Opdyke's PhD (1992) helped define, *refactoring*, is the mechanism of consolidation. A benchmark should include a stage where the reward is for *reducing* complexity while keeping behaviour the same, and should check whether the agent starts consolidation on its own after an expansionary stretch.

### 2.4 The Rule of Three (Don Roberts, via Martin Fowler's *Refactoring*, 1999)

**Core claim.** Do not abstract on the first or second occurrence. **[secondary; reproduced by many readers]**: "The first time you do something, you just do it. The second time you do something similar, you wince at the duplication, but you do the same anyway. The third time you do something similar, you refactor." Fowler credits the rule to Don Roberts ("Three strikes and you refactor").

**Source.** Fowler, M. (1999; 2nd ed. 2018). *Refactoring: Improving the Design of Existing Code*, ch. 2. See https://en.wikipedia.org/wiki/Rule_of_three_(computer_programming).

**What this implies for agents.** The rule assumes the developer *remembers* the first two occurrences. An agent without memory meets every occurrence as the first, so the rule can never fire. Inside a single long context the rule can work, but agents have the opposite bias: models often abstract too early, on the first occurrence, producing helper functions and configuration layers nobody asked for. A benchmark can test the rule's timing in both directions: penalise premature abstraction (one or two instances) and penalise missed abstraction (five or more instances of the same pattern without consolidation).

### 2.5 Harvested versus foundation frameworks (Martin Fowler, 2003 onward); "Frameworks are extractions" (David Heinemeier Hansson, 2006)

**Core claim (Fowler).** There are two ways to build a shared platform or framework. A *foundation* framework is designed up front: you analyse the needs of the applications that will use it and then build it. A *harvested* framework is extracted later: "To build a platform by harvesting, you start by not trying to build a platform, but by building an application" **[secondary]**. You then pull out what turns out to be common. Fowler's entry was first published as "FoundationFramework" and later renamed "FoundationPlatform" because his vocabulary changed, but in his words "the core thinking, however, remains the same" **[secondary]**. The HarvestedPlatform entry is dated 3 June 2003 **[secondary]**. Fowler favours harvesting, because foundation frameworks tend to be built for imagined needs.

**Core claim (DHH).** In a March 2006 Signal v. Noise post about Rails 1.1, David Heinemeier Hansson wrote: "Frameworks are extractions." **[secondary; the wording is the post's]**. At RailsConf 2013 he repeated it as frameworks "are not inventions, they're extractions" **[secondary, transcript]**, and said nearly every good feature in Rails had come from Basecamp or something derived from it. Rails was extracted from Basecamp at 37signals and first released in July 2004.

**Sources.** https://martinfowler.com/bliki/HarvestedPlatform.html ; https://martinfowler.com/bliki/FoundationPlatform.html ; https://signalvnoise.com/archives2/rails_11_loaded_with_37s_extractions ; RailsConf 2013 talk "Patterns of Basecamp's Application Architecture," transcript summary at https://rubyevents.org/talks/patterns-of-basecamp-s-application-architecture.

**What this implies for agents.** "Extraction" assumes there is a working application to extract *from*, and an author who lived with that application long enough to know which parts generalise. This is the strongest form of the dossier's hypothesis. A benchmark following this model would have the agent build several real applications in a domain over a long session, then ask (or, more tellingly, *not* ask) it to extract a framework. A key measure: does the extracted framework *shrink* the original applications when they are rewritten on top of it? A harvested framework should cut their size and time-to-change. A foundation framework imagined in advance often does not. Note also the counter-tradition: some important frameworks were designed foundation-style around a single insight (React's virtual DOM, for example). Files 01 and 02 should show how common each origin is.

### 2.6 YAGNI and Extreme Programming (late 1990s)

**Core claim.** "You Aren't Gonna Need It": do not build generality for features you only expect. A common formulation attributed to Ron Jeffries: "Always implement things when you actually need them, never when you just foresee that you need them" **[from memory]**. Related XP practices: the simplest thing that could possibly work, refactoring all the time, and Kent Beck's later advice, "for each desired change, make the change easy (warning: this may be hard), then make the easy change" **[from memory; a 2012 tweet]**.

**Sources.** Beck, K. (1999). *Extreme Programming Explained.* Jeffries, Anderson & Hendrickson (2000), *Extreme Programming Installed*. Fowler, "Yagni" bliki (2015).

**What this implies for agents.** YAGNI makes discipline about the *timing* of abstraction a mark of good engineering. Agents asked to "build a framework" in one go violate YAGNI by definition. In a benchmark, YAGNI is the null hypothesis that any new framework has to beat: the agent should add an abstraction only when the task stream *pulls* it in. Beck's "make the change easy" describes framework invention in small: when a change is hard, first change the structure so that it becomes easy. An agent that routinely does this preparatory refactoring is doing small-scale framework work.

### 2.7 Sandi Metz, "The Wrong Abstraction" (2014/2016)

**Core claim.** "Duplication is far cheaper than the wrong abstraction." **[secondary; Metz's own 2016 post says she first said it at RailsConf 2014]**. Once an abstraction is shown to be wrong, the best strategy is to put the duplication back and let the code show what is right. The warning signs: shared code that needs more and more parameters and conditional branches to serve diverging callers.

**Source.** Metz, S. (20 January 2016). "The Wrong Abstraction." https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction.

**What this implies for agents.** This is the other side of the Rule of Three: you also need the ability to *undo* an abstraction. Agents tend to keep whatever structure exists (the "sunk code" bias, plus instructions to keep changes small), so they pile flags onto a wrong abstraction instead of taking it apart. A benchmark should include a stage that *breaks* an earlier abstraction (the requirements diverge) and score whether the agent un-abstracts at the right time. Parameter and branch counts in shared code are cheap, automatic proxies for the warning signs Metz describes.

### 2.8 Casey Muratori, "Semantic Compression" (2014)

**Core claim.** Write the concrete code first. Then, when the same thing appears again, "compress" it into a reusable piece, much as a compressor finds repeated substrings. Architecture should *emerge* from repeated compression of working code, not from UML or class hierarchies designed in advance. Muratori's slogan: make your code usable before you try to make it reusable **[from memory; the search did not confirm the exact wording]**.

**Sources.** Muratori, C. (28 May 2014). "Semantic Compression." https://caseymuratori.com/blog_0015 ; follow-up "Complexity and Granularity," https://caseymuratori.com/blog_0016.

**What this implies for agents.** The compression metaphor is useful for agents because it can be *operationalised*: library-learning systems in program synthesis literally search for sub-programs that compress a corpus (see file 04). Muratori's version insists that what gets compressed is *one's own working code* produced over time. A benchmark can measure compression directly: total code size across the task stream, with and without the agent's extracted abstractions, normalised for behaviour. That is a minimum-description-length view of "a better framework."

---

## Cluster 3 — Patterns, form and fit: the Alexandrian tradition

### 3.1 Christopher Alexander, *Notes on the Synthesis of Form* (1964)

**Core claim.** Every design problem is an effort to achieve fitness between a *form* and its *context* **[from memory, close to the book's opening wording]**. We cannot describe good fit directly. We can only notice *misfits*, specific ways the form fails its context, and good fit is the absence of misfits. Alexander contrasts the *unselfconscious process* of traditional cultures (forms adjusted slowly by many small corrections to misfits, over generations) with the *selfconscious process* of modern professional design (one designer trying to resolve every requirement in his head, which overloads him and produces arbitrary forms). He proposed breaking the requirements into nearly independent subsystems of interacting misfits.

**Sources.** Alexander, C. (1964). *Notes on the Synthesis of Form.* Harvard University Press. Chapter titles include "Goodness of Fit," "The Source of Good Fit," "The Unselfconscious Process," "The Selfconscious Process." Commentary: arXiv 2302.12087 ("Notes on 'Notes on the Synthesis of Form'"), https://arxiv.org/pdf/2302.12087. A preprint dated 1 October 2026, "A Design Theory for AI-Assisted Software Development Derived from Christopher Alexander's Theory of Form" (arXiv 2610.01372, https://arxiv.org/pdf/2610.01372), proposes a design theory for AI-assisted software based on this book. Its abstract says fit "can be perceived only negatively, through the absence of identified misfits." The full text was not read.

**What this implies for agents.** Alexander gives a precise model of what "lived experience" contributes: **a growing list of misfits**. Framework evolution in human communities looks like his *unselfconscious* process: thousands of users file issues, each a misfit, and the framework adjusts piece by piece. An agent asked to design a framework from scratch is in the *selfconscious* position, and Alexander predicts arbitrary results unless the misfits are made explicit. For a benchmark this suggests (a) giving the agent a way to log misfits as it works (a friction journal) and (b) scoring a new framework on how many logged misfits it resolves without adding new ones. The October 2026 preprint shows the idea is already being applied to AI-assisted development.

### 3.2 Alexander, *A Pattern Language* (1977) and *The Timeless Way of Building* (1979); Beck & Cunningham (1987); the Gang of Four (1994)

**Core claim.** A *pattern* names a recurring problem in a context, together with the core of a solution that can be reused "a million times over" without ever being done the same way twice (from Alexander's introduction to *A Pattern Language*) **[from memory]**. Patterns link into a *language* that supports piecemeal, generative design. Kent Beck and Ward Cunningham brought the idea to software at OOPSLA 1987 ("Using Pattern Languages for Object-Oriented Programs"). The Gang of Four catalogue followed. Its introduction makes the key point for this dossier: "Design patterns capture solutions that have developed and evolved over time. Hence they aren't the designs people tend to generate initially. They reflect untold redesign and recoding as developers have struggled for greater reuse and flexibility in their software." **[secondary; the second and third sentences are reproduced by secondary sources, the first is from memory]**.

**Sources.** Alexander, Ishikawa & Silverstein (1977), *A Pattern Language*, Oxford University Press. Alexander (1979), *The Timeless Way of Building*. Beck & Cunningham (1987), OOPSLA workshop paper. Gamma, Helm, Johnson & Vlissides (1994), *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley.

**What this implies for agents.** The Gang of Four say outright that good designs are *not* the first ones people produce. They come from "untold redesign." Agents have absorbed the *results* of that redesign (every pattern book is in the training data) without going through the process. That lets them reproduce known patterns very well. It says nothing about whether they could *discover* a new one. A benchmark should therefore pay for *new* patterns, solutions to a recurring problem in a synthetic domain where the known patterns do not fit, and should check that the pattern was induced from the agent's own repeated attempts. Pattern writing also supplies a *format* for an agent's output: problem, context, forces, solution, consequences. That format can be checked mechanically.

### 3.3 Richard P. Gabriel, *Patterns of Software* (1996): habitability and piecemeal growth

**Core claim.** Gabriel brought Alexander's ideas to code. Software should be *habitable*: programmers who come to it later should be able to understand it and change it comfortably and confidently. Software grows *piecemeal*, like a town, and is not built from a master plan. Abstraction pursued for its own sake can damage habitability by compressing code so far that it can no longer be understood **[paraphrase from memory]**.

**Source.** Gabriel, R. P. (1996). *Patterns of Software: Tales from the Software Community.* Oxford University Press. Free PDF at dreamsongs.com.

**What this implies for agents.** Habitability is a quality judged by the *next* inhabitant. That fits agents well, because the next inhabitant may be another agent session with no memory. A practical benchmark measure: give a fresh agent (no history) the new framework and a set of change requests, and measure success rate and token cost. A habitable framework should be learnable by a newcomer. This also guards against the Muratori risk of "compression" that is unreadable.

---

## Cluster 4 — Laws of abstraction, complexity and evolution

### 4.1 David Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (1972)

**Core claim.** Modules should be designed around *information hiding*, not around steps in a flowchart. "We propose instead that one begins with a list of difficult design decisions or design decisions which are likely to change. Each module is then designed to hide such a decision from the others." **[from memory; this is the paper's best-known passage]**.

**Source.** Parnas, D. L. (1972). *Communications of the ACM* 15(12): 1053–1058.

**What this implies for agents.** Parnas's criterion requires *knowing which decisions are likely to change*, and that is knowledge about the future that comes mostly from experience of the past. It is the same kind of knowledge as Roberts & Johnson's hot spots. An agent with a history of change requests can apply Parnas directly. An agent without one has to guess. A benchmark can score Parnas-quality by counting how many modules each later change request touches: a good decomposition keeps most changes inside one module.

### 4.2 Melvin Conway, "How Do Committees Invent?" (1968)

**Core claim.** "Organizations which design systems ... are constrained to produce designs which are copies of the communication structures of these organizations." **[from memory; standard formulation]**.

**Source.** Conway, M. E. (1968). *Datamation* 14(4): 28–31.

**What this implies for agents.** Frameworks carry the social shape of whoever made them. Rails reflects a small product team. Angular reflects a big company's need for many teams to share a structure. Kubernetes reflects Google's operations experience. If agents design frameworks, Conway's law predicts the result will reflect the *agent's* communication structure: the context window, tool interfaces, the boundaries between subagents. In file 04's terms, a framework made "by agents, for agents" might use modules sized to fit a context window and interfaces that are easy to describe in text. That is a testable prediction: check whether agent-invented abstractions cluster at sizes that track context limits.

### 4.3 Frederick P. Brooks Jr., *The Mythical Man-Month* (1975) and "No Silver Bullet" (1986)

**Core claims.**
- "Plan to throw one away; you will, anyhow." **[from memory; MMM ch. 11]**. You understand the problem only after building a first version. Brooks softened this in the 1995 anniversary edition, saying the waterfall assumption behind it was wrong and favouring incremental development instead.
- "No Silver Bullet": "There is no single development, in either technology or management technique, which by itself promises even one order-of-magnitude improvement within a decade in productivity, in reliability, in simplicity." **[from memory]**. Brooks separates **essential** complexity (inherent in the problem, the "construct of interlocking concepts") from **accidental** complexity (introduced by tools and representations). High-level languages, time-sharing and unified environments removed much of the accidental kind, so further big gains must come from attacking the essence. His suggested remedies included buying rather than building, rapid prototyping, *growing* software incrementally rather than building it, and cultivating "great designers," because "great designs come from great designers" **[from memory]**.

**Sources.** Brooks (1975/1995), *The Mythical Man-Month*, Addison-Wesley. Brooks (1986/1987), "No Silver Bullet: Essence and Accidents of Software Engineering," IFIP / *IEEE Computer* 20(4).

**What this implies for agents.** (a) Frameworks attack *accidental* complexity. The essential/accidental split gives a criterion for a benchmark: a new framework is better only if it removes complexity that is *not* inherent in the domain. That can be estimated by comparing code size or change effort against a "domain-minimal" reference solution. (b) "Plan to throw one away" is cheap for agents: code costs almost nothing, so an agent can throw away *many* prototypes. This may be the strongest argument *for* agent framework invention. If the knowledge Naur and Brooks care about comes from building and discarding, agents can build and discard far faster, *provided they keep what they learned from each discarded version*. (c) Brooks's "great designers" point is a reminder that conceptual integrity, one mind's coherent vision, matters. Swarms of agents may struggle to achieve it.

### 4.4 Meir "Manny" Lehman, laws of software evolution (1974–1996)

**Core claim.** For E-type systems (software embedded in a real-world activity): **Continuing Change**, "an E-type system must be continually adapted or it becomes progressively less satisfactory" **[secondary, Wikipedia's standard wording]**; and **Increasing Complexity**, "as an E-type system evolves, its complexity increases unless work is done to maintain or reduce it" **[secondary]**. The other laws cover self-regulation, conservation of familiarity, continuing growth, declining quality, and evolution as a feedback system. Studies of open-source projects support some laws (continuing change, continuing growth, feedback system) and not others.

**Sources.** Lehman, M. M. (1980). "Programs, Life Cycles, and Laws of Software Evolution." *Proceedings of the IEEE* 68(9). Lehman (1996), "Laws of Software Evolution Revisited," https://www.cs.kent.edu/~jmaletic/cs63902/Papers/Lehman96.pdf. Summary: https://en.wikipedia.org/wiki/Lehman%27s_laws_of_software_evolution.

**What this implies for agents.** Lehman supplies the *engine* behind the dossier's hypothesis. Every framework, once in use, gains complexity and drifts away from its users' needs. That builds up the friction that eventually justifies a successor (Struts → Spring, Backbone → React). A benchmark designed this way should *model Lehman's dynamics*: requirements that change over the task stream so that the original framework becomes less and less satisfactory. The question is whether the agent notices the decline and responds to it. The "conservation of familiarity" law also predicts a cost to *switching*, which the benchmark should count.

### 4.5 Richard P. Gabriel, "Worse is Better" (1989/1991)

**Core claim.** Gabriel contrasted the MIT/Stanford "right thing" style (correctness, consistency and completeness, with interface simplicity above implementation simplicity) with the New Jersey "worse is better" style (implementation simplicity first). He argued that the second spreads better: a simple, half-right system gets ported and adopted widely, then improved, like a virus. His prime example was Unix and C, which he called "the ultimate computer viruses" **[from memory]**. Gabriel later argued both sides ("Worse Is Better Is Worse," under a pseudonym, 1991; "Is Worse Really Better?" 1992).

**Sources.** Gabriel (1989/1991), section "The Rise of 'Worse is Better'" of "Lisp: Good News, Bad News, How to Win Big." Spread widely from 1991 after Jamie Zawinski circulated it. https://www.dreamsongs.com/WorseIsBetter.html ; https://web.stanford.edu/class/cs240/readings/worse_is_better.pdf.

**What this implies for agents.** Whether a framework "wins" depends only partly on design quality. A technically better agent-invented framework could still lose to a simpler, more portable, "good enough" one. For the benchmark, this argues for measuring *intrinsic* quality (code size, defects, change effort) separately from *adoption* proxies (how quickly a fresh agent or human picks it up). It also suggests that agents, which are trained to produce complete, polished answers, may lean toward the "right thing" and over-build. Their frameworks may be more complete and less viral.

### 4.6 Joel Spolsky, "The Law of Leaky Abstractions" (11 November 2002)

**Core claim.** "All non-trivial abstractions, to some degree, are leaky." **[verified in multiple sources]**. TCP hides an unreliable network until the cable is cut. SQL hides query plans until a query is slow. Because abstractions leak, people still have to learn what is underneath, so "the abstractions save us time working, but they don't save us time learning" **[from memory; not confirmed by search]**.

**Source.** https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/.

**What this implies for agents.** Leaks are found only through *use under varied conditions*, which is again lived experience. Agents have one advantage here: they have read about the leaks of every popular abstraction. But they will not know the leaks of an abstraction they have just invented until they run into them. A benchmark should include adversarial or edge-case tasks *after* a framework is invented, to find leaks, and measure how much of the underlying layer the agent must reach into ("escape hatch" usage). Frequent use of escape hatches means a leaky abstraction.

### 4.7 Hyrum's Law (Hyrum Wright, c. 2012; popularised in *Software Engineering at Google*, 2020)

**Core claim.** "With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody." **[secondary; matches archived hyrumslaw.com]**.

**Sources.** https://www.hyrumslaw.com/ (archived copy: https://www.gwern.net/docs/www/www.hyrumslaw.com/80a99df5dd87f0da9cb8ceb14399cc94504468b5.html). Winters, Manshreck & Wright (2020), *Software Engineering at Google*, O'Reilly.

**What this implies for agents.** Once a framework has users, its implementation becomes its interface, and evolution gets harder. This is part of why successors appear *beside* frameworks rather than inside them. Agents may make Hyrum's Law worse: they depend on observed behaviour in tests and examples rather than on documented contracts. There is also a flip side. An agent-maintained framework whose users are all agents could in principle migrate every caller automatically (codemods at scale), which would weaken Hyrum's Law and change the economics of framework succession. A benchmark could measure how much of an agent's framework API is "accidentally depended upon" by the agent's own later code.

### 4.8 Ben Moseley & Peter Marks, "Out of the Tar Pit" (2006)

**Core claim.** "Complexity is the single major difficulty in the successful development of large-scale software systems" **[from memory]**. Building on Brooks, they name *state* (and secondarily, control flow and code volume) as the main source of accidental complexity, and propose Functional Relational Programming: essential state in relations, essential logic in pure functions and declarative constraints, accidental state and control kept apart. They also explain why informal reasoning and testing fail as state grows.

**Source.** Moseley, B., & Marks, P. (2006). "Out of the Tar Pit." Software Practice Advancement (SPA) 2006.

**What this implies for agents.** The paper shows how a *theoretical* diagnosis can produce an architecture *without* a long personal history with one tool. It argues from first principles about where complexity comes from. That is a second route to invention, alongside friction: diagnosis from theory. Agents may be relatively strong at this route, since it relies on knowing the literature. The benchmark should allow both routes and record which one the agent used: did its framework come from logged friction, or from applying a known principle such as "isolate state"?

### 4.9 Rich Hickey, "Simple Made Easy" (Strange Loop, 2011)

**Core claim.** *Simple* (one fold or braid, not interleaved; objective) is different from *easy* (near at hand, familiar; relative to the person). Most tools optimise for easy. Hickey's verb "complect" means braiding concerns together. Simplicity is a choice that pays off over a system's life, while ease pays off at the start.

**Source.** Hickey, R. (2011). Talk at Strange Loop, St. Louis, October 2011. Video on InfoQ. Transcripts: https://github.com/matthiasn/talk-transcripts.

**What this implies for agents.** Agents are strongly drawn to *easy*. They reach for what is most common in their training data, which is close to Hickey's "near at hand." The dossier's worry that agents will never leave the familiar is Hickey's simple/easy distinction applied to models. A benchmark should check whether agent-invented abstractions reduce *complecting*, for example by measuring how many concerns each module mixes, rather than just looking familiar.

---

## Cluster 5 — Language designers on how abstractions are invented

### 5.1 Guy L. Steele Jr., "Growing a Language" (OOPSLA 1998 keynote)

**Core claim.** Neither a small nor a large language will do. A language must be designed to *grow*, mainly through its users adding words (libraries, abstractions) that look like built-in ones. "From now on, a main goal in designing a language should be to plan for growth." **[secondary]**. "A language design can no longer be a thing. It must be a pattern—a pattern for growth—a pattern for growing the pattern for defining the patterns that programmers can use for their real work and their main goal." **[secondary]**. Steele performed the talk using only one-syllable words, defining every longer word before using it, to show what it is like to grow a language from a small base. He argued that growing should be shared with users and not left to the designer alone.

**Source.** Steele, G. L. (1998/1999). "Growing a Language." *Higher-Order and Symbolic Computation* 12: 221–236. PDF: https://ranger.uta.edu/~weems/steele.pdf.

**What this implies for agents.** Steele moves the location of invention: frameworks are how *users* grow a language. The question is whether the base tools give users (or agents) the means to add abstractions that work as well as built-in ones (macros, operator overloading, generics, plugin hooks). For a benchmark, the tool the agent is given should be *growable*, with clear extension points, so that the agent's inventions can show up as library growth rather than forks. Steele's method in the talk, defining terms before use, is also a model for agent-built vocabularies: an agent that keeps a glossary of its own abstractions and uses it consistently is "growing a language."

### 5.2 Alan Kay and Smalltalk ("The Early History of Smalltalk," 1993)

**Core claims.** Kay's inventions came from combining experience across fields (biology, Sketchpad, Simula, LOGO, children's learning), not from frustration with one tool. Widely attributed maxims: "Simple things should be simple, complex things should be possible" **[from memory; attribution standard]**; "The best way to predict the future is to invent it" **[from memory]**; "point of view is worth 80 IQ points" **[from memory]**. In "The Early History of Smalltalk," Kay describes the core of object orientation as recursive "computers all the way down," communicating by messages, an idea he says came partly from biological cells and the ARPA network [paraphrase].

**Source.** Kay, A. C. (1993). "The Early History of Smalltalk." HOPL-II, *ACM SIGPLAN Notices* 28(3).

**What this implies for agents.** Kay is the counterexample to "only friction produces frameworks." His inventions came from *analogy across domains* and a *vision of future use* (the Dynabook), not from years of pain with one tool. Agents may be relatively well placed for this route because they have broad training across fields. A benchmark could include a "transfer" condition: give the agent a domain where a structure borrowed from an unrelated field (for example, an actor model taken from biology) is the key insight, and check whether it finds it.

### 5.3 Rich Hickey and the origin of Clojure (2007; HOPL IV paper 2020)

**Core claim.** Clojure is a clear case of an abstraction born of lived experience. Hickey had spent many years as a consultant and developer in C++, Java and C#, and had taught Advanced C++ at NYU. He told Michael Fogus that "five more years of it cured me of that" **[verified, from Code Quarterly 2011 interview transcription]**. Before Clojure he made four attempts to bridge Lisp with Java or the CLR (jfli, Foil, Lisplets, DotLisp) **[verified, editor's introduction to the same interview]**. He started Clojure "while on a sabbatical I had given myself," and it "subsequently demanded far more time than the sabbatical I planned" **[verified]**. "Had it been a financially motivated undertaking, I'm sure Clojure would not exist." **[verified]**. In a Linux Journal interview he explained that his clients required either the JVM or .NET, and Lisp could not reach those platforms, so he made one that could **[secondary]**. The clojure.org Rationale states the goals: a Lisp, for functional programming, symbiotic with an established platform, designed for concurrency. In a 2018 podcast he said that if he had to keep programming in Java he would not still be a programmer **[secondary, paraphrase]**. HOPL details about his specific earlier domains (for example scheduling and broadcast systems) are [unverified].

**Sources.** Hickey, R. (2020). "A History of Clojure." *Proc. ACM Program. Lang.* 4(HOPL), Article 71, https://doi.org/10.1145/3386321 ; https://clojure.org/about/history. Fogus, M. (2011). "Rich Hickey Q&A," *Code Quarterly*, transcription at https://gist.github.com/rduplain/c474a80d173e6ae78980b91bc92f43d1. Rationale: https://clojure.org/rationale.

**What this implies for agents.** The Clojure story has every part the dossier's hypothesis predicts: (1) years of friction with mainstream tools (mutable, stateful objects: "the new spaghetti code" in his 2009 QCon slides **[secondary]**); (2) earlier failed or partial attempts (four bridge projects); (3) a period of concentrated, *unpaid* time free of delivery pressure; (4) a constraint from the platform (it had to run on the JVM or CLR); and (5) a clear *value system* (simplicity, immutability). For agents, items (2) and (3) are cheap to simulate: give the agent unscored "sabbatical" time and let it attempt and discard. Items (1) and (5) are hard: friction has to accumulate *in the agent*, and values have to be stable across sessions. A benchmark could include a "sabbatical budget," compute the agent may spend on unrewarded tool-building, and check whether it uses that budget well.

### 5.4 Bjarne Stroustrup, *The Design and Evolution of C++* (1994)

**Core claim (paraphrase).** C++ grew out of Stroustrup's PhD work at Cambridge. Simula's classes helped him organise a distributed-systems simulator, but Simula's implementation was too slow to use. Rewriting the simulator in BCPL was fast but painful. At Bell Labs in 1979 he set out to combine Simula's organisation with C's efficiency ("C with Classes"). The book states his design rules plainly, among them that no feature should cost anything for programs that do not use it.

**Source.** Stroustrup, B. (1994). *The Design and Evolution of C++.* Addison-Wesley. Also HOPL-II (1993) and HOPL-III (2007) papers.

**What this implies for agents.** This is the textbook story of friction: one person living with two tools, each with a different failing, and merging their strengths. It suggests a specific benchmark design, the **"two flawed tools"** set-up: give an agent two tools with complementary failings (one expressive but slow, one fast but low-level) and a long stream of tasks. Check whether it invents a hybrid.

### 5.5 Bret Victor, "Inventing on Principle" (CUSP, 2012)

**Core claim.** Creators need an immediate connection to what they create **[from memory; the talk's central principle]**. Victor argues that inventors work best when guided by a *principle*, a moral sense of something wrong in the world, and use it to find and fix violations wherever they appear. His demonstrations of live-coding environments influenced later tools (Swift Playgrounds, Light Table, and parts of the hot-reload movement) [influence claims partly unverified].

**Source.** Victor, B. (2012). "Inventing on Principle." Talk at CUSP Conference, January 2012. Also "Learnable Programming" (2012), worrydream.com.

**What this implies for agents.** Victor adds something the friction story underplays: inventors *care*. A principle acts as a long-lived value that turns many small frictions into one mission. Agents do not have persistent values across sessions unless these are supplied (system prompts, a "constitution" for the project). A benchmark could compare agents given an explicit design principle ("minimise distance between edit and feedback") with agents given none, and see whether principled agents invent more coherent frameworks.

---

## Cluster 6 — Innovation, adoption and spread: why a better framework wins or loses

### 6.1 Eric von Hippel, lead users and user innovation (1986; 2005)

**Core claim.** Many innovations come from *users*, not manufacturers. Lead users are defined by two criteria: "(1) They face needs that will be general in a marketplace - but face them months or years before the bulk of the marketplace encounters them; (2) they expect to benefit significantly by obtaining a solution to those needs" **[secondary, quoted in von Hippel & Riggs 1996 citing von Hippel 1986/1988]**. In *Democratizing Innovation* (2005), von Hippel extended this to open-source software, where users innovate and share freely.

**Sources.** von Hippel, E. (1986). "Lead Users: A Source of Novel Product Concepts." *Management Science* 32(7): 791–805. von Hippel (2005), *Democratizing Innovation*, MIT Press (free online). Collected papers: https://web.mit.edu/evhippel/www-old/papers/evh-01.htm.

**What this implies for agents.** Framework authors are textbook lead users. DHH at 37signals, Jordan Walke at Facebook and Hickey as a consultant all met problems early, at high intensity, and stood to gain from solving them. For agents, the question is whether an agent can be put in a *lead-user position*: given demands that are ahead of what the existing tools handle, and a stake in the result (reward tied to long-run productivity, not per-task success). Coding agents in 2026 may be lead users in their *own* right. They hit the limits of human-oriented tools (verbose output, interactive prompts, documentation shaped for humans) before anyone else does. File 04 may find early agent-made tools that follow this pattern.

### 6.2 Everett Rogers, *Diffusion of Innovations* (1962; 5th ed. 2003)

**Core claim.** Adoption follows an S-curve across innovators, early adopters, early majority, late majority and laggards. Five perceived attributes predict how fast an innovation spreads: **relative advantage, compatibility, complexity (or simplicity), trialability, observability**. Rogers also stresses communication channels, social systems and opinion leaders.

**Source.** Rogers, E. M. (1962/2003). *Diffusion of Innovations.* Free Press.

**What this implies for agents.** Rogers's five attributes make a ready-made scoring rubric for whether an agent-invented framework *could* spread: relative advantage (measured gains), compatibility (works with existing code and idioms), simplicity (learning curve), trialability (can be adopted for one component), observability (the advantage shows in a demo). Framework history shows how much observability matters: the 2005 "build a blog in 15 minutes" Rails screencast is the classic example [details in file 01]. A benchmark could ask the agent to produce not only the framework but its "diffusion package" (README, migration guide, demo) and score these separately.

### 6.3 Clayton Christensen, disruptive innovation (1997)

**Core claim.** Disruptive innovations start out *worse* on the measures incumbents care about, but better on a new dimension (simplicity, cost, convenience). They win a neglected segment and then move upmarket.

**Source.** Christensen, C. M. (1997). *The Innovator's Dilemma.* Harvard Business School Press.

**What this implies for agents.** Many successful frameworks were disruptive in this sense: PHP and Rails versus enterprise Java, Node versus threaded servers, Flask versus Django. A benchmark that scores a new framework only on the incumbent's measures (features, performance) will miss disruptive inventions. Include at least one measure that the incumbent framework does not optimise, for example time from zero to a working prototype, or how easily a fresh agent can understand the code.

### 6.4 Network effects, adoption data and the Lindy effect

**Core claims.**
- **Network effects.** A framework's value grows with its users: libraries, Stack Overflow answers, tutorials, hiring pools, and now *training data*. Leo Meyerovich and Ariel Rabkin's study of language adoption (213,471 SourceForge projects, 590,000 Ohloh projects and surveys of 1,000–13,000 programmers) found that adoption follows a power law, and that social and ecosystem factors (existing code, open-source libraries, familiarity) outweigh intrinsic language features in developers' choices **[secondary for numbers and the power law; the specific ranking of factors is from memory]**. They also found that languages tend to grow by expanding into new domains (numpy, Rails cited as examples) **[secondary]**.
- **Library selection.** Larios Vargas et al. (ESEC/FSE 2020) interviewed 16 developers from 11 businesses and surveyed 115. They identified 26 technical, human and economic factors in choosing a library, eight of them new to the literature, and found that selection is largely ad hoc **[secondary]**.
- **Lindy effect.** For non-perishable things like technologies, life expectancy grows with current age: a tool that has lasted 20 years will probably last about 20 more. Popularised by Nassim Taleb (*Antifragile*, 2012), building on Mandelbrot and a 1964 essay by Albert Goldman [attribution chain partly unverified].

**Sources.** Meyerovich, L. A., & Rabkin, A. S. (2013). "Empirical analysis of programming language adoption." OOPSLA 2013, pp. 1–18. DOI 10.1145/2509136.2509515. https://lmeyerov.github.io/projects/socioplt/papers/oopsla2013.pdf. Larios Vargas, Aniche, Treude, Bruntink & Gousios (2020), https://arxiv.org/abs/2005.12574.

**What this implies for agents.** LLMs make network effects much stronger. A framework that is well represented in training data is one that agents write fluently, which produces more code in that framework, which strengthens its place in future training data. This is a structural headwind for *any* new framework, agent-invented or not, and it suggests "agentic Lindy": older, well-documented tools become even harder to displace. It also explains part of the dossier's hypothesis. Agents not only *lack* the experience to invent. They are *pulled* toward the incumbent. A benchmark should check whether an agent's use of its *own* new framework stays stable across sessions, or slips back to incumbent idioms. That slippage is a measurable "gravity" effect.

### 6.5 Dan McKinley, "Choose Boring Technology" (30 March 2015)

**Core claim.** Every company has a small budget of "innovation tokens," roughly three **[from memory; secondary sources give the number]**. Adopting a non-boring technology spends one. Boring technologies have failure modes that are well understood. The total cost of a technology choice includes operating it, and adding a technology to a stack costs more than its local benefits suggest.

**Source.** McKinley, D. (2015). https://mcfunley.com/choose-boring-technology. Critiques: Glyph, "Against Innovation Tokens" (2024), https://blog.glyph.im/2024/07/against-innovation-tokens.html.

**What this implies for agents.** McKinley states the *conservative prior* that any new framework has to overcome, and agents trained on engineering advice have taken that prior in. An agent that never proposes a new abstraction may simply be following good advice. One that proposes one too freely is spending tokens recklessly. A benchmark should include the cost of adoption (migration, a second way of doing things) in its scoring, so that the agent is rewarded for innovating only when the gain clearly exceeds the token's cost. This also means "the agent didn't invent a framework" is not automatically a failure. It may be the right call.

### 6.6 Documentation, community and timing

**Synthesis.** Across the origin stories (see files 01 and 02), a better framework won when several things lined up: (a) a *platform shift* that reset the incumbent's advantage (the web, AJAX, mobile, multicore, GPUs, LLMs); (b) a *showcase application* that proved it in production (Basecamp for Rails, Facebook for React, Google for Angular and Kubernetes); (c) *documentation and onboarding* good enough for trialability (tutorials, screencasts, "getting started" in minutes); (d) a *community and governance* able to absorb the issues users raised, which is Alexander's unselfconscious process; and (e) *timing*, arriving when the pain was widely felt but before a rival had locked in the network effects. Christensen and Rogers explain (a)–(c); von Hippel explains who the inventor tends to be; Gabriel explains why the simpler option often wins (e).

**What this implies for agents.** Of these five factors, an agent working alone controls only (c) and part of (b). The benchmark should therefore separate *invention quality* (can the agent make a better abstraction?) from *diffusion success* (would it win?), and should not use real-world adoption as a measure, because it depends on factors outside the agent's control.

---

## Cluster 7 — Measuring whether an abstraction is "better"

### 7.1 Thomas Green & Marian Petre, cognitive dimensions of notations (1989; 1996)

**Core claim.** Notations and programming systems can be evaluated along a shared vocabulary of "cognitive dimensions," each a trade-off rather than a scale with a single best end. The main dimensions **[from memory, standard list]**: *viscosity* (resistance to change), *premature commitment*, *hidden dependencies*, *abstraction gradient* (minimum and maximum levels of abstraction, and whether the system is abstraction-hating, abstraction-tolerant or abstraction-hungry), *error-proneness*, *hard mental operations*, *progressive evaluation*, *role-expressiveness*, *secondary notation*, *visibility*, *closeness of mapping*, *consistency*, *diffuseness/terseness*, and *provisionality*.

**Sources.** Green, T. R. G. (1989). "Cognitive dimensions of notations." In *People and Computers V*. Green, T. R. G., & Petre, M. (1996). "Usability analysis of visual programming environments: a 'cognitive dimensions' framework." *Journal of Visual Languages and Computing* 7(2): 131–174.

**What this implies for agents.** Cognitive dimensions give a vocabulary for *why* a framework is better, which the agent can be asked to use in its design rationale and which human or model judges can score. Several dimensions can be measured automatically in a benchmark: *viscosity* (how many files or lines change for a standard modification), *hidden dependencies* (coupling not visible at the call site), *diffuseness* (tokens per feature), *abstraction gradient* (how much framework must be learned before the first useful program). Most importantly, the framework stops "better" from being one number: an agent-invented framework could lower viscosity while raising the abstraction barrier, and the benchmark should report both.

### 7.2 API usability research: Brad Myers, Jeffrey Stylos, Steven Clarke and colleagues (2004–2016)

**Core claims.**
- Myers & Stylos (2016) argue that APIs are user interfaces for programmers, that usability and power are the two basic qualities of an API, and that HCI methods (think-aloud studies, heuristic evaluation, cognitive walkthroughs, A/B comparisons of designs) should be applied to API design. Improving usability tends to reduce errors and improve security, with occasional trade-offs **[secondary]**.
- Controlled experiments found surprises that contradict designers' intuitions. Ellis, Stylos & Myers (ICSE 2007) found programmers were significantly slower building objects through the *factory pattern* than with constructors. Stylos & Clarke (ICSE 2007) found programmers preferred and did better with "create-set-call" objects (default constructors plus setters) than with required constructor parameters **[both from memory; directions of effect well known, exact numbers not checked]**.
- Steven Clarke at Microsoft built API usability personas (for example "opportunistic," "pragmatic," "systematic" developers) and adapted the cognitive dimensions to API reviews **[from memory]**.

**Sources.** Myers, B. A., & Stylos, J. (2016). "Improving API Usability." *Communications of the ACM* 59(6): 62–69. DOI 10.1145/2896587. CMU Natural Programming project: https://www.cs.cmu.edu/~NatProg/apiusability.html. Ellis, Stylos & Myers (2007); Stylos & Clarke (2007). Clarke, S. (2004), "Measuring API Usability," *Dr. Dobb's Journal*.

**What this implies for agents.** (a) Designers' intuitions about usability are often wrong, and an agent's will be too, so usability has to be measured with *users*. (b) In 2026, the "user" of a framework is often another agent, which creates a cheap, repeatable stand-in for a usability study: run N fresh agents (and, where budget allows, humans) on standard tasks with the new framework versus the old, and measure success, time, errors and tokens. This "agent usability study" is probably the most practical core metric for the benchmark. Results should be checked against human studies where possible, since agent usability and human usability may differ.

### 7.3 Empirical comparisons of languages and frameworks

**Core findings.**
- **Prechelt (2000)**, "An Empirical Comparison of Seven Programming Languages" (*IEEE Computer* 33(10)): the same task (phone-number encoding) written by many programmers in C, C++, Java, Perl, Python, Rexx and Tcl. Scripting-language programs were roughly half as long and took about half as long to write, while variation *between programmers* was larger than variation between languages **[from memory; ratios approximate]**.
- **Prechelt, Plat_Forms (2007; CACM 2010)**: nine three-person professional teams (three each on Java, Perl and PHP) built the same web application in 30 hours. No platform won outright. Perl solutions were the most compact and Java the most extensive. PHP results were remarkably uniform across teams and did better on security than expected **[secondary]**. Prechelt named a winner per platform rather than an overall winner.
- **Static versus dynamic typing experiments** (for example Hanenberg, OOPSLA 2010, and follow-ups) gave mixed, task-dependent results, showing how hard it is to measure "better" for abstractions **[from memory; details not checked]**.

**Sources.** Prechelt (2000), *IEEE Computer*. Prechelt (2010), "Plat_Forms: Is There One Best Web Development Technology?" *CACM* 53(8), https://cacm.acm.org/research/plat-forms-is-there-one-best-web-development-technology/ [URL form unverified]. Tech report: https://ftp.inf.fu-berlin.de/reports/tr-b-07-10.pdf.

**What this implies for agents.** The human studies show two problems that an agent benchmark can partly solve. (a) **Differences between individuals swamp differences between tools.** With agents, the "programmer" can be held *fixed* (same model, same seed distribution) and only the framework varied. This is a large methodological advantage. (b) **Small samples.** Plat_Forms had nine teams. An agent benchmark can run hundreds of trials. The cost is ecological validity: agent results may not carry over to human developers.

### 7.4 A practical metric set for "better framework," drawn from the above

| Dimension | Metric | Source tradition |
|---|---|---|
| Size / compression | Lines or tokens across the task stream, for equal behaviour | Muratori; Prechelt; MDL / library learning |
| Changeability | Lines and files touched per change request; modules touched (Parnas) | Parnas; Lehman; Green & Petre (viscosity) |
| Correctness | Defects found by hidden tests; regressions per change | Brooks; empirical SE |
| Leakiness | Rate of escape-hatch / lower-layer access | Spolsky |
| Learnability | Success rate and tokens for a *fresh* agent (and humans) on onboarding tasks | Myers & Stylos; Gabriel (habitability); Rogers (complexity) |
| Hot-spot fit | Precision and recall of framework variation points against the true variation in the task family | Roberts & Johnson |
| Complecting | Concerns per module; coupling metrics | Hickey; Moseley & Marks |
| Adoption cost | Migration effort; number of ways of doing the same thing | McKinley; Lehman (familiarity) |
| Robustness to change | Performance after the requirements drift | Lehman; Metz |

Goodhart's law applies: any single metric will be gamed. Report a profile, not one score.

---

## A synthesized model of how frameworks are born

The model below combines the clusters above. Each step lists the theory it rests on, what a human does, and what an agent would need. Steps are *typical*, not universal. Kay (analogy), Moseley & Marks (first-principles diagnosis) and corporate frameworks built for internal scale (Conway) are real alternative routes, noted where they branch off.

**Step 0 — A substrate and a problem family.** There is a platform (a language, runtime, browser, GPU, LLM API) and a *family* of related problems people solve on it again and again. Platform shifts reset incumbents' advantages and open room for new frameworks (Christensen; the timing discussion in 6.6). *Agent requirement:* a task stream drawn from one family with hidden shared structure, not isolated tasks.

**Step 1 — Repeated concrete use by someone in a lead-user position.** The future inventor builds real applications that "pay for their own development" (Roberts & Johnson), faces needs before the market does, and has a stake in solving them (von Hippel). *Agent requirement:* a long horizon (dozens of tasks) and a reward tied to cumulative productivity, so that investing in tools can pay off.

**Step 2 — Misfits pile up; surprises are noticed.** Using the tool produces small failures of fit (Alexander): boilerplate, workarounds, leaks (Spolsky), effort that exceeds expectations (Schön's surprise). Most users put up with them. The inventor *notices them as a pattern*, through something like deliberate attention (Ericsson). Lehman's laws keep producing new misfits as requirements drift. *Agent requirement:* memory that lasts across tasks, plus an explicit friction log (expected versus actual effort, workarounds used). This is the step most current agents lack: without memory, misfits never add up.

**Step 3 — Duplication is tolerated, then compressed.** The inventor does not abstract on the first occurrence (YAGNI), winces at the second, and refactors at the third (Rule of Three). The abstraction is induced from concrete cases ("we develop abstractions by generalizing from concrete examples"), much like Muratori's compression of working code; Johnson & Foote and Foote call this an inductive process. *Agent requirement:* access to its own earlier solutions (a repository it keeps across tasks) and judgment about timing: neither too early (agents' usual bias) nor never (the memoryless failure).

**Step 4 — A theory forms.** Over time the inventor builds Naur's "theory": why the tool hurts, what the domain's real variation points are (hot spots), which decisions are likely to change (Parnas), what is essential and what is accidental complexity (Brooks). This theory is partly tacit (Polanyi). Often it crystallises into a *principle* or value (Victor; Hickey's "simple"). *Agent requirement:* a place to externalise the theory (design notes, a glossary, executable specifications: "knowledge as code") that later sessions can reload. Optionally, an explicit principle that stays stable across sessions.

**Step 4b — Alternative routes.** Sometimes the theory comes from *analogy* with another field (Kay), from *first-principles diagnosis* (Moseley & Marks), or from merging *two flawed tools* (Stroustrup). These routes need less time with one tool and more breadth, where agents may be comparatively strong. A benchmark should allow them and label which route was taken.

**Step 5 — A white-box framework is extracted inside the application.** The first framework is harvested from working code (DHH, Fowler), usually reused by inheritance or copy-and-modify (white-box), and is good only for the examples it came from (Foote & Opdyke's prototype and expansionary phases). Brooks says the first version will be thrown away, and often it is. *Agent requirement:* permission and budget to change the tool rather than only the application (a "sabbatical budget"), and freedom to throw away early versions cheaply while *keeping the lessons*.

**Step 6 — Consolidation to black-box.** With more uses, the inventor finds the hot spots, turns inheritance into composition, and makes parts pluggable (Roberts & Johnson; Foote & Opdyke's consolidation, "entropy reduction"). Wrong abstractions are spotted and taken apart (Metz). *Agent requirement:* rewards for refactoring that adds no features, and readiness to un-abstract when requirements diverge.

**Step 7 — Exposure to other users; leaks and Hyrum's Law.** Released to others, the framework meets conditions its author never saw. Leaks appear (Spolsky), users come to depend on accidental behaviour (Hyrum), and an unselfconscious, community-driven repair process takes over (Alexander; Gabriel's piecemeal growth). Habitability for newcomers becomes the test (Gabriel). *Agent requirement:* evaluation by *fresh* agents and humans who do not share the inventor's theory. This is where a framework's quality is really measured.

**Step 8 — Diffusion and competition.** Whether the framework spreads depends on relative advantage, compatibility, simplicity, trialability and observability (Rogers). It also depends on a showcase application, documentation, timing and network effects (Meyerovich & Rabkin), on implementation simplicity (Gabriel's worse is better), and on overcoming the conservative prior (McKinley). In 2026, training-data gravity adds a strong new force in the incumbent's favour. *Agent requirement:* none for invention itself. A benchmark should *not* treat adoption as a measure of invention quality, but may score the agent's "diffusion package" (documentation, migration guide, demo).

**Step 9 — The cycle repeats.** The successful framework becomes the incumbent. Lehman's laws apply to it: it must keep changing and it grows more complex. A new generation of lead users starts hitting its limits, and the process starts again from Step 1 (JSP → Struts → Spring; jQuery → Backbone → Angular → React).

### What this model implies for the article and the benchmark (summary)

1. **The hypothesis is mostly right about the main route, but not the only one.** The literature (Naur, Johnson/Foote/Roberts, Fowler, DHH, Alexander, von Hippel, Lehman) strongly supports the view that frameworks usually come from long, repeated, situated use. But at least three other routes exist (analogy, theoretical diagnosis, merging two flawed tools), and agents may be relatively good at them.
2. **The missing capability is less about intelligence than about *accumulation*.** Agents can abstract when asked (Kolb's conceptualisation stage). What they usually lack are Steps 2–4: misfits that build up across tasks, a theory that persists, and timing judgment that depends on remembering earlier occurrences.
3. **Agents have structural advantages too.** Prototypes cost almost nothing (Brooks), experiments are cheap and repeatable, and fresh agents make a cheap stand-in for usability studies.
4. **Agents face structural headwinds.** The pull of training data toward incumbents (agentic network effects, the Lindy effect), a bias toward "easy" over "simple" (Hickey), a tendency to abstract too early (against YAGNI and the Rule of Three), and difficulty with conceptual integrity across many sessions (Brooks).
5. **A benchmark design that follows directly from the literature.** A long task stream from one problem family with hidden variation points. A tool with known but undocumented misfits (novel, so the pain is not in training data). Persistent workspace and memory. An optional "sabbatical budget." Mid-stream requirement drift (Lehman) and an abstraction-breaking stage (Metz). Final evaluation by fresh agents and humans on held-out tasks, using the metric profile in 7.4. Controls: no memory; memory but no reflection; reflection with an explicit principle. Each framework labelled by route (friction, analogy, diagnosis, merging two tools).

---

## Sources

**Primary and classic texts**
- Alexander, C. (1964). *Notes on the Synthesis of Form.* Harvard University Press.
- Alexander, C., Ishikawa, S., & Silverstein, M. (1977). *A Pattern Language.* Oxford University Press. Alexander, C. (1979). *The Timeless Way of Building.*
- Beck, K. (1999). *Extreme Programming Explained.* Addison-Wesley.
- Beck, K., & Cunningham, W. (1987). "Using Pattern Languages for Object-Oriented Programs." OOPSLA '87 workshop.
- Brooks, F. P. (1975/1995). *The Mythical Man-Month.* Addison-Wesley. Brooks (1987). "No Silver Bullet." *IEEE Computer* 20(4).
- Christensen, C. M. (1997). *The Innovator's Dilemma.* HBS Press.
- Conway, M. E. (1968). "How Do Committees Invent?" *Datamation* 14(4).
- Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). *Psychological Review* 100(3): 363–406.
- Foote, B. (1988). "Domain Specific Frameworks Emerge as a System Evolves." https://www.laputan.org/frameworks/norm.html
- Foote, B., & Opdyke, W. (1995). "Lifecycle and Refactoring Patterns that Support Evolution and Reuse." https://www.laputan.org/lifecycle/Lifecycle.html
- Foote, B., & Yoder, J. (1997). "Big Ball of Mud." https://www.laputan.org/mud/
- Fowler, M. (1999/2018). *Refactoring.* Addison-Wesley.
- Fowler, M. HarvestedPlatform (2003): https://martinfowler.com/bliki/HarvestedPlatform.html ; FoundationPlatform: https://martinfowler.com/bliki/FoundationPlatform.html
- Gabriel, R. P. (1989/1991). "The Rise of 'Worse is Better'." https://www.dreamsongs.com/WorseIsBetter.html ; https://web.stanford.edu/class/cs240/readings/worse_is_better.pdf
- Gabriel, R. P. (1996). *Patterns of Software.* Oxford University Press.
- Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns.* Addison-Wesley.
- Green, T. R. G., & Petre, M. (1996). *Journal of Visual Languages and Computing* 7(2): 131–174.
- Heinemeier Hansson, D. (2006). "Rails 1.1: Loaded with 37s extractions." https://signalvnoise.com/archives2/rails_11_loaded_with_37s_extractions ; RailsConf 2013 summary: https://rubyevents.org/talks/patterns-of-basecamp-s-application-architecture
- Hickey, R. (2011). "Simple Made Easy." Strange Loop. Transcripts: https://github.com/matthiasn/talk-transcripts
- Hickey, R. (2020). "A History of Clojure." *PACMPL* 4(HOPL), Art. 71. https://doi.org/10.1145/3386321 ; https://clojure.org/about/history ; Rationale: https://clojure.org/rationale
- Fogus, M. (2011). "Rich Hickey Q&A." *Code Quarterly*. Transcription: https://gist.github.com/rduplain/c474a80d173e6ae78980b91bc92f43d1
- Johnson, R. E., & Foote, B. (1988). "Designing Reusable Classes." *JOOP* 1(2): 22–35. https://www.laputan.org/drc.html
- Kay, A. C. (1993). "The Early History of Smalltalk." HOPL-II.
- Kolb, D. A. (1984). *Experiential Learning.* Prentice Hall.
- Lehman, M. M. (1980). *Proceedings of the IEEE* 68(9). Lehman (1996): https://www.cs.kent.edu/~jmaletic/cs63902/Papers/Lehman96.pdf ; https://en.wikipedia.org/wiki/Lehman%27s_laws_of_software_evolution
- McKinley, D. (2015). "Choose Boring Technology." https://mcfunley.com/choose-boring-technology
- Metz, S. (2016). "The Wrong Abstraction." https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction
- Moseley, B., & Marks, P. (2006). "Out of the Tar Pit."
- Muratori, C. (2014). "Semantic Compression." https://caseymuratori.com/blog_0015 ; "Complexity and Granularity," https://caseymuratori.com/blog_0016
- Naur, P. (1985). "Programming as Theory Building." *Microprocessing and Microprogramming* 15(5). Text: https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1 ; PDF: https://ingenieria-de-software-i.github.io/assets/bibliografia/programming-as-theory-building.pdf
- Parnas, D. L. (1972). *CACM* 15(12): 1053–1058.
- Polanyi, M. (1966). *The Tacit Dimension.* https://en.wikipedia.org/wiki/Polanyi%27s_paradox ; https://infed.org/dir/michael-polanyi-and-tacit-knowledge/
- Autor, D. (2014). "Polanyi's Paradox and the Shape of Employment Growth." NBER.
- Roberts, D., & Johnson, R. (1997). "Evolving Frameworks: A Pattern Language for Developing Object-Oriented Frameworks." *PLoPD 3.* https://nzjohng.github.io/publications/papers/EFPL.pdf ; https://scispace.com/papers/evolving-frameworks-a-pattern-language-for-developing-object-u9rpgxh4tz
- Rogers, E. M. (1962/2003). *Diffusion of Innovations.* Free Press.
- Schön, D. A. (1983). *The Reflective Practitioner.* Basic Books. Interview (1996): https://hci.stanford.edu/publications/bds/9-schon.html
- Spolsky, J. (2002). "The Law of Leaky Abstractions." https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/
- Steele, G. L. (1998). "Growing a Language." https://ranger.uta.edu/~weems/steele.pdf
- Stroustrup, B. (1994). *The Design and Evolution of C++.* Addison-Wesley.
- Taleb, N. N. (2012). *Antifragile.* Random House.
- Victor, B. (2012). "Inventing on Principle." CUSP.
- von Hippel, E. (1986). *Management Science* 32(7): 791–805. (2005) *Democratizing Innovation.* MIT Press. https://web.mit.edu/evhippel/www-old/papers/evh-01.htm
- Wright, H. Hyrum's Law. https://www.hyrumslaw.com/ (archive: https://www.gwern.net/docs/www/www.hyrumslaw.com/80a99df5dd87f0da9cb8ceb14399cc94504468b5.html). Winters, Manshreck & Wright (2020), *Software Engineering at Google.*

**Empirical studies**
- Ellis, B., Stylos, J., & Myers, B. (2007). "The Factory Pattern in API Design: A Usability Evaluation." ICSE.
- Larios Vargas, E., Aniche, M., Treude, C., Bruntink, M., & Gousios, G. (2020). "Selecting third-party libraries: the practitioners' perspective." ESEC/FSE. https://arxiv.org/abs/2005.12574
- Meyerovich, L. A., & Rabkin, A. S. (2013). "Empirical analysis of programming language adoption." OOPSLA. https://lmeyerov.github.io/projects/socioplt/papers/oopsla2013.pdf
- Myers, B. A., & Stylos, J. (2016). "Improving API Usability." *CACM* 59(6): 62–69. https://www.cs.cmu.edu/~NatProg/apiusability.html
- Prechelt, L. (2000). "An Empirical Comparison of Seven Programming Languages." *IEEE Computer* 33(10).
- Prechelt, L. (2007/2010). Plat_Forms. https://ftp.inf.fu-berlin.de/reports/tr-b-07-10.pdf ; https://plat-forms.org
- Stylos, J., & Clarke, S. (2007). "Usability Implications of Requiring Parameters in Objects' Constructors." ICSE.

**Secondary and recent (2025–2026)**
- Barn, B. S., & Clark, T. (2011). https://www.scitepress.org/Papers/2011/36107/36107.pdf
- Goedecke, S. "Programming with AI agents as theory building." https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building
- Carsten J. (17 Dec 2025). "Programming as Theory Building (and What 2026 Might Demand)." https://carsten-j.github.io/2025/12/17/programming-as-theory-building.html
- Monperrus, M. (Oct 2026). "Knowledge as Code." arXiv 2610.27693. https://arxiv.org/pdf/2610.27693
- "A Design Theory for AI-Assisted Software Development Derived from Christopher Alexander's Theory of Form" (1 Oct 2026). arXiv 2610.01372. https://arxiv.org/pdf/2610.01372
- "Notes on 'Notes on the Synthesis of Form'." arXiv 2302.12087. https://arxiv.org/pdf/2302.12087
- "PRAXIS: Graph-Grounded Tacit Knowledge for Domain Coding Agent" (Aug 2026). arXiv 2608.19784 [not read].
- "A Literate Programming Environment for Human and Machine Agents" (Aug 2026). arXiv 2608.24644 [not read].
- Glyph (2024). "Against Innovation Tokens." https://blog.glyph.im/2024/07/against-innovation-tokens.html
- Rule of three overview: https://en.wikipedia.org/wiki/Rule_of_three_(computer_programming)
