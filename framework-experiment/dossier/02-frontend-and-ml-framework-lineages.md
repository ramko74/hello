# 02: Lineages and origin stories of front-end and data/ML frameworks

*Researched 2026-12-12. Web search was rationed (about 40 queries) and WebFetch could not reach any of the primary sites (reactjs.org, blog.jquery.com and others failed DNS in this sandbox). Claims checked against search results are given with a source. Claims from training knowledge (cutoff June 2026) that I could not re-check are marked **[unverified]**. Quotation marks are only used for wording that appeared in a search result or that I am confident is the creator's exact published wording; I flag the second kind where it matters. Paraphrases have no quotation marks.*

---

## 1. Summary of patterns

Origin stories in front-end and data/ML tooling fall into three types, and the author's "lived experience" hypothesis fits only the first one well. **(a) Extraction after long friction.** Backbone was pulled out of DocumentCloud. AngularJS was proven on Google Feedback. pandas began as a skunkworks project at AQR. Tailwind came out of Adam Wathan's side projects. Knockout's creator was, by his own account, tired of reinventing MVC-type frameworks in every JavaScript project. Ryan Carniato spent years maintaining a Knockout app before Solid. Carson Gross had shipped years of jQuery and Rails code before intercooler. In each case the creator spent somewhere between one and ten years with the prior tool, and the first version was small, opinionated and shaped by one product's needs. **(b) A platform shift.** The browser-as-application-platform after Ajax (2005) produced Prototype, Dojo and jQuery. Mobile CPUs and bundle-size anxiety pushed Svelte, Preact and later Qwik. GPUs and deep learning produced Theano, Torch, TensorFlow, Keras and PyTorch. LLMs produced LangChain, LlamaIndex, DSPy and the agent SDKs. In these cases the "pain" was less a slow build-up than a sudden gap: a new capability had no tooling, and the first person to factor out the common glue won attention, often within weeks. LangChain went from first commit (October 2022) to a $10M seed round (April 2023) in about six months. **(c) One person's conceptual move,** usually borrowed from another field. Jordan Walke took the idea of re-rendering everything from Facebook's server-side XHP and functional programming. Rich Harris treated a framework as a compiler. Dan Abramov wrote state updates as reducers so that time travel came for free. Evan You stripped AngularJS down to data binding. JAX combined Autograd's tracing with the XLA compiler. Omar Khattab treated prompts as parameters to be optimised. These insights still came from people steeped in the old tool, but the decisive step was a reframing, not an accumulation of fixes.

Across all three types, the *successor* almost always arrived when the previous framework's central abstraction stopped fitting a scale, either of the app or of the team. AngularJS's dirty-checking broke down on large pages. Facebook's MVC code produced the "ghost" unread-count bug. React's class components plus mixins, higher-order components and render props led to "wrapper hell." TensorFlow 1.x's static graphs were miserable to debug. LangChain's chains proved rigid once teams needed agent loops. Two meta-patterns matter for a benchmark. First, **backlash cycles are themselves a source of frameworks**: "JavaScript fatigue" (2015–16) fed Vue's and Svelte's simplicity pitch. The SPA-overreach backlash fed htmx, Astro and the "use the platform" movement. The 2023–24 LangChain backlash fed "just write the loop", DSPy and thin SDKs. Second, the LLM cycle compressed the whole lineage, which in JavaScript took a decade (jQuery 2006 to React 2013 to Hooks 2018), into about three years. Users built up real lived experience within 6–12 months, and when they hit limits they tended to *drop* frameworks rather than build new ones. Meanwhile model improvements kept dissolving the problems the abstractions were built for: prompt-chaining was eroded by function calling, retrieval glue by long context, and planning scaffolds by reasoning models. That gives an agent-era twist. When the underlying platform changes every few months, lived experience goes stale quickly, and the advantage shifts toward whoever can re-derive the right thin abstraction fastest.

---

## 2. Origin-story entries

### 2A. Front-end lineage

#### Prototype (2005) and Dojo (2004–05): the pre-jQuery generation
- **Creators:** Prototype, Sam Stephenson, inside the Ruby on Rails orbit (37signals); Dojo, Alex Russell, Dylan Schiemann and others **[unverified detail]**.
- **Prior tool and pain:** Raw DOM APIs, which differed between Internet Explorer 6 and the Mozilla/Safari browsers. After Jesse James Garrett named "Ajax" in February 2005, there was a sudden push to build Gmail- and Google Maps-style apps by hand. Prototype grew out of Rails' JavaScript helpers. It extended built-in prototypes (`Array.prototype`, `Element`) to make JavaScript feel more like Ruby. Dojo aimed at a full toolkit with widgets, a module loader and i18n.
- **Extracted vs designed:** Prototype was extracted from Rails' Ajax helpers. Dojo was designed as a comprehensive toolkit by a consortium.
- **What limited them:** Prototype's prototype-extension approach collided with other code and with future standards. A medium.com history of jQuery says Prototype "was largely focused on the language rather than the language in the browser" ([Pamela Gutierrez, "jQuery Saves the Day"](https://medium.com/@gtrz.pamela/jquery-saves-the-day-a-history-fb711f8779a9)), which is a secondary characterisation. Dojo was seen as heavy.
- **Replaced by:** jQuery, for most everyday DOM work.

#### jQuery (January 2006)
- **Creator:** John Resig, then a student at the Rochester Institute of Technology **[RIT detail unverified]**.
- **Launch:** Announced at BarCamp NYC on 14 January 2006 ([jQuery blog, "Ten Years of jQuery and Beyond"](https://blog.jquery.com/2016/01/14/ten-years-of-jquery-and-beyond/); [Resig, "barcampnyc wrap up"](https://ejohn.org/blog/barcampnyc-wrap-up)).
- **Prior tools and time lived with them:** Roughly a year or two of hand-writing cross-browser JavaScript, plus Prototype. Resig's selector idea drew on Ben Nolan's Behaviour.js and Dean Edwards' cssQuery: CSS selectors as the way to find elements **[unverified; from training knowledge]**.
- **Pain:** Writing the same code over and over for IE versus standards browsers (event models, `XMLHttpRequest` creation, DOM traversal), and verbose element lookup. jQuery's tagline, "write less, do more," states the pain directly. I found no direct Resig quote on browser inconsistencies in search results, so the specific wording of his motive is **[unverified]**.
- **Extracted vs designed:** A personal library grown from his own scripting needs, then released. It was not extracted from a company product.
- **Key idea:** `$(selector)` returns a wrapped set. Chainable methods apply to every matched element, browser differences are hidden internally, and native prototypes are left alone. That last point mattered: jQuery coexisted with other code where Prototype did not.
- **How it spread:** Plugins, an approachable API, and adoption by Microsoft and Nokia in 2008 **[unverified]**. At its peak it ran on the large majority of the top websites.
- **What limited it:** jQuery handled *DOM manipulation*, not *application state*. As single-page apps grew, codebases became "jQuery spaghetti," where state lived in the DOM and in scattered event handlers. Browsers later standardised most of what jQuery papered over (`querySelectorAll`, `fetch`, `classList`), which removed its main reason to exist. InfoQ ran a "jQuery 20 years" piece in September 2026 ([InfoQ](https://infoq.com/news/2026/09/jquery-20-years)); I could not read its content.
- **Successors:** Backbone, Knockout and AngularJS for structure. The standards themselves for DOM convenience.

#### Backbone.js (October 2010)
- **Creator:** Jeremy Ashkenas, who also created CoffeeScript (2009) and Underscore.js (2009), at DocumentCloud, a Knight Foundation-funded project for journalists to upload, annotate and publish source documents **[Knight funding detail unverified]**.
- **Prior tool and lived experience:** Roughly a year of building the DocumentCloud workspace, a rich Rails-plus-JavaScript document viewer and annotator, in jQuery.
- **Extracted:** Yes, and documented. Backbone "was originally extracted from" DocumentCloud's Rails application (GitHub topic summary). DocumentCloud's open-source page listed Backbone as used heavily in the DocumentCloud workspace ([DocumentCloud open source page, archived 2013](https://webarchive.library.unt.edu/web/20130103063026mp_/http://www.documentcloud.org/opensource)). Underscore had been extracted from the same codebase earlier. First release: 13 October 2010; source header "(c) 2010 Jeremy Ashkenas, DocumentCloud Inc." ([Backbone 0.1.1 annotated source](https://cdn.jsdelivr.net/gh/jashkenas/backbone@0.1.1/docs/backbone.html)).
- **Pain:** Application data was tied up in the DOM. There was no model layer and no way to sync with a RESTful Rails backend without ad hoc code.
- **Key idea:** A minimal set of primitives: Models with change events, Collections, Views and a Router, all synced to REST. It was deliberately unopinionated about rendering. The homepage described it as giving "structure to web applications" (from training knowledge of the docs tagline).
- **What limited it:** Developers wired view rendering by hand, and nested views leaked memory ("zombie views"). Its minimalism pushed real architecture into userland, which spawned Marionette, Chaplin and Thorax. Two-way data binding in Knockout and Angular felt more productive.
- **Successor:** AngularJS and Ember for "batteries included," then React.

#### Knockout.js (July 2010)
- **Creator:** Steve Sanderson, a .NET developer who later became an ASP.NET program manager at Microsoft. Initial release 5 July 2010 ([Wikipedia](https://en.wikipedia.com/wiki/KnockoutJS)).
- **Prior experience and pain:** An InfoQ speaker bio says he started Knockout in 2010 when he got tired of reinventing MVC-type frameworks in each JavaScript project ([InfoQ presentation page](https://www.infoq.com/presentations/Knockoutjs)). The design ported the Model-View-ViewModel pattern from WPF and Silverlight, which Microsoft developers already knew, to the browser ([Scott Logic, "KnockoutJS vs Silverlight"](https://blog.scottlogic.com/2012/08/01/knockoutjs-vs-silverlight.html)).
- **Extracted vs designed:** Built from patterns he had repeated across client projects, plus a deliberate import of a desktop-UI paradigm. This is a cross-platform transfer of lived experience.
- **Key idea:** Observables and computed observables with automatic dependency tracking, plus declarative `data-bind` attributes. This was **fine-grained reactivity** in 2010, the same core that Solid, Preact Signals, Angular Signals and Svelte 5 runes revived in 2020–24.
- **What limited it:** No routing or app structure, performance limits with large observable arrays, and being outshone by Angular's Google-backed full framework. Its ideas came back a decade later through Ryan Carniato (see Solid below).

#### AngularJS (2009–2010; 1.0 in June 2012)
- **Creators:** Miško Hevery and Adam Abrons. The project began in 2009 at Brat Tech LLC as "GetAngular," a JSON-storage-backed tool that would let web designers build apps from HTML alone ([wiki2/Wikipedia mirror](https://en.wiki2.org/wiki/AngularJS)).
- **The Google Feedback story:** At Google, Hevery's team of three had spent about six months and roughly 17,000 lines of code on Google Feedback. They were unhappy with their pace and with how hard the code was to test. Hevery bet his manager, Brad Green, that he could rewrite it with his side-project framework in two weeks. It took about three weeks, and the code went from about 17,000 lines to about 1,500. In a Google talk transcript Hevery says: "1,500 lines of code later, we actually have rewritten the whole application." ([Packt, "How AngularJS was born"](https://www.packtpub.com/en-RO/product/angularjs-web-application-development-blueprints-9781783285617/chapter/preface-pref/section/how-angularjs-was-born-preflvl1sec03); [VoiceTube transcript](https://voicetube.com/videos/5693)). Sources differ on two weeks versus three; the figures come from Hevery's own retellings. Brad Green's account: the team saw that the framework "seemed like it could be a thing unto itself" and spun it off ([Adventures in Angular #001](https://topenddevs.com/podcasts/adventures-in-angular/episodes/001-aia-the-birth-of-angular)).
- **Prior experience:** Hevery was a Google "testability" advocate with years of Java and enterprise experience. Dependency injection and testability, both Java-world ideas, were built into AngularJS's core. This is lived experience carried over from another ecosystem.
- **Extracted vs designed:** Designed as a side project, then proved and hardened by rewriting a real Google product. It is a hybrid case.
- **Key idea:** Declarative HTML templates extended with directives, two-way data binding via dirty-checking (the `$digest` loop), and DI.
- **What limited it:** Dirty-checking cost grows with the number of watchers, and large pages slowed down. Scopes, `$apply` and the digest cycle confused developers. Directives were hard to learn ("transclusion"). It was designed before ES6 modules and before mobile performance mattered.
- **Successor:** Angular 2 (a full rewrite, see below), plus React and Vue for many former users.

#### Ember.js (December 2011)
- **Creators:** Yehuda Katz (member of the jQuery and Rails core teams, author of Handlebars) and Tom Dale (who had worked on SproutCore at Apple). Katz recruited Dale after meeting to discuss SproutCore APIs: "I quickly realized that Tom had very good API design chops" ([Katz, "We're the Together Framework" (2020)](https://yehudakatz.com/2020/03/09/the-together-framework/)).
- **Prior tool:** SproutCore 1.x, the desktop-style framework behind MobileMe and iCloud web apps. Ember started as "SproutCore 2.0," was briefly renamed Amber.js, and became Ember.js in December 2011 because the SproutCore name caused confusion ([Katz, "Amber.js (formerly SproutCore 2.0) is now Ember.js"](https://yehudakatz.com/2011/12/12/amber-js-formerly-sproutcore-2-0-is-now-ember-js); [Heroku, "History of Ember.js"](https://www.heroku.com/blog/history-of-emberjs/)).
- **Lived experience:** Several years on SproutCore plus Rails. The pain was that SproutCore's widget-heavy, desktop-imitating approach did not suit web-native HTML and CSS work.
- **Key idea:** Rails-style convention over configuration for client-side apps: router-centric URLs, Handlebars templates, computed properties, and later Ember CLI and Ember Data. The Rails influence is my characterisation **[unverified as a sourced claim]**. The project was explicitly community-governed, with an RFC process.
- **What limited it:** A steep learning curve and its own object model. React drew the momentum away. Ember responded with Glimmer (2015–17) and "Octane" (2019), taking in ideas from its rivals.

#### React (built 2011–12, open-sourced May 2013)
- **Creator:** Jordan Walke, a product engineer on Facebook's Ads team.
- **Prior tools and lived experience:** Facebook's internal client framework BoltJS (an MVC/Backbone-like library) and the server-side PHP extension XHP. XHP let PHP code compose UI from components and simply re-render on each request. Walke wanted that "just re-render" model on the client. He built a prototype called FaxJS, which is still public as `jordwalke/FaxJs`, and "imported his library into Facebook's codebase in March of 2012 and renamed it 'FBolt'"; the name later became React (official React blog, ["Our First 50,000 Stars" (2016)](https://legacy.reactjs.org/blog/2016/09/28/our-first-50000-stars.html), via search summary). One secondary source says Walke "came from the ads team" and had ideas for changing Bolt ([Increment, "The rise of React"](https://increment.com/frontend/the-rise-of-react/)). The Ads Manager UI was complex and constantly changing, and cascading updates in an MVC/two-way-binding style produced consistency bugs. I could not verify a direct Walke quote on this pain, and he was not interviewed for Honeypot's 2023 documentary ([Reactiflux, "Behind the React Documentary"](https://reactiflux.js.org/transcripts/behind-react-documentary)). Walke's later creation of Reason (an OCaml syntax) shows the functional-programming roots **[connection is my inference]**.
- **Extracted vs designed:** A one-person conceptual prototype, then proved on Facebook Ads and later in the News Feed. Instagram's web app (Instagram was acquired in April 2012) pushed the team to separate React from Facebook's stack, which led to open-sourcing. Pete Hunt, then on Instagram, is generally credited with pushing for this **[unverified detail]**.
- **Key idea:** UI as a pure function of state. On every change, re-render a virtual DOM and diff it against the real DOM ("reconciliation"). Use one-way data flow, and write components in JavaScript with JSX rather than in templates.
- **Reception:** Hostile at first. It debuted at JSConf US in May 2013, and one deck notes the audience was "shocked by some of its design principles" ([Slideshare deck](https://de.slideshare.net/slideshow/meteor-react/46366632)). JSX mixing HTML into JavaScript was seen as breaking separation of concerns. Pete Hunt's talk "React: Rethinking Best Practices" (JSConf EU, September 2013; also given at JSConf Asia) turned the reception around. It argued that templates separate *technologies*, not *concerns*, and that a component is a cohesive unit ([Class Central talk listing](https://classcentral.com/classroom/youtube-pete-hunt-react-rethinking-best-practices-jsconf-eu-234698/65151da998dd7); [React Podcast #96, "Pete Hunt on seven years of reconsidering best practices"](https://dev.to/reactpodcast/96-pete-hunt-on-seven-years-of-reconsidering-best-practices)). The "give it five minutes" framing is associated with Hunt's pitch.
- **What limited it:** React was a view library only, with no state architecture. Class components needed mixins (deprecated), then higher-order components and render props, which caused deep nesting ("wrapper hell"). Client-side rendering hurt first load and SEO. Bundle sizes kept growing.
- **Successors and absorbers:** Flux and Redux for state. Hooks (2018) for logic reuse. Next.js for server rendering. React Server Components (2020–23). Solid, Svelte and Qwik as rivals reacting to the virtual DOM's overhead.

#### Flux (May 2014)
- **Creators:** Jing Chen and Bill Fisher, Facebook, presented at F8 2014 **[Fisher co-presenter detail unverified]**.
- **Pain:** The Facebook chat "ghost" unread-message-count bug. The count badge would reappear after users had read the messages, because many models and views updated each other in cascading two-way flows. InfoQ reported Facebook's conclusion that MVC "does not scale" ([InfoQ, "Facebook: MVC Does Not Scale, Use Flux Instead" (May 2014)](https://www.infoq.com/news/2014/05/facebook-mvc-flux)). Chen responded to the coverage and clarified the framing; InfoQ updated the article. A Stack Overflow question confirms she gave the ghost-count example in the talk ([SO archive](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/27586370/understanding-what-flux-facebook-is-trying-to-solve)).
- **Lived experience:** Years of a recurring production bug in one of the world's largest web apps. This is the purest "lived pain" story in the front-end lineage.
- **Key idea:** Unidirectional data flow: actions go to a dispatcher, then to stores, then to views.
- **Extracted vs designed:** A pattern extracted from internal practice. Facebook published a reference dispatcher, not a framework.
- **What limited it:** Boilerplate, and the fact that it was a pattern rather than a library. 2015 saw the "Flux wars," with dozens of implementations (Fluxxor, Reflux, Alt, Marty, Fluxible and others) **[list from training knowledge]**.
- **Successor:** Redux won.

#### Redux (June–July 2015)
- **Creators:** Dan Abramov and Andrew Clark ([Wikipedia](https://en.wikipedia.org/wiki/Redux_(software))).
- **Origin:** A conference talk proposed before the technology existed. Abramov told SurviveJS that when React Europe was announced he proposed a talk on "hot reloading and time travel" but had no idea how to implement time travel ([SurviveJS, "Redux – Reinventing Flux"](https://survivejs.com/blog/redux-interview/)). He began the first Redux implementation while preparing the talk, "Live React: Hot Reloading with Time Travel" (React Europe, July 2015). The early README describes the aim as a library with "a minimal API but completely predictable behavior," so that logging, hot reloading and time travel come for free ([Redux "Prior Art" docs](https://redux.js.org/introduction/priorart); [Redux 3.1 README](https://unpkg.com/redux@3.1.0/README.md)). He had not set out to write a Flux framework.
- **Prior lived experience:** Roughly a year of building React Hot Loader (2014–15) and using Flux. The friction was that Flux stores held state in ways that hot reloading could not preserve.
- **Key idea:** A single immutable state tree, with state changes written as pure reducers `(state, action) => state`. This was borrowed from the Elm architecture, which the "Prior Art" page credits. If state changes are pure functions, replaying and rewinding are trivial.
- **Spread:** The demo (live-editing code while time-travelling through app state) was the marketing. Redux became the default for React apps from 2016 to 2019.
- **What limited it:** Boilerplate (action types, action creators, connect), and overuse for state that was really server cache. Abramov himself wrote "You Might Not Need Redux" (2016) **[title from training knowledge]**.
- **Successors:** Redux Toolkit (2019), React Context plus Hooks, server-state libraries such as React Query/TanStack Query, and Zustand.

#### Vue.js (development 2013, released February 2014)
- **Creator:** Evan You, then at Google Creative Lab, where he used AngularJS for rapid prototypes.
- **Pain, in his words:** He asked what would happen if he could "extract the part that I really liked about Angular and build something really lightweight without all the extra concepts involved" ([Between the Wires interview, republished on freeCodeCamp](https://www.freecodecamp.org/news/between-the-wires-an-interview-with-vue-js-creator-evan-you-e383cbf57cc4/)). This refers to AngularJS 1.x.
- **Lived experience:** About one to two years of AngularJS on prototypes at Google **[duration estimate]**.
- **Extracted vs designed:** Designed as a personal side project by subtraction from AngularJS (keep declarative binding, drop DI, scopes and the digest cycle). Its first big user was the Laravel community: Taylor Otwell endorsed it in 2015 **[unverified detail]**.
- **Key idea:** Reactive data binding with an approachable API, single-file components, and incremental adoption ("progressive framework").
- **Later limits and changes:** Vue 2 (2016) adopted a virtual DOM. Vue 3 (2020) introduced the Composition API, which was heavily influenced by React Hooks and drew a community backlash in 2019 over fears the Options API would be removed **[from training knowledge]**. Vapor Mode (a no-virtual-DOM compile mode) responded to Solid and Svelte.

#### Angular 2 (announced October 2014, released September 2016)
- **Pain:** AngularJS's own architectural limits (performance, mobile, ES6/TypeScript, components). The team wanted tools "not constrained by maintaining backwards compatibility with existing APIs."
- **Reception:** At ng-europe in October 2014, the team presented Angular 2 with no migration path, built around a new language, AtScript. Igor Minar said that once 2.0 was ready, "then we'll figure out what's the best way to migrate" ([Igor Minar quotes gist](https://gist.github.com/teropa/c104e30d8523ffdfaff7); [InfoQ, "Angular 2 concerns addressed" (March 2015)](https://www.infoq.com/news/2015/03/angular-2-concerns-addressed); [Michael Bromley, "My Thoughts on ngEurope 2014"](https://www.michaelbromley.co.uk/blog/my-thoughts-on-ngeurope-2014-and-angularjs-2.0/)). Google later invested in ngUpgrade and ngForward. AtScript was dropped in favour of TypeScript (March 2015, in partnership with Microsoft) **[from training knowledge]**.
- **Significance:** This is a "second system" designed up front by the original team after about five years of lived experience with v1. It succeeded in enterprises, but the break pushed many AngularJS users to React and Vue. Angular later absorbed signals (v16, 2023) from the Solid lineage **[from training knowledge]**.

#### JavaScript fatigue (2015–16)
- Eric Clemmons' Medium post "Javascript Fatigue" (27 December 2015) named the feeling. Its key line, which I am confident is the original wording: by choosing React "you've unwittingly opted into a confusing nest of build tools, boilerplate, linters, & time-sinks to deal with before you ever get to create anything" ([Clemmons, Medium](https://medium.com/%40ericclemmons/javascript-fatigue-48d4011b6fc4); quoted in [DEV, "Do not let JavaScript fatigue become a buzzword"](https://dev.to/ben/do-not-let-javascript-fatigue-become-a-buzzword)). Jose Aguinaga's satire "How it feels to learn JavaScript in 2016" (October 2016) followed. Responses ranged from "JavaScript fatigue fatigue" (freeCodeCamp) to Eric Elliott's "Why I'm thankful for JS fatigue" ([freeCodeCamp](https://www.freecodecamp.org/news/javascript-fatigue-fatigue-66ffb619f6ce/); [Medium/JavaScript Scene](https://medium.com/javascript-scene/why-im-thankful-for-js-fatigue-i-know-you-re-sick-of-those-words-but-this-is-different-296fae0c888f)).
- **Frameworks it produced or helped:** create-react-app (July 2016), Vue's "no build step needed" pitch, Svelte's "less code" pitch, and later Vite (2020). Fatigue is pain caused by *too many frameworks*. The response was itself a framework: zero-config toolchains.

#### Svelte (November 2016)
- **Creator:** Rich Harris, a graphics editor and journalist-developer at The Guardian (later The New York Times, and from 2021 Vercel).
- **Prior tool and lived experience:** His own Ractive.js (2012–13), built for interactive news graphics at the Guardian. That was about four years of building a template-driven reactive library under newsroom constraints: deadline-driven, embedded in third-party pages, read on low-end phones **[Ractive dates from training knowledge]**.
- **Pain and insight, in his words:** The launch post is titled "Frameworks without the framework: why didn't we think of this sooner?" and opens: "You can't write serious applications in vanilla JavaScript without hitting a complexity wall. But a compiler can do it for you." ([Svelte blog](https://svelte.dev/blog/frameworks-without-the-framework)). Coverage quotes him: "What if the framework didn't actually run in the browser?" and "Existing frameworks tend to be large enough that your application becomes slow to start up on mobile phones, especially on Android" ([Vice, "Meet Svelte, the anti-framework JavaScript framework"](https://www.vice.com/en/article/meet-svelte-the-anti-framework-javascript-framework)).
- **Platform-shift element:** Mobile CPUs and network budgets made runtime framework weight a real cost.
- **Key idea:** The framework is a compiler. Components compile to imperative DOM updates with no virtual DOM. Svelte 3 ("Rethinking reactivity," April 2019) made assignments reactive.
- **What limited it:** Compiler-inferred reactivity (`let` plus `$:`) broke down at scale and across files. Svelte 5 (October 2024) adopted explicit "runes," which are signals, converging on Solid's model **[from training knowledge]**.

#### React Hooks (announced 25 October 2018, shipped in React 16.8, February 2019)
- **Team:** Sophie Alpert, Dan Abramov and Ryan Florence presented at React Conf 2018. Sebastian Markbåge was the principal designer **[roles from training knowledge]**.
- **Pain, from the official docs:** Stateful logic was hard to reuse between components. Patterns like render props and higher-order components led to "wrapper hell," in which an app in DevTools is "surrounded by layers of providers, consumers, higher-order components, render props, and other abstractions." Complex components became hard to understand, and "classes confuse both people and machines" ([React docs, "Introducing Hooks"](https://16.reactjs.org/docs/hooks-intro.html)). An older version said classes were the biggest barrier to learning React. On the "machines" side, classes minify poorly and block optimisations like hot reloading and ahead-of-time compilation. Abramov later wrote that "perhaps we didn't emphasize custom Hooks enough in the 'motivation' docs" ([overreacted, "Why Do Hooks Rely on Call Order?"](https://overreacted.io/why-do-hooks-rely-on-call-order/)).
- **Lived experience:** Five years of React at Facebook scale (2013–18), across about 50,000 components internally **[number unverified]**. Mixins, then HOCs, then render props: the team watched each workaround fail. This is the clearest "framework fixes its own accumulated pain" case.
- **Key idea:** Stateful logic as composable functions (`useState`, `useEffect`, custom hooks), relying on call order. The design draws on algebraic effects **[from training knowledge]**.
- **What limited it:** Stale closures, dependency arrays and `useEffect` misuse. These led to the React Compiler (auto-memoisation, 1.0 in late 2025 **[unverified]**) and fed the appeal of signals.

#### Next.js (October 2016)
- **Creator:** Guillermo Rauch (Socket.IO, Mongoose), at ZEIT, later Vercel. Initial release 25 October 2016 ([Wikipedia](https://www.wikipedia.org/wiki/NextJS)).
- **Prior thinking:** Rauch's essay "7 Principles of Rich Web Applications" (4 November 2014, from a BrazilJS talk in August 2014). Its first principle is that server-rendered pages are not optional ([bram.us summary](https://www.bram.us/2014/11/13/7-principles-of-rich-web-applications/); [principles.design](https://principles.design/examples/7-principles-of-rich-web-applications)). He has said Next.js "actually started being a fully SSR-focused framework" ([Software Engineering Daily SED1016 transcript](https://softwareengineeringdaily.com/wp-content/uploads/2020/03/SED1016-nextjs-Guillermo-Rauch.pdf)).
- **Pain:** React SPAs had blank first loads, poor SEO and complex webpack/router/SSR wiring. In effect this was the JavaScript-fatigue problem applied to SSR. The popular story that the PHP-style "file is a page" model inspired Next.js is **[unverified]**.
- **Extracted vs designed:** Designed as a product-adjacent framework by a company whose hosting business benefits from it, a different incentive from an extracted library.
- **Later:** Absorbed React Server Components through the App Router (2023).

#### React Server Components (RFC December 2020; stable through Next.js App Router 2023)
- **Authors of the announcement:** Dan Abramov, Lauren Tan, Joseph Savona and Sebastian Markbåge, "Introducing Zero-Bundle-Size React Server Components," 21 December 2020 ([react.dev blog](https://uk.react.dev/blog/2020/12/21/data-fetching-with-react-server-components); [RFC 0188](https://github.com/josephsavona/rfcs/blob/server-components/text/0188-server-components.md)).
- **Pain:** Bundle sizes kept growing, and client-server round-trips caused data-fetching waterfalls. The RFC describes components that run only on the server and have "zero impact on bundle-size," with access to databases and file systems.
- **Note:** This is lived experience at Facebook scale (the 2019–20 facebook.com rewrite) **[connection from training knowledge]**. Its reception was the reverse of fatigue: many developers felt RSC re-invented PHP, and the complexity drove interest in htmx and Astro.

#### SolidJS (first commit about 2016; 1.0 June 2021)
- **Creator:** Ryan Carniato.
- **Lived experience:** About a decade at one company maintaining long-lived apps, including "a really old knockout JS app" (Syntax.fm Supper Club #577). He was "very enamored with Knockout.js. It had its flaws." He liked Knockout's developer experience and control but saw the flaws that React's early press highlighted. "So I looked at how we could fix it." He committed to a private BitBucket repository called "framework," which was Solid's first home ([Carniato, "A Decade of SolidJS"](https://dev.to/ryansolid/a-decade-of-solidjs-32f4); [Syntax.fm transcript](https://syntax.fm/show/577/supper-club-solid-js-with-ryan-carniato/transcript)). He later joined eBay's Marko team, then Netlify **[career details unverified]**.
- **Extracted vs designed:** Designed over years as a side project. It was validated publicly by topping the js-framework-benchmark, which became Solid's main marketing tool **[from training knowledge]**.
- **Key idea:** JSX syntax with no virtual DOM and fine-grained signals. Components run once, and reactive primitives update exact DOM nodes. In practice, Knockout's model compiled ahead of time.
- **Spread:** Indirect. Signals were adopted by Preact (2022), Angular (2023), Svelte 5 (2024) and Vue Vapor, and a TC39 Signals proposal followed (2024) **[from training knowledge]**. Solid's ideas spread further than Solid did.

#### htmx (intercooler.js 2013; htmx 1.0 November 2020)
- **Creator:** Carson Gross, a long-time web developer who also teaches at Montana State University **[affiliation from training knowledge]**.
- **Origin in his words:** He "created the library that would become intercooler.js in 2012 and released it in 2013, based on a mashup of $.load(), pjax & angular attributes." He later "rewrote intercooler.js w/o the jQuery dependency and rename[d] it to htmx in 2020" ([Gross, Hacker News comment](https://news.ycombinator.com/item?id=40418885)). On Syntax he called htmx "sort of intercooler 2.0" ([Syntax #734 transcript](https://syntax.fm/show/734/htmx-web-apps-with-carson-gross/transcript)).
- **Pain:** The single-page-app consensus forced JSON APIs plus heavy client state onto apps that were really documents with some interactivity. His reaction was to extend HTML itself (any element can make any HTTP request and swap in returned HTML), in line with Roy Fielding's REST and HATEOAS.
- **Lived experience:** About a decade of jQuery/Rails work before intercooler, then seven more years before the htmx rename. htmx's breakout came in 2023, about ten years after intercooler, along with the book *Hypermedia Systems* (Gross, Stepinski, Akşimşek, 2023) and a meme-driven Twitter persona **[from training knowledge]**. This is the slowest "overnight" success in the dossier, and it depended on a cultural backlash catching up with an old idea.

#### Astro and islands (2019–2021), Qwik (2021–2023)
- **Islands:** Jason Miller (Preact creator, then at Google) wrote "Islands Architecture" (2020), crediting Etsy's Katie Sylor-Miller with the term (2019) **[dates and credit from training knowledge]**. Astro's docs cite Miller as their source and say Astro "helped pioneer and popularize" the pattern ([Astro docs, Islands](https://docs.astro.build/en/concepts/islands)). Astro (Fred K. Schott and the Snowpack team, 2021) shipped zero JavaScript by default and hydrated only interactive islands **[founder details unverified here]**.
- **Qwik:** Miško Hevery, AngularJS's creator, at Builder.io. Its thesis is in his essay title "Hydration is Pure Overhead." Qwik's claim is that "resumability does not require that the framework download and execute the components to learn about the component hierarchy" ([dev.to listing](https://dev.to/this-is-learning/resumable-javascript-with-qwik-2i29/comments); [Carniato, "Islands, Server Components, Resumability, oh my"](https://dev.to/ryansolid/islands-server-components-resumability-oh-my-319d)).
- **Pain:** SPA bundles and hydration costs on content-heavy sites, measured in Core Web Vitals. Builder.io's business (a visual CMS for e-commerce pages) feels this directly.
- **Notable:** Hevery made a second framework 12 years after his first, explicitly reacting to costs his first generation helped create. Lived experience here spans a whole era.

#### Tailwind CSS (essay August 2017; v0.1 around 1 November 2017)
- **Creator:** Adam Wathan, a Laravel-community developer and educator, with designer Steve Schoger.
- **Pain, in the essay:** "CSS Utility Classes and 'Separation of Concerns'" (August 2017) traces his own evolution through semantic CSS, BEM and content-agnostic components to utilities. He argues that separation of concerns is the wrong lens and that "dependency direction" matters more. CSS that depends on HTML makes your HTML restyleable but your CSS not reusable; HTML that depends on CSS makes your CSS reusable but your HTML not restyleable ([adamwathan.me](https://adamwathan.me/css-utility-classes-and-separation-of-concerns/); summarised by [Jens Oliver Meiert](https://meiert.com/en/blog/dependency-direction) and [CSS-Tricks](https://css-tricks.com/?p=257592)). Meiert pushed back that there is no 1:1 relationship between HTML and CSS and asked for empirical evidence. The essay is a record of years of lived friction, written as a narrative of trying each orthodoxy in turn.
- **Extracted:** Yes. The styles began for a link-sharing side project ("Digest," about 2015) that was shelved, then carried into KiteTail, a checkout-as-a-service product with Schoger. People asked to collaborate, and he open-sourced it ([Wathan, "Tailwind CSS: From Side-Project Byproduct to Multi-Million Dollar Business" (2020)](https://adamwathan.me/tailwindcss-from-side-project-byproduct-to-multi-mullion-dollar-business/); [Thread Reader](https://threadreaderapp.com/thread/1289645193038192641); [OfferZen](https://www.offerzen.com/blog/adam-wathan-story-tailwind-css)).
- **Lived experience:** About five or more years of writing CSS across client and side projects, documented in the essay.
- **Agent-era coda [unverified, from training memory, January 2026]:** In early 2026 Wathan publicly said Tailwind Labs had laid off most of its engineering team because AI coding tools had cut traffic to the docs, which fed the paid-product funnel, while Tailwind usage kept growing. If accurate, this is a striking data point. Agents adopt a framework *more*, yet break the economic feedback loop (docs traffic, then paid products, then maintainers) that funds its upkeep. Verify before publishing.

### 2B. Data / ML lineage

#### Numeric (1995) to Numarray (about 2001) to NumPy (2005–06)
- **Numeric:** Jim Hugunin and the Python matrix-sig, 1995 **[from training knowledge]**.
- **Numarray:** A Space Telescope Science Institute rewrite. It was faster for large arrays but slower for small ones, and porting SciPy to it was hard. The result was a community split, where some projects targeted Numarray and others stayed on Numeric for SciPy ([numpy.org History](https://numpy.org/history/); [Harris et al., "Array programming with NumPy," *Nature* 2020](https://ar5iv.labs.arxiv.org/html/2006.10256)).
- **NumPy:** Travis Oliphant (BYU; a SciPy co-founder in 2001 with Eric Jones and Pearu Peterson) began in early 2005 to reunify the community. He refactored Numeric to be maintainable and flexible enough to carry Numarray's features. His NumPy 1.0 announcement (October 2006) calls it "the culmination of over 18 months of effort to allow unification of the Numeric and Numarray communities" ([scipy-dev mailing list](https://www.python.org/pipermail/scipy-dev/2006-October/006241.html)).
- **Type:** Neither extraction nor greenfield design. It was a *reconciliation*: social pain (a split ecosystem) solved by a technical merge. Oliphant had lived with Numeric for about seven years. Oliphant has said he sacrificed his academic career (tenure prospects) to do it **[unverified; recalled from interviews]**.
- **Limits:** CPU-only and eager, with no autodiff. These gaps produced Theano, then the deep-learning frameworks, then JAX, which reimplemented the NumPy API on accelerators. NumPy 2.0 (June 2024) was the first major ABI break in about 18 years **[from training knowledge]**.

#### pandas (2008; open-sourced 2009)
- **Creator:** Wes McKinney at AQR Capital Management, a quantitative hedge fund.
- **Origin, in his words:** "I started building pandas on April 6, 2008, as part of a skunkworks effort to reproduce some econometric research in Python" ([wesmckinney.com/about](https://wesmckinney.com/about.html)). He had begun learning R at the end of 2007 or start of 2008. The R ecosystem shaped his thinking, but "There was ggplot2, but there was no dplyr" ([Posit interview, December 2025](https://opensource.posit.co/resources/videos/2025-12-03_wes-mckinney-part-1-building-pandas-arrow-and-a-speedrunning-legacy/); [DataCamp podcast](https://www.datacamp.com/community/blog/data-science-tool-building)). He persuaded AQR management to allow open-sourcing in 2009 ([Wikipedia](https://en.wikipedia.org/wiki/Pandas_(software))).
- **Lived experience:** About one year at AQR using Excel, R, SQL and early Python for time-series and financial data before starting. The pain was labelled, aligned time series with missing data and joins, which none of his tools handled together. A commonly repeated quote about having "a distinct set of requirements" could not be found **[unverified]**.
- **Extracted:** Yes. It was built inside a firm for a real research workflow, then released.
- **Key idea:** The DataFrame and Series with automatic index alignment, borrowed from R's data.frame and adapted for finance (time-series indexing, resampling).
- **Spread:** McKinney's book *Python for Data Analysis* (2012), the IPython Notebook, and the data-science boom of 2012–16.
- **Limits, in his own critique:** McKinney's "10 Things I Hate About pandas" (2017) listed memory blow-up, poor multicore use and weak types **[title from training knowledge]**. That led him to co-create Apache Arrow (2016). Polars (Ritchie Vink, 2020), DuckDB and Ibis are the successors. A creator naming his own framework's limits and starting the substrate for its successor is an unusually clean lineage.

#### scikit-learn (2007 GSoC; first public release February 2010)
- **Origin:** David Cournapeau's Google Summer of Code project (2007) as a SciPy "scikit". Matthieu Brucher joined for his thesis. In 2010, "Fabian Pedregosa, Gael Varoquaux, Alexandre Gramfort and Vincent Michel, of INRIA took leadership of the project and made the first public release, February the 1st 2010" ([scikit-learn "About us"](https://scikit-learn.org/0.20/about.html)).
- **Pain:** Machine-learning algorithms were scattered across MATLAB toolboxes, R packages and one-off C code. Researchers in neuroimaging at INRIA needed reusable, tested estimators in Python **[neuroimaging motivation from training knowledge]**.
- **Key idea:** A uniform estimator API (`fit`/`predict`/`transform`) with composability (Pipelines, GridSearch), described in the 2013 paper "API design for machine learning software: experiences from the scikit-learn project" (Buitinck et al.) **[citation from training knowledge]**. The API is the framework.
- **Type:** Designed by researchers who were heavy users. Its success came from editorial discipline more than novelty.
- **Limits:** No GPU support and no deep learning. Its API idiom shaped Keras's `fit()`.

#### Theano (2007–2017)
- **Origin:** Yoshua Bengio's LISA lab (later MILA), Université de Montréal. Symbolic expression graphs over NumPy-like tensors, compiled to C or CUDA, with symbolic differentiation **[from training knowledge]**.
- **Pain:** Hand-deriving gradients and hand-writing GPU kernels for each new model.
- **Platform shift:** GPUs for neural nets (from about 2009).
- **Limits:** Long compile times, cryptic errors, and an academic team unable to match Google and Facebook resources. Bengio announced the end of major development in September 2017 **[from training knowledge]**.
- **Absorbed into:** TensorFlow (static graphs) and Keras (which originally ran on Theano).

#### Torch7 / LuaTorch (2011) to PyTorch (January 2017)
- **Torch7:** Ronan Collobert, Koray Kavukcuoglu and Clément Farabet, in Lua, used at FAIR, DeepMind and Twitter **[from training knowledge]**.
- **PyTorch origin:** Soumith Chintala's post "PyTorch's design origins" (December 2023) traces the work to Torch7 contributors debating, around mid-2016, a move from Lua to a new Python-based design: "we debated a lot of designs." The named inspirations were torch-autograd (Alex Wiltschko, Clément Farabet, based on HIPS/autograd) and Chainer (Preferred Networks). He stresses they did not simply replicate Chainer, and that Chainer later absorbed PyTorch ideas ([Chintala, "PyTorch's design origins"](https://soumith.ch/posts/2023/12/pytorch-design-origins/)). The 2019 NeurIPS paper says define-by-run was "pioneered for model authoring by Chainer and Dynet," and PyTorch extended it to the whole workflow ([Paszke et al. 2019](https://ar5iv.labs.arxiv.org/html/1912.01703)). Adam Paszke, then an intern, wrote much of the early core **[from training knowledge]**. A Packt book's claim that PyTorch began as a fork of Chainer conflicts with Chintala's account.
- **Lived experience:** About five years of maintaining and using Torch7 (2011–16). The pains were that Lua was a niche language cut off from the Python data stack, and that static-graph frameworks (Theano, TensorFlow) were hard to debug.
- **Key idea:** Eager, imperative tensors with tape-based autograd, in plain Python: "it's just Python," so you can use `pdb` and `print`.
- **Spread:** Researchers first. By about 2019–20 PyTorch dominated papers at major ML conferences (Horace He, The Gradient, 2019) **[from training knowledge]**. Hugging Face's choice of PyTorch-first was a major accelerant. Governance moved to the PyTorch Foundation under the Linux Foundation in 2022.
- **What it absorbed or answered later:** TorchScript, then `torch.compile` (PyTorch 2.0, 2023), which brought back graph capture without giving up the eager user experience. This answered JAX/XLA performance pressure.

#### TensorFlow (November 2015), from DistBelief (2011–12)
- **DistBelief:** Google Brain's first-generation system (from 2011), built for large-scale distributed training of neural nets.
- **Pain, from the TensorFlow whitepaper and blog:** "While DistBelief was very successful, it had some limitations" ([Google Research blog, November 2015](https://www.research.google/blog/tensorflow-googles-latest-machine-learning-system-open-sourced-for-everyone/)). The whitepaper cites separate systems for large-scale training and small-scale deployment as causing maintenance burdens and leaky abstractions. It says "Compared to DistBelief, TensorFlow's programming model is more flexible, its performance is significantly better," and that "dozens of our internal clients of DistBelief have already switched to TensorFlow" ([Abadi et al., arXiv 1603.04467](https://arxiv.org/html/1603.04467)). DistBelief also made it hard to express non-standard layers and optimisers **[detail from training knowledge]**.
- **Type:** A designed second system after about four years of internal lived experience. Its wide adoption came from Google's brand and the deep-learning platform shift.
- **Limits:** TF 1.x's define-then-run graphs, `Session.run`, placeholders and opaque errors pushed researchers to PyTorch. Google's answers were Eager mode (2017), TF 2.0 (2019) with Keras as the official API, and internally JAX.
- **Absorbed or replaced by:** PyTorch in research. Keras 3 and JAX at Google. TF remains in deployment (TF Lite/LiteRT) **[from training knowledge]**.

#### Keras (March 2015)
- **Creator:** François Chollet. Initial release 27 March 2015, as part of a research project called ONEIROS ([Wikipedia](https://en.wikipedia.org/wiki/Keras)).
- **Pain:** Chollet had used Theano heavily in Kaggle competitions. In early 2015 there was no good solution for RNNs and no reusable open-source LSTM implementation, and Caffe was far more popular than Theano ([transcript of Chollet podcast interview](https://lawwu.github.io/transcripts/transcript_44tFKZhPyP0.html); [PyImageSearch interview](https://pyimagesearch.com/?p=7969)).
- **Lived experience:** About one to two years of Theano use. The pain was boilerplate for every model.
- **Key idea:** A human-centred, scikit-learn-like API (`Sequential`, `model.fit()`) over a backend. "Progressive disclosure of complexity" is Chollet's later phrasing **[unverified]**.
- **Path:** Multi-backend (Theano, TensorFlow), then absorbed into TensorFlow as `tf.keras` (2017–19), then Keras 3 (2023) multi-backend again (JAX, TF, PyTorch) **[from training knowledge]**. Chollet left Google in late 2024 **[from training knowledge]**.

#### JAX (2018)
- **Origin:** Autograd (Dougal Maclaurin, David Duvenaud, Matt Johnson, Harvard HIPS, about 2015) was traced Python/NumPy differentiation. At Google Brain, Roy Frostig, Matthew James Johnson and Chris Leary paired Autograd's tracing with the XLA compiler: "Compiling machine learning programs via high-level tracing" (SysML 2018) describes JAX as a "domain-specific tracing JIT compiler" ([Google Research](https://research.google/pubs/compiling-machine-learning-programs-via-high-level-tracing/); [Frostig et al. PDF](https://papers.baulab.info/papers/also/Frostig-2018.pdf)).
- **Pain:** Researchers wanted NumPy's simplicity with GPU/TPU speed and higher-order derivatives. TF 1.x was not that tool.
- **Key idea:** Composable function transformations (`grad`, `jit`, `vmap`, `pmap`) over pure functions. This is a conceptual insight from programming languages (functional programming plus staging).
- **Type:** Research-team design, with lived experience from Autograd (about three years) and TPUs. JAX became DeepMind's and Google's main research stack, with Flax and Optax on top **[from training knowledge]**.

#### Hugging Face Transformers (pytorch-pretrained-BERT, November 2018)
- **Origin:** Hugging Face was a chatbot startup. When Google released BERT in TensorFlow (late 2018), Thomas Wolf and colleagues ported it to PyTorch with pretrained weights as `pytorch-pretrained-bert` (PyPI authors: "Thomas Wolf, Victor Sanh, Tim Rault, Google AI Language Team Authors, Open AI team Authors") ([PyPI metadata](https://pypi.tcis.de/data/web/json/pytorch-pretrained-bert)). Wolf announced: "Pytorch-bert v0.6 is out with OpenAI's pre-trained GPT-2 small model & the usual accompanying example scripts to use it" ([Synced](https://medium.com/syncedreview/hugging-face-releases-pytorch-bert-pretrained-models-and-more-b8a7839e7730)). It was renamed PyTorch-Transformers, then Transformers (2019) ([Wolf et al., arXiv 1910.03771](https://arxiv.org/pdf/1910.03771v4)). The "ported over a weekend" story is often told but **[unverified]**.
- **Pain:** Pretrained models were locked in one framework and in research code that did not match the papers' numbers.
- **Type:** A response to a platform event (BERT and pretrained transformers), filled fast. A deliberate design choice, "one model, one file" with no deep abstraction hierarchy, was a *reaction against* framework-style abstraction **[design philosophy from training knowledge; HF has blogged it as "Don't repeat yourself*"]**.
- **Later:** HF announced that Transformers v5 would focus on PyTorch and drop TF/Flax support (2025) **[unverified]**.

---

## 3. Summary table

"Years of prior lived experience" means how long the creator(s) had been working with the specific predecessor tool or problem before the first release. All values are estimates, from sources above where cited and otherwise from training knowledge.

| Framework | Year | Prior lived experience (est.) | Extracted / designed / platform-shift | Trigger |
|---|---|---|---|---|
| Prototype | 2005 | ~1–2 yrs (Rails Ajax helpers) | Extracted (Rails) + platform shift (Ajax) | Hand-written cross-browser Ajax in Rails apps |
| Dojo | 2004–05 | ~2–4 yrs (DHTML toolkits) | Designed (consortium) | Need for a full DHTML/widget toolkit |
| jQuery | 2006 | ~1–2 yrs | Personal library + platform shift (Ajax era) | Browser inconsistencies, verbose DOM lookups |
| Backbone | 2010 | ~1 yr on DocumentCloud | Extracted | Data tied up in the DOM; no model layer for REST |
| Knockout | 2010 | ~3–5 yrs (.NET/WPF + repeated JS projects) | Designed (pattern port) | Reinventing MVC per project; MVVM envy |
| AngularJS | 2009–12 | ~6 months on Feedback; years of Java/testing | Designed, then validated by rewrite | Google Feedback: 17k lines, untestable |
| Ember | 2011 | ~2–3 yrs SproutCore + Rails | Second system / fork | SproutCore's desktop model did not suit the web |
| React | 2011–13 | ~1–2 yrs Bolt/XHP in Ads | One-person insight, proved in product | Cascading-update consistency bugs; XHP model on client |
| Flux | 2014 | Years (chat bug) | Pattern extracted | Ghost unread count, MVC cascades |
| Redux | 2015 | ~1 yr (React Hot Loader, Flux) | Insight + conference deadline | Hot reloading and time travel needed pure state |
| Vue | 2014 | ~1–2 yrs AngularJS | Designed by subtraction | AngularJS too heavy for prototypes |
| Angular 2 | 2014–16 | ~5 yrs AngularJS | Designed second system | v1 performance, ES6/TS, mobile |
| Svelte | 2016 | ~4 yrs Ractive (newsroom) | Insight + platform shift (mobile) | Runtime weight on phones; compiler idea |
| Tailwind | 2017 | ~5+ yrs CSS methodologies | Extracted (side projects) | Semantic CSS / BEM friction |
| Hooks | 2018 | ~5 yrs React | Framework fixing its own pain | Wrapper hell, classes, logic reuse |
| Next.js | 2016 | ~2 yrs (essay 2014) + Node career | Designed (company) | SSR and SPA setup pain |
| RSC | 2020 | ~7 yrs React at FB scale | Designed | Bundle size, waterfalls |
| Solid | 2016–21 | ~5–10 yrs Knockout app | Designed side project | Knockout's flaws, React's VDOM overhead |
| htmx/intercooler | 2013/2020 | ~10 yrs jQuery/Rails | Extracted + ideological | SPA overreach; return to hypermedia |
| Islands/Astro | 2019–21 | Several yrs SPA/SSR | Pattern named, then framework | JS bloat on content sites |
| Qwik | 2021 | ~12 yrs (AngularJS onward) | Designed by veteran | Hydration as pure overhead |
| Numeric to NumPy | 2005–06 | ~7–10 yrs Numeric | Reconciliation | Community split |
| pandas | 2008 | ~1 yr finance data + R | Extracted (in-firm) | Labelled, aligned financial time series |
| scikit-learn | 2007/2010 | Research-user years | Designed by users | Scattered ML implementations |
| Theano | 2007 | Lab research | Designed + platform shift (GPU) | Hand-derived gradients, GPU kernels |
| TensorFlow | 2015 | ~4 yrs DistBelief | Second system + platform shift | DistBelief inflexibility; train/deploy split |
| Keras | 2015 | ~1–2 yrs Theano | Personal library | No reusable LSTM; boilerplate |
| PyTorch | 2016–17 | ~5 yrs Torch7 | Designed by maintainers | Lua isolation; static graphs hard to debug |
| JAX | 2018 | ~3 yrs Autograd | Research insight | NumPy + accelerators + composable transforms |
| HF Transformers | 2018 | Weeks (BERT port) | Platform shift (pretrained transformers) | Models locked in TF / research code |
| LangChain | 2022 | ~2 months (meetups) | Platform shift (LLMs) | Repeated glue in LLM demos |
| GPT Index / LlamaIndex | 2022 | ~1 month (hackathon) | Platform shift | 4k-token context limits |
| DSPy (from DSP) | 2022–23 | ~2–3 yrs retrieval-LM research (ColBERT etc.) | Research insight | Brittle hand-written prompts |
| AutoGen | 2023 | Months (FLAML team) | Research design | Multi-agent conversation patterns |
| CrewAI | 2023 | Months (personal automation) | Extracted (personal use) | Automating his own content work |
| LangGraph | 2024 | ~15 months LangChain | Framework fixing its own pain | Chains too rigid for agent loops |
| OpenAI Agents SDK | 2025 | ~5 months Swarm (edu.) + Assistants API | Vendor design | Production version of Swarm patterns |
| Claude Agent SDK | 2025 | Months of Claude Code in production | Extracted (from Claude Code) | Reuse Claude Code's harness for other agents |
| Claude Managed Agents | 2026 | ~1 yr Agent SDK | Vendor-hosted harness | Ops burden of running agent harnesses |

---

## 4. The LLM-framework cycle, 2022–2026

This is the fastest lineage in software history that I know of, and the most useful one for the article. It shows what happens to "lived experience" when the platform beneath a framework changes every few months.

### 4.1 Phase 1: glue frameworks fill a vacuum (October 2022 – mid-2023)

**LangChain (October 2022).** Harrison Chase, an ML engineer at Robust Intelligence, says he was inspired by attending meetups in August–September 2022 where people were building experimental language-model projects. He launched LangChain in fall 2022 as a single Python package from his personal GitHub, as a side project ([Chase, "Reflections on Three Years of Building LangChain"](https://blog.langchain.com/three-years-langchain)). Latent Space describes his idea as factoring out the common abstractions he saw repeated in those demos ([Latent Space wiki](https://latent.space/wiki/harrison-chase/)). The repository was created on 17 October 2022 and v0.0.1 appeared on PyPI on 25 October 2022 ([Taskade history](https://www.taskade.com/blog/langchain-history.md), a secondary source). ChatGPT launched on 30 November 2022, about six weeks later, and LangChain became the default on-ramp. A $10M seed round led by Benchmark was announced in April 2023 ([LangChain blog](https://langchain.com/blog/announcing-our-10m-seed-round-led-by-benchmark)).
- **Lived experience:** Roughly two months of watching *other people's* demos. This is the opposite of the hypothesis's model. It is extraction from a community's first prototypes, not from one team's long friction.
- **Key ideas:** Prompt templates, LLM wrappers, "chains," memory, document loaders, vector-store integrations, and ReAct-style agents. The breadth of integrations was the moat.

**GPT Index / LlamaIndex (November 2022).** Jerry Liu, also at Robust Intelligence, started experimenting after an internal LLM hackathon in October 2022. He struggled to make large amounts of data work with GPT-3's 4,096-token context. He pushed the first version on 5 November 2022 as "GPT Tree Index." In his words, it was "this thing called like a tree index, which I just made up," and "I was doing it mostly for fun." He decided to pursue a company around December 2022, left in March 2023, and incorporated in April ([Latent Space, LlamaIndex episode](https://www.latent.space/p/llamaindex); [Data Science Dojo podcast](https://datasciencedojo.com/podcast/jerry-liu-llamaindex-rag-generative-ai/); [LlamaIndex, "LlamaIndex turns 1"](https://llamaindex.ai/blog/llamaindex-turns-1-f69dcdd45fe3)).
- **Note:** The founding pain, a 4k context window, was a *temporary property of the platform*. By 2024, 128k–1M-token contexts had removed much of the original rationale. LlamaIndex pivoted toward document parsing (LlamaParse), agents and workflows. That is the LLM cycle in miniature: the framework outlived its trigger by reinventing itself.

**Other phase-1 entrants:** Microsoft Semantic Kernel (March 2023), Haystack (deepset, pre-LLM, pivoted), Guidance (Microsoft, 2023), and AutoGPT and BabyAGI (March–April 2023 autonomous-agent demos, which went viral and then fizzled because models of the time could not sustain long loops) **[all from training knowledge]**.

### 4.2 Phase 2: the backlash from lived experience (mid-2023 – 2024)

After about six to twelve months, users had real lived experience, and much of it was negative.

- **Max Woolf, "The Problem With LangChain" (14 July 2023).** It was prompted by a Hacker News thread about someone reimplementing LangChain in 100 lines of code. He showed that LangChain's "Hello World" took about as much code as the official OpenAI client, with extra classes that added little. He found that a hand-written, low-level ReAct loop immediately beat his LangChain implementation in conversation quality and accuracy. He then wrote his own minimal package, simpleaichat ([minimaxir.com](https://minimaxir.com/2023/07/langchain-problem/); [AIM coverage](https://analyticsindiamag.com/ai-features/langchain-is-garbage-software)). Latent Space described July 2023 as having "back to back critiques" titled "LangChain is Pointless" and "The Problem with LangChain" ([Latent Space](https://www.latent.space/p/langchain)). The exact "LangChain is pointless" source, probably an HN thread, is **[unverified]**.
- **Octomind, "Why we no longer use LangChain for building our AI agents" (June 2024).** Octomind builds agents that generate and fix Playwright end-to-end tests. Their main complaint was that LangChain's rigid high-level abstractions made code harder to understand and maintain as requirements changed. The specific blockers were spawning sub-agents that interact with the original agent, having multiple specialist agents interact, and changing an agent's available tools based on business logic. They moved to modular building blocks with minimal abstractions and direct API calls, and suggested that teams may not need a framework at all ([Octomind blog](https://octomind.dev/blog/why-we-no-longer-use-langchain-for-building-our-ai-agents); [Daily.dev summary](https://app.daily.dev/posts/why-we-no-longer-use-langchain-for-building-our-ai-agents-pjyk7dhpu)). Wording here is paraphrased from summaries.
- **Pattern:** This mirrors the jQuery-to-Backbone and AngularJS-to-React handoffs in *diagnosis* (the abstraction does not fit what the app has become). It differs in *response*: most critics did not build a new framework. They stepped down a level to the vendor SDK. Lived experience produced *subtraction*, not invention. The exceptions (simpleaichat, DSPy, Pydantic AI, smolagents) were deliberately minimal.
- **Why the abstractions aged so fast:** Each model generation dissolved a layer. Native function calling (OpenAI, June 2023) reduced output-parser and ReAct-prompt scaffolding. JSON mode and structured outputs (2023–24) did the same for retry and repair chains. Long context (2024) undercut some chunk-and-retrieve and summarisation-memory patterns. Reasoning models (o1, September 2024 onward) reduced hand-built planning scaffolds. Agentic training (2025) made models better at running their own tool loop **[dates from training knowledge]**. LangChain's lived experience was accumulated against GPT-3-era models and went stale.

### 4.3 Phase 2b: the "programming, not prompting" branch (DSPy)

- **Origin:** Omar Khattab (Stanford, advised by Matei Zaharia and Christopher Potts; creator of the ColBERT retrieval model, 2020) published "Demonstrate–Search–Predict" (DSP) in December 2022. DSPy (October 2023, ICLR 2024) calls itself "the second iteration of our earlier Demonstrate–Search–Predict framework" ([DSP, arXiv 2212.14024](https://arxiv.org/pdf/2212.14024v1); [DSPy, arXiv 2310.03714](https://ar5iv.labs.arxiv.org/html/2310.03714)). Its tagline, "Programming—not prompting—Foundation Models," is from the GitHub README as I recall it ([stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)); the README now describes compositional Python code in place of brittle prompts. The ColBERT link is my training knowledge; search did not confirm it **[unverified]**.
- **Lived experience:** About two to three years of retrieval-augmented LM research (ColBERT, ColBERT-QA, Baleen, 2020–22), where hand-tuned multi-hop prompt pipelines were brittle and did not carry over between models.
- **Key idea:** Declare *signatures* (input → output) and *modules*, then let an *optimiser* ("teleprompter") compile prompts and few-shot demos against a metric. This is a direct analogue of PyTorch: modules plus optimisers, with prompts as learned parameters.
- **Why it matters for the article:** DSPy is the one LLM framework whose core idea assumes the model will change. Re-compile and the pipeline re-fits. It answers the staleness problem in 4.2. It is also a framework in which part of the "abstraction-finding" is done by the machine (prompt optimisation), which makes it a precursor to "frameworks by agents."

### 4.4 Phase 3: agent frameworks and the framework's own successor (2023–2025)

- **AutoGen (Microsoft Research, 2023).** Multi-agent conversation from Chi Wang's FLAML team (paper August 2023). It was rewritten as v0.4 (January 2025). Original authors forked it as AG2 (late 2024). It was then folded with Semantic Kernel into the Microsoft Agent Framework (preview October 2025; 1.0 around April 2026, with AutoGen moved to maintenance) **[AutoGen paper and fork details from training knowledge; Agent Framework 1.0 and AutoGen maintenance from secondary sources: [Scrimba](https://scrimba.com/articles/best-ai-agent-frameworks/), [DEV](https://dev.to/gabrielanhaia/picking-an-agent-framework-in-2026-an-honest-verdict-on-six-of-them-1a6h)]**. Three architectures in about three years.
- **CrewAI (October/November 2023).** João Moura began building agents to make his own work easier, automating content creation while at Clearbit. One account says it grew out of automating his LinkedIn writing. He released it as open source in late 2023 and founded the company in 2024 with Rob Bailey ([Insight Partners](https://www.insightpartners.com/ideas/crewai-scaleup-ai-story/); [TechCrunch, October 2024](https://techcrunch.com/2024/10/22/crewai-uses-third-party-models-to-automate-business-tasks); [AI Engineer talk](https://ai.engineer/talks/using-agents-to-build-an-agent-company)). It is a classic small-scale extraction from personal use, with a role-play metaphor ("crews" of agents with roles, goals and backstories) as the abstraction.
- **LangGraph (January 2024; 1.0 on 22 October 2025).** LangChain's own answer to "chains are too rigid." It models agents as explicit state machines and graphs with cycles, persistence and human-in-the-loop ([LangChain blog](https://www.langchain.com/blog/three-years-langchain); 1.0 date from secondary sources). Like Hooks for React, this is the framework's team turning user backlash into a successor inside the same brand. LangChain 1.0 (October 2025) was itself rebuilt on top of LangGraph **[from training knowledge]**.
- **Vendor SDKs.** OpenAI released Swarm as an "educational" multi-agent sample (October 2024), then the Agents SDK (March 2025) alongside the Responses API. Google released ADK (April 2025). Anthropic's Claude Code SDK, extracted from Claude Code's own agent loop (2025), was renamed the **Claude Agent SDK**, "reflect[ing] the SDK's broader capabilities for building AI agents beyond just coding tasks," with the package renamed from `claude-code-sdk` to `claude-agent-sdk` and `ClaudeCodeOptions` to `ClaudeAgentOptions` ([Claude Agent SDK migration guide](https://code.claude.com/docs/en/agent-sdk/migration-guide)); the rename came in late September 2025 **[date from training knowledge]**. Hugging Face's smolagents (December 2024) made "agents that write code" the abstraction. Pydantic AI (late 2024) and Mastra (TypeScript, 2024–25) took the "thin, typed" lane **[from training knowledge]**. The Claude Agent SDK case is notable: it was *extracted from a product* (Claude Code) after months of production use, which is the Backbone-from-DocumentCloud pattern repeated in the agent era.
- **Protocols, not frameworks.** The Model Context Protocol (Anthropic, November 2024) standardised the tool and data integration layer that LangChain's integration catalogue had owned. Value moved from framework-specific integrations to a protocol **[from training knowledge]**.

### 4.5 "You don't need a framework, just write the loop" (December 2024 – 2025)

- **Anthropic, "Building effective agents" (December 2024).** "Consistently, the most successful implementations weren't using complex frameworks or specialized libraries. Instead, they were building with simple, composable patterns." And: "We suggest that developers start by using LLM APIs directly: many patterns can be implemented in a few lines of code. If you do use a framework, ensure you understand the underlying code." ([Anthropic engineering](https://www.anthropic.com/engineering/building-effective-agents); the first sentence is my recollection of the exact wording, while the second was confirmed in search). The post distinguishes *workflows* (predefined code paths) from *agents* (an LLM directing its own tool use in a loop). By late 2026 the page carries a note that "much of the tooling landscape described in this post has changed since December 2024," pointing readers to Claude Managed Agents. HN commenters pushed back that a good framework's first benefit is easy switching between vendors ([HN thread](https://news.ycombinator.com/item?id=44301809)).
- **Related 2025 essays [unverified wording; from training knowledge]:** Thorsten Ball's "How to Build an Agent" (Amp, April 2025) argued that a working coding agent is a model, a loop and a few tools in a few hundred lines. Dex Horthy's "12-Factor Agents" (HumanLayer, 2025) argued that production agents are mostly deterministic software with LLM steps, and that frameworks get teams to 70–80% before they rip them out to own their prompts, context and control flow. Both are lived-experience documents written by builders who had abandoned frameworks.
- **Interpretation:** The "agent loop" became so simple that it stopped being a framework-worthy abstraction, much as `XMLHttpRequest` wrappers stopped being jQuery-worthy once `fetch` existed. The hard parts moved to *context engineering*, *tool design*, *evals* and *sandboxed execution*, which are infrastructure and process problems rather than library problems.

### 4.6 Phase 4: harnesses and managed runtimes (late 2025 – 2026)

- **Framework vs runtime vs harness.** In October 2025 Chase proposed a taxonomy: "LangChain is an agent framework, LangGraph is an agent runtime, DeepAgents is an agent harness," noting there was no clear definition at the time. His analogy, roughly: if Node.js is the runtime and Express the framework, a harness is like Next.js ([LangChain blog, "Agent frameworks, runtimes, and harnesses — oh my!"](https://blog.langchain.com/agent-frameworks-runtimes-and-harnesses-oh-my)). A later LangChain post (Sydney Runkle, about August 2026) says the harness gets the right context to the model at the right time, and that Deep Agents is "actually just the core LangChain agent plus a bunch of middleware" ([LangChain, "Deep Agents vs LangChain vs LangGraph"](https://langchain.com/blog/deep-agents-vs-langchain-vs-langgraph)). LangChain also wrote about "harness engineering" (April 2026) and about managed agents as "the next big thing" (August 2026) ([LangChain blog](https://langchain.com/blog/why-managed-agents-are-the-next-big-thing-in-agent-building)). The vocabulary is not settled; some vendors use "harness," "framework" and "scaffold" interchangeably ([freeCodeCamp, "What is an agent harness"](https://www.freecodecamp.org/news/what-is-an-agent-harness/)).
- **Claude Managed Agents (public beta, 8 April 2026).** Anthropic's hosted agent harness: "composable APIs for building and deploying cloud-hosted agents at scale," with an Anthropic-managed harness. The architecture separates a *session* (an append-only event log persisted outside the harness) from a *stateless harness* that calls Claude and routes tool calls to sandboxes, with credentials kept away from the sandbox. It is priced at model usage plus $0.08 per agent runtime hour. Multi-agent coordination and an "Outcomes" self-evaluation feature are research previews. Critics note that it runs only Claude models ([Claude blog](https://claude.com/blog/claude-managed-agents); [Claude, "The evolution of agentic surfaces"](https://claude.com/blog/building-with-claude-managed-agents); [InfoQ, April 2026](https://infoq.com/news/2026/04/anthropic-managed-agents); [The New Stack](https://thenewstack.io/with-claude-managed-agents-anthropic-wants-to-run-your-ai-agents-for-you/); [CData, "Anthropic's bet on the meta-harness"](https://www.cdata.com/blog/claude-managed-agents-anthropic-meta-harness)). CData's analysis frames it as a "meta-harness" meant to evolve with the models.
- **Consolidation:** LangChain/LangGraph on stable 1.x lines with support windows. The Microsoft Agent Framework replacing AutoGen and Semantic Kernel. LangGraph reportedly passing CrewAI in GitHub stars in early 2026 ([secondary roundups](https://scrimba.com/articles/best-ai-agent-frameworks/)). The Spring AI reference docs reproduce Anthropic's "effective agents" patterns as first-class constructs ([Spring AI docs](https://docs.spring.io/spring-ai/reference/2.0/api/effective-agents.html)), showing the patterns flowing into mainstream enterprise frameworks.

### 4.7 What the LLM cycle says about the hypothesis

1. **Speed.** In JavaScript, a successor took about three to seven years (jQuery 2006 → Backbone 2010 → React 2013 → Hooks 2018). In LLM tooling it took about 12–18 months (LangChain 2022 → LangGraph January 2024 → harnesses and managed agents 2025–26).
2. **Lived experience was real but short-lived.** The backlash essays (Woolf, Octomind) are classic lived-experience documents: specific, painful, from production. But the lessons expired, because the friction they described (output parsing, context limits, ReAct prompting) was partly *removed by the platform* rather than solved by a better abstraction.
3. **Subtraction beat invention.** The most common response to framework pain was "drop to the SDK and write the loop." Where new frameworks did appear, they were thinner (smolagents, Pydantic AI, Agents SDK) or made the model do the abstraction work (DSPy).
4. **Extraction came back.** The Claude Agent SDK was extracted from Claude Code. LangGraph came from LangChain's production users. CrewAI came from personal automation. The durable artefacts again came out of real products.
5. **Value moved down the stack.** It went to protocols (MCP), managed runtimes (Managed Agents, Managed Deep Agents), and model training (agentic RL). For the "next framework" question: by 2026 the abstraction boundary is moving *into the model and the platform*, the same way jQuery's job moved into browsers.
6. **For the benchmark:** An agent given a stream of tasks with a 2023-style chain framework would face the same choice human developers faced. It could extend the framework, write a successor, or remove it. A good benchmark should reward the agent for correctly choosing *subtraction* when that is the better move, and should change the "platform" mid-stream (for example, give the model native tool calls or a longer context) to test whether the agent notices when old lessons expire.

---

## 5. Cross-cutting observations for the article and benchmark

- **Lived experience is often carried in from another ecosystem.** Hevery brought Java testability and DI into AngularJS. Sanderson brought WPF's MVVM into Knockout. Walke brought XHP's server re-render model to the client. Abramov brought the Elm architecture to Redux. McKinney brought R's data.frame to pandas. Chollet brought scikit-learn's `fit()` to Keras. The JAX team brought functional programming and staging to NumPy. An agent's broad training data is in some sense a huge store of cross-ecosystem patterns. What it lacks is the *local* friction that tells it which pattern to import.
- **The first version was always small and specific.** Backbone, Redux, pandas, Keras and htmx were each small enough for one person to hold in their head. Ambitious designed-up-front systems (Angular 2, Dojo, TF 1.x) were less loved even when they were successful.
- **A demo or a number often did the persuading.** 17,000 lines to 1,500 (AngularJS). Time-travel debugging live on stage (Redux). js-framework-benchmark rankings (Solid). TensorFlow being "twice as fast as DistBelief" on some benchmarks. A benchmark for agent-invented frameworks needs the same: a measurable before and after (lines of code, defect rate on held-out tasks, time to complete new tasks).
- **Successors are frequently made by the same people.** Hevery made AngularJS and then Qwik. The React team made Hooks and then RSC. McKinney made pandas and then Arrow. Chollet made Keras and then Keras 3. The LangChain team made LangChain, then LangGraph, then Deep Agents. Lived experience compounds within individuals, which is exactly what stateless agents lack.
- **Backlash cycles are reliable generators.** JavaScript fatigue led to zero-config tools and Vue/Svelte. SPA overreach led to htmx and Astro. RSC complexity renewed interest in htmx. LangChain overreach led to "write the loop" and DSPy. A benchmark could include a "fatigue" condition, in which the given framework is over-engineered, to see whether the agent proposes a simplification.

---

## 6. Sources

Front end
- jQuery blog, "Ten Years of jQuery and Beyond" (2016): https://blog.jquery.com/2016/01/14/ten-years-of-jquery-and-beyond/
- John Resig, "barcampnyc wrap up" (2006): https://ejohn.org/blog/barcampnyc-wrap-up
- Pamela Gutierrez, "jQuery Saves the Day: A History": https://medium.com/@gtrz.pamela/jquery-saves-the-day-a-history-fb711f8779a9
- InfoQ, jQuery 20 years (Sept 2026): https://infoq.com/news/2026/09/jquery-20-years
- Backbone 0.1.1 annotated source: https://cdn.jsdelivr.net/gh/jashkenas/backbone@0.1.1/docs/backbone.html
- DocumentCloud open source page (archived): https://webarchive.library.unt.edu/web/20130103063026mp_/http://www.documentcloud.org/opensource
- Knockout, Wikipedia: https://en.wikipedia.com/wiki/KnockoutJS
- InfoQ, Steve Sanderson Knockout presentation: https://www.infoq.com/presentations/Knockoutjs
- Scott Logic, "KnockoutJS vs Silverlight": https://blog.scottlogic.com/2012/08/01/knockoutjs-vs-silverlight.html
- Packt, "How AngularJS was born": https://www.packtpub.com/en-RO/product/angularjs-web-application-development-blueprints-9781783285617/chapter/preface-pref/section/how-angularjs-was-born-preflvl1sec03
- Hevery talk transcript (VoiceTube): https://voicetube.com/videos/5693
- Adventures in Angular #001, "The Birth of Angular": https://topenddevs.com/podcasts/adventures-in-angular/episodes/001-aia-the-birth-of-angular
- AngularJS, wiki2 mirror: https://en.wiki2.org/wiki/AngularJS
- Yehuda Katz, "We're the Together Framework": https://yehudakatz.com/2020/03/09/the-together-framework/
- Yehuda Katz, "Amber.js (formerly SproutCore 2.0) is now Ember.js": https://yehudakatz.com/2011/12/12/amber-js-formerly-sproutcore-2-0-is-now-ember-js
- Heroku, "History of Ember.js": https://www.heroku.com/blog/history-of-emberjs/
- React blog, "Our First 50,000 Stars": https://legacy.reactjs.org/blog/2016/09/28/our-first-50000-stars.html
- Increment, "The rise of React": https://increment.com/frontend/the-rise-of-react/
- Reactiflux, "Behind the React Documentary": https://reactiflux.js.org/transcripts/behind-react-documentary
- Pragmatic Engineer, React documentary: https://newsletter.pragmaticengineer.com/p/react-documentary
- Pete Hunt talk listing (Class Central): https://classcentral.com/classroom/youtube-pete-hunt-react-rethinking-best-practices-jsconf-eu-234698/65151da998dd7
- React Podcast #96, Pete Hunt: https://dev.to/reactpodcast/96-pete-hunt-on-seven-years-of-reconsidering-best-practices
- Meteor/React slides: https://de.slideshare.net/slideshow/meteor-react/46366632
- InfoQ, "Facebook: MVC Does Not Scale, Use Flux Instead": https://www.infoq.com/news/2014/05/facebook-mvc-flux
- Redux, Wikipedia: https://en.wikipedia.org/wiki/Redux_(software)
- SurviveJS, "Redux – Reinventing Flux" (Abramov interview): https://survivejs.com/blog/redux-interview/
- Redux, Prior Art: https://redux.js.org/introduction/priorart
- Redux 3.1 README: https://unpkg.com/redux@3.1.0/README.md
- Evan You, Between the Wires interview: https://www.freecodecamp.org/news/between-the-wires-an-interview-with-vue-js-creator-evan-you-e383cbf57cc4/
- Igor Minar ng-europe quotes: https://gist.github.com/teropa/c104e30d8523ffdfaff7
- InfoQ, "Angular 2 concerns addressed": https://www.infoq.com/news/2015/03/angular-2-concerns-addressed
- Michael Bromley, "My Thoughts on ngEurope 2014 and AngularJS 2.0": https://www.michaelbromley.co.uk/blog/my-thoughts-on-ngeurope-2014-and-angularjs-2.0/
- Eric Clemmons, "Javascript Fatigue": https://medium.com/%40ericclemmons/javascript-fatigue-48d4011b6fc4
- DEV, "Do not let JavaScript fatigue become a buzzword": https://dev.to/ben/do-not-let-javascript-fatigue-become-a-buzzword
- freeCodeCamp, "JavaScript fatigue fatigue": https://www.freecodecamp.org/news/javascript-fatigue-fatigue-66ffb619f6ce/
- Eric Elliott, "Why I'm thankful for JS fatigue": https://medium.com/javascript-scene/why-im-thankful-for-js-fatigue-i-know-you-re-sick-of-those-words-but-this-is-different-296fae0c888f
- Rich Harris, "Frameworks without the framework": https://svelte.dev/blog/frameworks-without-the-framework
- Vice, "Meet Svelte, the anti-framework JavaScript framework": https://www.vice.com/en/article/meet-svelte-the-anti-framework-javascript-framework
- Changelog #332, "A UI framework without the framework": https://changelog.com/podcast/332
- React docs, "Introducing Hooks": https://16.reactjs.org/docs/hooks-intro.html
- Dan Abramov, "Why Do Hooks Rely on Call Order?": https://overreacted.io/why-do-hooks-rely-on-call-order/
- Next.js, Wikipedia: https://www.wikipedia.org/wiki/NextJS
- bram.us, "7 Principles of Rich Web Applications": https://www.bram.us/2014/11/13/7-principles-of-rich-web-applications/
- SE Daily SED1016 transcript (Rauch): https://softwareengineeringdaily.com/wp-content/uploads/2020/03/SED1016-nextjs-Guillermo-Rauch.pdf
- React blog, "Introducing Zero-Bundle-Size React Server Components": https://uk.react.dev/blog/2020/12/21/data-fetching-with-react-server-components
- RFC 0188 Server Components: https://github.com/josephsavona/rfcs/blob/server-components/text/0188-server-components.md
- Ryan Carniato, "A Decade of SolidJS": https://dev.to/ryansolid/a-decade-of-solidjs-32f4
- Syntax.fm #577 transcript: https://syntax.fm/show/577/supper-club-solid-js-with-ryan-carniato/transcript
- Carson Gross, HN comment on intercooler/htmx history: https://news.ycombinator.com/item?id=40418885
- Syntax.fm #734 (htmx) transcript: https://syntax.fm/show/734/htmx-web-apps-with-carson-gross/transcript
- Astro docs, Islands: https://docs.astro.build/en/concepts/islands
- Ryan Carniato, "Islands, Server Components, Resumability, oh my": https://dev.to/ryansolid/islands-server-components-resumability-oh-my-319d
- Resumable JavaScript with Qwik (dev.to): https://dev.to/this-is-learning/resumable-javascript-with-qwik-2i29/comments
- Adam Wathan, "CSS Utility Classes and 'Separation of Concerns'": https://adamwathan.me/css-utility-classes-and-separation-of-concerns/
- Jens Oliver Meiert, "Dependency direction": https://meiert.com/en/blog/dependency-direction
- Adam Wathan, "Tailwind CSS: From Side-Project Byproduct to Multi-Million Dollar Business": https://adamwathan.me/tailwindcss-from-side-project-byproduct-to-multi-mullion-dollar-business/
- Thread Reader, Wathan thread: https://threadreaderapp.com/thread/1289645193038192641
- OfferZen, Adam Wathan story: https://www.offerzen.com/blog/adam-wathan-story-tailwind-css

Data / ML
- numpy.org, History of NumPy: https://numpy.org/history/
- Harris et al., "Array programming with NumPy": https://ar5iv.labs.arxiv.org/html/2006.10256
- NumPy 1.0 release announcement: https://www.python.org/pipermail/scipy-dev/2006-October/006241.html
- Wes McKinney, About: https://wesmckinney.com/about.html
- Posit, Wes McKinney interview (2025): https://opensource.posit.co/resources/videos/2025-12-03_wes-mckinney-part-1-building-pandas-arrow-and-a-speedrunning-legacy/
- DataCamp, "Data science tool building" (McKinney): https://www.datacamp.com/community/blog/data-science-tool-building
- pandas, Wikipedia: https://en.wikipedia.org/wiki/Pandas_(software)
- scikit-learn, About us: https://scikit-learn.org/0.20/about.html
- Soumith Chintala, "PyTorch's design origins": https://soumith.ch/posts/2023/12/pytorch-design-origins/
- Paszke et al., "PyTorch: An Imperative Style, High-Performance Deep Learning Library": https://ar5iv.labs.arxiv.org/html/1912.01703
- Abadi et al., TensorFlow whitepaper: https://arxiv.org/html/1603.04467
- Google Research blog, TensorFlow open-sourced: https://www.research.google/blog/tensorflow-googles-latest-machine-learning-system-open-sourced-for-everyone/
- Keras, Wikipedia: https://en.wikipedia.org/wiki/Keras
- Chollet podcast transcript: https://lawwu.github.io/transcripts/transcript_44tFKZhPyP0.html
- PyImageSearch, Chollet interview: https://pyimagesearch.com/?p=7969
- Frostig, Johnson, Leary, "Compiling machine learning programs via high-level tracing": https://research.google/pubs/compiling-machine-learning-programs-via-high-level-tracing/
- Wolf et al., "Transformers": https://arxiv.org/pdf/1910.03771v4
- pytorch-pretrained-bert PyPI metadata: https://pypi.tcis.de/data/web/json/pytorch-pretrained-bert
- Synced, Hugging Face PyTorch BERT/GPT-2: https://medium.com/syncedreview/hugging-face-releases-pytorch-bert-pretrained-models-and-more-b8a7839e7730

LLM frameworks
- Harrison Chase, "Reflections on Three Years of Building LangChain": https://blog.langchain.com/three-years-langchain
- Latent Space, Harrison Chase: https://latent.space/wiki/harrison-chase/
- Latent Space, LangChain episode: https://www.latent.space/p/langchain
- LangChain $10M seed announcement: https://langchain.com/blog/announcing-our-10m-seed-round-led-by-benchmark
- Taskade, LangChain history: https://www.taskade.com/blog/langchain-history.md
- Latent Space, LlamaIndex episode: https://www.latent.space/p/llamaindex
- Data Science Dojo, Jerry Liu podcast: https://datasciencedojo.com/podcast/jerry-liu-llamaindex-rag-generative-ai/
- LlamaIndex turns 1: https://llamaindex.ai/blog/llamaindex-turns-1-f69dcdd45fe3
- Max Woolf, "The Problem With LangChain": https://minimaxir.com/2023/07/langchain-problem/
- AIM, "LangChain is garbage software": https://analyticsindiamag.com/ai-features/langchain-is-garbage-software
- Octomind, "Why we no longer use LangChain for building our AI agents": https://octomind.dev/blog/why-we-no-longer-use-langchain-for-building-our-ai-agents
- Khattab et al., DSP: https://arxiv.org/pdf/2212.14024v1
- Khattab et al., DSPy: https://ar5iv.labs.arxiv.org/html/2310.03714
- DSPy GitHub: https://github.com/stanfordnlp/dspy
- Anthropic, "Building effective agents": https://www.anthropic.com/engineering/building-effective-agents
- HN discussion of Building effective agents: https://news.ycombinator.com/item?id=44301809
- Claude Agent SDK migration guide: https://code.claude.com/docs/en/agent-sdk/migration-guide
- Claude Managed Agents: https://claude.com/blog/claude-managed-agents
- Claude, "The evolution of agentic surfaces": https://claude.com/blog/building-with-claude-managed-agents
- InfoQ, Anthropic Managed Agents: https://infoq.com/news/2026/04/anthropic-managed-agents
- The New Stack, Claude Managed Agents: https://thenewstack.io/with-claude-managed-agents-anthropic-wants-to-run-your-ai-agents-for-you/
- CData, "Claude Managed Agents: Anthropic's Bet on the Meta-Harness": https://www.cdata.com/blog/claude-managed-agents-anthropic-meta-harness
- LangChain, "Agent frameworks, runtimes, and harnesses — oh my!": https://blog.langchain.com/agent-frameworks-runtimes-and-harnesses-oh-my
- LangChain, "Deep Agents vs LangChain vs LangGraph": https://langchain.com/blog/deep-agents-vs-langchain-vs-langgraph
- LangChain, "Why managed agents are the next big thing": https://langchain.com/blog/why-managed-agents-are-the-next-big-thing-in-agent-building
- freeCodeCamp, "What is an agent harness": https://www.freecodecamp.org/news/what-is-an-agent-harness/
- Insight Partners, CrewAI story: https://www.insightpartners.com/ideas/crewai-scaleup-ai-story/
- TechCrunch, CrewAI (Oct 2024): https://techcrunch.com/2024/10/22/crewai-uses-third-party-models-to-automate-business-tasks
- AI Engineer, "Using agents to build an agent company": https://ai.engineer/talks/using-agents-to-build-an-agent-company
- Scrimba, Best AI agent frameworks 2026: https://scrimba.com/articles/best-ai-agent-frameworks/
- DEV, "Picking an agent framework in 2026": https://dev.to/gabrielanhaia/picking-an-agent-framework-in-2026-an-honest-verdict-on-six-of-them-1a6h
- Spring AI, Building Effective Agents: https://docs.spring.io/spring-ai/reference/2.0/api/effective-agents.html

*Network note: WebFetch could not resolve legacy.reactjs.org or blog.jquery.com in this sandbox, so primary pages were not read in full. Wording attributed to them comes from search-result excerpts.*

---

## Orchestrator verification addendum (12 Dec 2026): Tailwind Labs and AI

The researcher's [unverified] recollection about Tailwind was independently checked and is **confirmed** by multiple outlets:
- On **6 January 2026**, Tailwind Labs CEO Adam Wathan disclosed in a GitHub comment that the company had laid off **75% of its engineering team (3 of 4 engineers)** and that **revenue was down close to 80%**. He disclosed it while **declining a community pull request that would have added LLM-friendly documentation**, arguing that easier AI access would speed up the decline in docs traffic, which was the main channel through which users found Tailwind's paid products.
- Docs traffic was reported down about **40% from early 2023**, while the framework itself was at about **75 million downloads a month**, largely because AI tools generate Tailwind code by default.
- One outlet reported that Google's AI team then became a sponsor of the project.
- Sources: [Simon Willison, 7 Jan 2026](https://simonwillison.net/2026/jan/7/adam-wathan/); [The New Stack](https://thenewstack.io/tailwind-creator-says-ai-played-a-role-in-downsizing/); [DevClass](https://www.devclass.com/ai-ml/2026/01/08/tailwind-labs-lays-off-75-percent-of-its-engineers-thanks-to-brutal-impact-of-ai/4079571); [The Decoder](https://the-decoder.com/tailwinds-shattered-business-model-is-a-grim-warning-for-every-business-relying-on-site-visits-in-the-ai-era/); [eWeek](https://www.eweek.com/news/tailwind-labs-lays-off-engineers-due-to-ai/).
- Why it matters for this dossier: agents had become Tailwind's biggest *users* while cutting off the human attention (docs visits) that paid for its maintenance and evolution. That bears directly on who will fund and evolve frameworks when agents are the main consumers.
