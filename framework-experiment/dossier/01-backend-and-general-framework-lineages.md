# 01: Lineages and origin stories of backend, web and general-purpose frameworks

*Research dossier, part 1 of 4. Compiled 2026-12-12. Scope: server-side web frameworks, build tools, test frameworks, data-processing frameworks, container orchestration and the Unix/C root. For each one the question is: what pain, felt by whom, over how long, led to it?*

**How sourcing works in this file.** Claims checked against a source found during this research session carry a citation number like [S12], which points to the Sources list at the end. Claims from my training knowledge that are well documented in the public record, but that I did not re-check in this session, are written without a tag. Specific claims I could not verify, or whose exact wording I am not sure of, are marked **[unverified]**. Direct quotes appear in quotation marks only when a search result in this session confirmed the wording, or when the text is so widely reproduced that I am confident of it; any quote that rests on memory alone is labelled. WebFetch could not reach any site from this sandbox, so every check went through search-result snippets. Several quotes therefore come from secondary write-ups of talks rather than from the transcripts themselves, and they are labelled that way.

---

## 1. Summary of patterns

Across roughly forty origin stories, one dominant pattern appears, plus three important modifiers. **The dominant pattern is extraction after repeated, personal, production pain.** The creator is almost never a bystander or a theorist. They were a heavy, daily user of the previous tool, and usually they were shipping a real product on deadline when they built the new thing. Rails was pulled out of Basecamp after DHH had written PHP for about four years [S14]. Django was pulled out of the Lawrence Journal-World's sites after its developers "ditched PHP" in 2003 [S20]. Spring was the 30,000 lines of infrastructure code that Rod Johnson had accumulated from J2EE consulting and published with his 2002 book [S5]. Hibernate began as an argument with Gavin King's boss over whether to use entity beans [S9]. Maven began because every Jakarta Turbine subproject had its own slightly different Ant build file and JARs checked into CVS [S41]. Make began when Steve Johnson lost a morning to a stale object file, the same disaster Stuart Feldman had suffered the night before [quote from memory, see entry]. MapReduce generalised "hundreds of special-purpose computations" Google engineers had already written by hand [S55, wording partly unverified]. Kubernetes was explicitly framed as a decade of lessons from Borg and Omega [S58]. The pain usually had a precise, repeatable shape (the same bug twice, the same boilerplate in every project, the same configuration drift across sibling projects), and the time between first feeling it and releasing a framework was typically **two to ten years**. The first versions were small, opinionated and incomplete. They spread through a book (Spring), a screencast (Rails), a conference demo (Node, Docker) or a big internal user (Bazel, Kubernetes), not through a feature checklist.

The three modifiers matter for anyone asking whether an agent could do this. **(1) A new enabling technology usually arrives at the same moment.** The pain had been felt for years; what changed was that something new made a solution cheap. V8 (2008) made Node possible. Python type hints and ASGI made FastAPI possible. Linux cgroups and namespaces made Docker possible. The Erlang VM made Elixir possible. Cheap RAM made Spark's in-memory model viable. Java 5 annotations made EJB 3 and JUnit 4 possible. **(2) Successors are very often built by the same people who built, or deeply operated, the predecessor.** Examples: Thompson and Ritchie (Multics to Unix), Dahl (Node to Deno), Holowaychuk (Express to Koa), Valim (Rails core to Elixir), McCord (Rails to Phoenix), Google's Borg team (Borg to Omega to Kubernetes), ex-Googlers rebuilding Blaze at Twitter and Facebook. Lived experience is carried by people from tool to tool. **(3) Not everything comes from lived pain.** EJB, ASP, JSP and .NET were largely **strategic** platform moves. Flask began as an April Fools' joke, though it was a joke written by someone who had already spent three years building Werkzeug and Jinja. CORBA and the WS-\* stack were designed up front by committees and were displaced by tools extracted from experience (REST, Spring, Hibernate). The long-lived frameworks (Rails, Django, Spring) survive mainly by **absorbing** their competitors' lessons: Merb into Rails 3, South migrations into Django 1.7, and Hibernate into JPA, which then fed back into Spring's world. So "replacement" and "evolution" are two outcomes of the same felt-pain process. For a benchmark, the useful takeaway is that inventing a framework needs (a) recurring, structurally similar pain across many tasks, (b) memory of that pain, (c) awareness of a newly available capability, and (d) a judgement of taste about what to leave out.

---

## 2. Origin-story entries by lineage

### Lineage A: The dynamic web, from CGI to PHP, ASP, Servlets, JSP and Struts

#### A1. CGI (Common Gateway Interface), 1993
- **Creators:** Rob McCool at NCSA, working with others on the www-talk mailing list, for NCSA HTTPd.
- **Prior tool and pain:** Early web servers could only serve static files. There was no standard way for a server to run a program and return its output.
- **Extracted or designed:** A minimal convention designed by server implementers: environment variables in, stdout out.
- **Key idea:** Any executable can be a web page. The language did not matter, and Perl became the de facto choice. Lincoln Stein's CGI.pm (around 1995) became the standard Perl library.
- **What limited it:** It forked a new process for every request, kept no state between requests, and pushed developers into printing HTML from code. This produced two lines of response. One added **persistent processes**: FastCGI (1996), mod_perl (1996) and Java Servlets. The other added **templates that embed code in HTML**: PHP/FI, ColdFusion (1995), ASP (1996) and JSP (1998–99).

#### A2. PHP, "Personal Home Page Tools", 1994–95
- **Creator:** Rasmus Lerdorf.
- **Prior tool and duration:** Perl CGI scripts and C. The php.net history says the first version was "a simple set of Common Gateway Interface (CGI) binaries written in the C programming language," built in **1994** to track visits to his online résumé, and named "Personal Home Page Tools" [S1]. Some secondary sources say the very first version was Perl scripts, and Lerdorf's own account in *Programming PHP* describes Perl wrappers rewritten in C for performance [S2; the Perl-first detail is **[unverified]** against the primary source]. The June 1995 Usenet announcement described the tools as "a set of small tight cgi binaries written in C" [S2].
- **Pain:** Repetitive personal chores on his own home page: counting visits, handling forms and talking to a database (mSQL). Version 2, PHP/FI (Personal Home Page / Forms Interpreter), added the form handling and mSQL support [S1].
- **In his own words:** Lerdorf has said repeatedly that there was no language design. The most-quoted line, reproduced by Boing Boing in 2021 among others, is roughly: "I don't know how to stop it, there was never any intent to write a programming language … I have absolutely no idea how to write a programming language, I just kept adding the next logical step on the way" [S3]. *The original venue of that exact wording could not be pinned down; Computerworld reports a close variant, that he "didn't have a clue how to write a language" [S4].*
- **Extracted or designed:** Extracted from personal chores, bottom-up and accretive. It is the purest example of a tool that **grew** instead of being designed.
- **Key idea:** Put the logic inside the HTML page, with deployment as simple as copying a file.
- **Spread:** Cheap shared hosting (mod_php on Apache). Andi Gutmans and Zeev Suraski rewrote the engine for PHP 3 (1998) and built the Zend Engine for PHP 4 (2000). Those rewrites were themselves driven by the pain of PHP/FI's parser when building an e-commerce application [unverified detail].
- **What later limited it:** Spaghetti mixtures of SQL and HTML, inconsistent standard-library naming, and security problems (register_globals, magic quotes). Those pains produced PHP frameworks (CakePHP in 2005 explicitly copied Rails, followed by Symfony, CodeIgniter and Laravel in 2011). They also drove DHH's move from PHP to Ruby (see B1).

#### A3. ASP (Active Server Pages), 1996
- **Creator:** Microsoft, shipped with IIS 3.0.
- **Origin type:** Mostly **strategic**. It was Microsoft's server-side page technology for Windows NT and IIS, built on VBScript and COM, so that Windows developers had a reason to keep Windows on the server.
- **Key idea:** The same "code inside the page" model as PHP, tied into COM components.
- **What later limited it:** The same spaghetti problem, plus being tied to a single vendor. It was replaced by ASP.NET Web Forms in 2002 (see the Counter-examples section).

#### A4. Java Servlets, 1996–97
- **Origin:** The servlet concept is credited to James Gosling (1995). A team led by Pavani Diwanji implemented it in Sun's Java Web Server, codenamed **Jeeves**. The Servlet API debuted at JavaOne in May 1996, and Jeeves shipped in June 1997 [S70, S71]. Specification dates differ between sources, with Servlet 1.0 given as either December 1996 or June 1997 [S70].
- **Pain:** CGI's process-per-request cost, and Java's need for a place on the server.
- **Origin type:** A **platform extension** from the language vendor. It was more strategic than pain-driven, although process-per-request was a real performance problem.
- **Key idea:** A long-lived JVM handles each request as a method call on a resident object.
- **What later limited it:** HTML had to be written as `out.println` strings inside Java. That pain produced JSP.

#### A5. JSP (JavaServer Pages), 1998–99
- **Origin:** Sun. James Duncan Davidson, who wrote the reference implementation that became Tomcat, describes JSP as **Sun's answer to Microsoft's ASP** [S72, S73]. Sun announced the JSP specification in the first half of 1998 [S72].
- **Origin type:** **Strategic**, a competitive response to ASP.
- **Key idea:** Pages are compiled into servlets. The JSP 0.92 specification introduced the terms **"Model 1"** (JSP handles everything) and **"Model 2"** (a servlet acts as controller, JSP is used only for the view) [S12].
- **What later limited it:** Model 1 applications turned into scriptlet spaghetti. Model 2 was only a recommendation, so every team hand-rolled its own front controller. That repeated reinvention is the pain Struts answered.

#### A6. Apache Struts, May 2000
- **Creator:** Craig R. McClanahan, who was also deeply involved in Tomcat.
- **Prior tool and duration:** Servlets and JSP, used since about 1997–98, so roughly two to three years.
- **Pain:** There was no standard implementation of the Model 2 pattern, so every Java web team wrote its own controller servlet, dispatching and form handling. According to a summary of a talk McClanahan gave, Struts began with him **"scratching my own itch"**: he knew Java and open source, but "there was no frameworks available" [S11]. *(This is quoted from a third-party summary of his talk.)*
- **Extracted or designed:** Extracted from his own Model 2 work. He donated it to the Apache Software Foundation in **May 2000** [S12]. Struts 1.0 shipped in mid-2001, with sources split between June and July [S12].
- **Key idea:** A single `ActionServlet` front controller, `Action` classes, `ActionForm` beans, and navigation configured in `struts-config.xml`. Struts implemented the JSP spec's Model 2 [S12].
- **Spread:** It was the default Java web framework from about 2001 to 2005 and was bundled into IBM and BEA tooling.
- **What later limited it:** Action and ActionForm classes had to inherit from Struts base classes, which coupled code tightly to the framework. Configuration lived in large XML files. Code was hard to unit-test outside a container, and the threading model was awkward. Successors: WebWork (OpenSymphony), Spring MVC (2003–04), JSF (2004, for which McClanahan himself became co-specification lead, so the framework's creator moved on to designing a standard), Tapestry and Wicket. Notably, **"Struts 2" (2007) was not an evolution of Struts 1 at all but WebWork 2 rebranded.** The successor was absorbed from a competitor.

---

### Lineage B: Enterprise Java, from EJB pain to Spring, Hibernate and Spring Boot

#### B0. EJB (Enterprise JavaBeans), 1997–98: the pain-generator
- **Origin:** IBM started it (1997), and Sun published EJB 1.0 in 1998. It became the centre of J2EE (December 1999).
- **Origin type:** **Strategic and designed up front.** It was a component model meant to make Java the language for enterprise transaction processing and to sell application servers (WebLogic, WebSphere and others). It was designed by specification committee, not extracted from applications.
- **What went wrong (the lived pain that later fuelled Spring and Hibernate):** Each bean needed home and remote interfaces plus deployment descriptors. Every call was assumed to be remote. Code could not be tested without a container. Entity beans with container-managed persistence were slow and inexpressive (the N+1 remote-call problem), and the restrictions on what a bean could do were heavy. Johnson's 2002 book argued that the problem was "not in J2EE itself, but in that it is often used badly", and that many published J2EE approaches "often fail in reality, or deliver no real business value" [S8; publisher's description]. The book's chapter 2 is titled "J2EE Projects: Choices and Risks" [S8].
- **What happened next:** EJB 3.0 (JSR 220, 2006) **absorbed the insurgents' ideas**: plain Java objects (POJOs), annotations, dependency injection and the Java Persistence API (JPA), which was modelled closely on Hibernate. Gavin King sat on the expert group. This is the clearest case of a designed framework being repaired with ideas extracted from experience.

#### B1. Spring Framework, 2002 (book) to 2004 (1.0)
- **Creator:** Rod Johnson, with Juergen Hoeller and Yann Caroff as co-founders of the open-source project [S5].
- **Prior tool and duration:** J2EE and EJB, used from about 1998–99 in London consulting work. The publisher describes the book as drawing on "his experience of designing successful high-volume J2EE applications and salvaging failing projects" [S8]. That is roughly three to four years of intense J2EE consulting before the book.
- **Pain:** EJB complexity, untestability and over-engineering (see B0). The name records the mood. In his 2006 origin post, Johnson writes that Caroff suggested "Spring" partly because it "represented a fresh start after the 'winter' of traditional J2EE" [S5].
- **Extracted or designed:** **Extracted.** *Expert One-on-One J2EE Design and Development* (Wrox, November 2002) shipped with about **30,000 lines** of framework code, which the book called the "Interface21 framework." Johnson confirms the 30,000-line figure in his own post and in an InfoWorld interview [S5, S6]. He writes that the name "Interface21" was not one to draw a community. Readers on the Wrox forums, Hoeller and Caroff among them, persuaded him to open-source the code [S5].
- **Key ideas:** Inversion of Control and dependency injection. Martin Fowler named the "Dependency Injection" pattern in January 2004, partly to describe Spring and PicoContainer. Other ideas: POJOs, declarative transactions through AOP without EJB, and template classes such as JdbcTemplate that hide JDBC boilerplate and the handling of checked exceptions.
- **First version did and didn't:** 1.0 (March 2004) was a bean container plus AOP, JDBC and ORM integration, and Spring MVC. It had no annotations (XML only, because Java 5 shipped in late 2004) and no web-service or "boot" story. The second book, *J2EE Development without EJB* (Johnson and Hoeller, 2004), argued the case explicitly.
- **Spread:** The books, word of mouth among consultants, and TheServerSide.com. Interface21 (later SpringSource) was acquired by VMware in 2009.
- **What later limited it:** XML configuration sprawl ("XML hell"), large numbers of dependencies to wire together, and the need to deploy into a servlet container. Answers: annotation configuration in Spring 2.5 (2007), Java config in Spring 3 (2009), and eventually Spring Boot. **Spring evolved instead of being replaced.**

#### B2. Hibernate, 2001
- **Creator:** Gavin King, at Cirrus Technologies in Sydney.
- **Prior tool and duration:** EJB 2 entity beans, about one to two years [estimate].
- **Pain, in his own words:** "It started, in one sense, as a result of an argument, a debate I had with my boss at the time who wanted us to use entity beans and the standards." He argued that "entity beans just didn't work very well" [S9, Tech Lead Journal podcast #232]. A 2001-era interview describes Hibernate as designed to fix "the well known problems of Entity Beans" [S10].
- **Extracted or designed:** Built as an **alternative to a mandated standard**, starting from King's own project needs. Vlad Mihalcea dates the first version to **23 May 2001** [S10]. A SourceForge release of Hibernate 0.8 is reported for November 2001 [S10].
- **Key idea:** Transparent persistence of plain Java objects, using a mapping file instead of a container, plus HQL. It is a "data mapper" in Fowler's later terminology.
- **Spread:** Free, worked outside the app server, and paired naturally with Spring. JBoss hired King in 2003. Hibernate's design became **JPA** (2006), a standard extracted from an open-source tool.
- **What later limited it:** The object/relational impedance mismatch itself: lazy-loading exceptions, N+1 queries, complex session semantics and performance surprises. That fed Ted Neward's essay (D4) and the later "SQL-first" and micro-ORM movement (jOOQ, MyBatis, Dapper). King's 2024 podcast is titled "Why Developers Hate ORM (And How We're Fixing It)" [S9]. The creator is still working through his own framework's limits more than twenty years on.

#### B3. Spring Boot, 2012 (issue) to 2014 (1.0)
- **Creators:** The Pivotal Spring team, led by Phil Webb and Dave Syer.
- **Trigger:** Spring Framework issue SPR-9888, "Improved support for 'containerless' web application architectures", filed by Mike Youngstrom. He argued that the learning curve of servlet containers (web.xml, context roots) was a barrier for new developers, and proposed starting a Spring container that configures common web services from a simple `main()` method [S68]. The issue was **declined** for the Framework [S68]. The idea was taken up as a separate project, Spring Boot, released as 1.0 in April 2014.
- **Prior tool and duration:** Spring itself, since about 2004. That is roughly eight years of the community living with XML and container configuration.
- **Pain:** Too much configuration ceremony, plus competition from Rails, Grails and Dropwizard. Dropwizard (2011) was extracted by Coda Hale from Yammer's services and pioneered the self-contained "fat JAR" service [Dropwizard detail from memory]. Microservices and cloud deployment (Cloud Foundry) added pressure.
- **Extracted or designed:** Designed by the framework's own maintainers in answer to a user's articulated pain and to competitive pressure. It is evolution within a lineage.
- **Key idea:** Auto-configuration based on what is on the classpath, opinionated "starter" dependencies, an embedded Tomcat or Jetty, and production-ready metrics (Actuator).
- **What later limited it:** Startup time and memory in serverless and container settings, plus "magic" auto-configuration that is hard to debug. Responses: Quarkus (Red Hat, 2019), Micronaut (2018, from Graeme Rocher, the creator of Grails, who carried lived experience from Grails' runtime-reflection costs [unverified motive]), and Spring Native and GraalVM support in Spring Boot 3 (2022).

---

### Lineage C: The "Rails generation" of convention-driven web frameworks

#### C1. Ruby on Rails, 2004
- **Creator:** David Heinemeier Hansson (DHH), working for 37signals.
- **Prior tool and duration:** PHP for about **four years**. In a 2004 blog post DHH wrote that before Ruby he had spent about four years building PHP web applications, including some for 37signals. He also argued that maintainable object-oriented PHP was possible and that he had done it [S14, as summarised in search results]. He also had some Java exposure.
- **Pain:** In his telling, less "PHP is unbearable" and more that he wanted PHP's immediacy combined with a sophisticated object-oriented language. He said that in 2003 Ruby "looked like pseudocode" to him [S14 summary]. The deeper motive was a small team (37signals had DHH as its only programmer, working part-time) needing to ship Basecamp quickly. Jason Fried recalled initially asking why they didn't just use PHP, "since it had served them well before" [S16].
- **Extracted or designed:** The canonical **extraction**. DHH: "First there was Basecamp, and then I extracted Rails from it" [S13]. In his RailsConf 2013 keynote: "frameworks are not inventions, they're extractions" [S15, auto-caption transcript], and "just about, for sure, every single good feature I've put into Rails have come from Basecamp, or Basecamp derivative" [S15]. In an April 2005 post titled "Frameworks are Extractions", DHH quoted Tim O'Reilly: "basecamp wasn't built on top of Ruby on Rails. Rather, Ruby on Rails was extracted from basecamp" [S17]. The first pieces of Rails came together in **summer 2003** [S14 summary]. Basecamp launched in February 2004 and Rails 0.5 was released in July 2004. So the gap between product and framework was about six to twelve months, but the domain experience behind it (PHP web applications) was about four years.
- **Key ideas:** Convention over configuration, Don't Repeat Yourself (DRY), ActiveRecord (named after Fowler's 2002 pattern), scaffolding and an integrated full stack. It was a reaction against Java's XML configuration as much as against PHP's lack of structure.
- **First version did and didn't:** It had no REST conventions (added in Rails 1.2, 2006–07), no asset pipeline, no database migrations at first (added in 2005), and no plugin system.
- **Spread:** The 2005 "build a blog in 15 minutes" screencast, *Agile Web Development with Rails* (Dave Thomas and DHH, 2005), and a fight-picking marketing posture aimed at Java.
- **What later limited it:** Concurrency and performance (Twitter's widely publicised scaling troubles in 2007–08, and its partial move of backend services to Scala), monolithic coupling, and Ruby's GIL. Merb (Ezra Zygmuntowicz, 2007–08) offered modularity and speed, and **was merged into Rails 3** (announced December 2008, shipped 2010). This absorption is discussed further in section 4.
- **Evolution, not replacement:** Rails kept extracting from 37signals' products for twenty years: Turbolinks, then **Hotwire** (2020–21, extracted from the HEY email app), and **Kamal and the Solid adapters** in Rails 8 (2024), extracted from 37signals' "cloud exit". The extraction method outlived its first output. Rails' concurrency limits also produced a whole successor lineage from inside the Rails community (C6, C7).

#### C2. Django, 2003 to 2005
- **Creators:** Adrian Holovaty and Simon Willison, joined by Jacob Kaplan-Moss, at World Online (the *Lawrence Journal-World*, Lawrence, Kansas).
- **Prior tool and duration:** PHP. Holovaty had already built Lawrence.com in PHP [S18]. Willison worked there for about a year from 2003–04 [S18].
- **Pain:** Journalism deadlines on high-traffic, richly interactive sites. The Django FAQ says: "World Online, a newspaper web operation, is responsible for building intensive web applications on journalism deadlines". In fall 2003 the developers "ditched PHP and began using Python to develop its websites". While building sites such as Lawrence.com, "they began to extract a generic web development framework that let them build web applications more and more quickly" [S20]. In his 2010 history, Willison says they surveyed the available Python options, judged mod_python the best way to deploy, doubted it would stay viable, and so wrote a thin layer of their own between mod_python and their code. That layer grew into Django [S18].
- **Extracted or designed:** **Extracted** across several sites. This is close to the "rule of three": repeated newsroom applications such as elections, sports and events listings. The automatic **admin** existed because newsroom producers needed to enter content without developers.
- **Open-sourced:** July 2005. Willison's announcement: "Adrian Holovaty and I initially developed Django" [S19]. Django 1.0 shipped in September 2008. It was named after Django Reinhardt [S19].
- **Key ideas:** An ORM, automatic admin, URL configuration with regular expressions, a template language deliberately limited for designers, and "the web framework for perfectionists with deadlines".
- **What later limited it:** No schema migrations (Andrew Godwin's third-party **South** was absorbed into core as Django 1.7 migrations in 2014), no built-in REST APIs (Tom Christie's Django REST Framework, 2011, remains third-party), and no async or WebSockets (Godwin's Channels led to the ASGI standard and async views from Django 3.0 in 2019). **Django evolved by absorbing community extensions.**

#### C3. Sinatra, 2007
- **Creator:** Blake Mizerany. Heroku later supported its development [S75].
- **Pain:** According to a thoughtbot write-up of a Mizerany talk, he wrote it in **2006** while working on a high-traffic site with many POST, PUT and DELETE requests. GET requests can be cached but those cannot, so he wanted a thin, fast layer that went straight to HTTP verbs [S76]. Rails' full MVC stack was more than such services needed.
- **Extracted or designed:** Extracted from that work. First released on 9 September 2007 [S75].
- **Key idea:** A tiny DSL in which a route is a block, as in `get '/' do ... end`. It is "not an MVC framework" [S75].
- **Influence:** Very large relative to its size. It spawned the "microframework" genre: Express (Node, 2010, widely described as Sinatra-inspired), Flask, Slim, Scalatra, Spark Java and Nancy. **One-idea frameworks can spread as an idiom across languages.**

#### C4. Flask, 1 April 2010
- **Creator:** Armin Ronacher (Pocoo).
- **Prior tool and duration:** He had built **Werkzeug** (a WSGI toolkit, 2007) and **Jinja/Jinja2** (2008), and had been part of the Python web community for years. That is about three years of building the exact components Flask later combined.
- **Pain, framed as satire:** His 2011 PyCon interview says the trigger was annoyance that some microframeworks re-implemented WSGI just to claim "no dependencies" [S23]. For April Fools' Day 2010 he released **"Denied"**: a fake microframework that bundled existing libraries (Werkzeug and Jinja2) into one obfuscated file (`deny.py`), with a fake website and screencast [S22, S25]. His post-mortem reports about 10,000 screencast downloads and 50,000 site views within days [S22]. In the same post he said Denied would remain "the April's fool joke it was" and get no further attention [S22]. It didn't. He then built Flask seriously from the same parts (0.1, April 2010). His later talk was titled "Opening the Flask: How an April Fools' Joke became a Framework with Good Intentions" [S24].
- **Extracted or designed:** A recombination of his own libraries, triggered by the response to a satire. The insight was social (people wanted a tiny, explicit API) rather than technical.
- **Key ideas:** Explicit application objects, decorators for routes, context locals and a minimal core with extensions.
- **What later limited it:** It is synchronous WSGI only, with no built-in validation, typing or API schema. That pain led to FastAPI (C9) and Quart.

#### C5. Node.js, 2009
- **Creator:** Ryan Dahl.
- **Prior tool and duration:** Ruby web servers and C. He was heavily influenced by Zed Shaw's **Mongrel** (Ruby), which Dahl described as the first web server Node used [S27]. The founding observation came about seven years before his 2013 retelling, so around 2005–06: a **file upload progress bar on Flickr**. The browser had no way to ask the server how far an upload had got, because the server architecture blocked during the upload. He concluded that the site was "going about the whole process the wrong way" and "there had to be a better solution" [S26, S28, as paraphrased in coverage]. That is roughly **three to four years** between the felt pain and Node.
- **Pain:** Blocking I/O and the thread-per-connection model of mainstream servers such as Apache and IIS [S30, third-party deck]. His JSConf EU 2009 slides (8 November 2009, Berlin) opened with "evented, non-blocking I/O". They benchmarked Node at 822 requests/second against nginx at 708, thin at 85 and Mongrel at 4, while noting that nginx peaked at 4 MB of memory and Node at 60 MB [S29, S30]. *The often-repeated slide phrase "I/O needs to be done differently" could not be confirmed in this session **[unverified]**.*
- **Enabling technology:** V8 (September 2008) gave a fast JavaScript engine with no existing blocking I/O library, so JavaScript was a "clean slate" in which everything could be asynchronous. His earlier attempts in C and other languages are reported but **[unverified]**.
- **Extracted or designed:** **Designed around a single insight** (an event loop with non-blocking everything), grounded in years of fighting web-server I/O. It was not extracted from a product.
- **What later limited it, in his own words:** In "10 Things I Regret About Node.js" (JSConf EU, June 2018), Dahl listed: not sticking with Promises (he removed them in 2010), security (any script can access the network and filesystem), the GYP build system (in a summary, "probably the largest failure of Node core"), package.json and a centralised npm, node_modules, `require` without file extensions, and index.js [S31, S32]. A Node core contributor responded that the talk was a candid list of design mistakes, not an attack [S33].
- **Successor:** **Deno** (announced in that talk, 1.0 in 2020) offered secure-by-default permissions, TypeScript, URL imports and no package.json or node_modules [S31]. This is the same creator, nine years later, applying his lived regret. **Complication:** Deno 2 (October 2024) added npm and package.json compatibility, because a successor has to re-absorb the predecessor's ecosystem to survive. Bun (2022, Jarred Sumner) attacked Node from a third direction, toolchain speed [motive **unverified**].

#### C6. Express (2010) and Koa (2013)
- **Creator:** TJ Holowaychuk.
- **Origin:** A Sinatra-style router and middleware for Node (first commits 2009, broad release around 2010 [dates approximate]). Its early GitHub description called it Sinatra-inspired [from memory]. It built on Connect middleware. Express was **ported from an idiom**, not extracted from pain.
- **What limited it:** Callback-based error handling, and the "callback hell" of Node itself. Holowaychuk and the Express team built **Koa** (2013) on ES6 generators, later async/await. In 2014 Holowaychuk publicly left Node for Go in a widely read "Farewell Node.js" post, citing error handling and callbacks [from memory; exact wording **unverified**]. Express 5 shipped only in late 2024, about a decade after 4.x [from memory].

#### C7. Elixir (2011–12) and Phoenix (2014)
- **Elixir creator:** José Valim, a member of the Rails core team.
- **Pain:** Making Rails thread-safe and able to use multiple cores. Valim said the 2009 Rails "thread-safe" release came from developers wanting to use all cores. A year later he joined Rails core and found Rails was not really thread-safe, because he kept fixing threading bugs [S37, ElixirConf 2014 keynote transcript]. A history article places his growing frustration in 2010, while he was improving Rails performance on multi-core systems, and says he concluded that Ruby was not well designed for concurrency [S36]. In a 2013 podcast he said he was "already having a lot of issues with making Rails thread-safe" [S36 summary]. That is about **two to three years** of concurrency pain inside Rails.
- **Enabling technology:** The Erlang VM (BEAM) and OTP. McCord paraphrased Valim: "When he first looked into Erlang, he loved everything he saw, but hated everything he didn't see" [S34].
- **Phoenix creator:** Chris McCord, also from the Rails world.
- **Pain:** Building real-time features into Rails applications [S35]. He wrote a Rails real-time library called `sync`, and Ruby's concurrency model made it hard [the `sync`-to-Phoenix causal link is **[unverified]**; the general Rails-real-time pain is supported, S35]. Sources differ on when work began (2011 or 2013) [S34, S35]. Phoenix 1.0 shipped in August 2015.
- **Key ideas:** Rails-like productivity on BEAM, Channels (WebSockets at scale), and later **LiveView** (2018–19). LiveView came from McCord's experience that real-time single-page applications required a second, duplicated client-side application.
- **Pattern:** Two Rails insiders carried their felt limits to a new runtime. **Lived experience migrated across ecosystems.**

#### C8. Go's net/http and the "you don't need a framework" stance (2009 to the present)
- **Origin:** Go was designed at Google from 2007 by Griesemer, Pike and Thompson. Its stated motive was pain with C++ build times and complexity on Google-scale codebases, which is itself a lived-experience origin. `net/http` shipped in the standard library and Go 1.0 came out in March 2012.
- **The stance:** Go culture has long recommended plain `net/http` plus small libraries over frameworks, on the reasoning that the standard library's `http.Handler` interface is itself the framework. Early frameworks that imported other languages' idioms got pushback. Martini (2013) used reflection-based dependency injection, and its own author later questioned whether it was idiomatic Go and wrote the lighter Negroni [details **unverified**]. Routers (gorilla/mux, chi), Gin and Echo filled real gaps, chiefly method matching and path parameters.
- **Absorption:** **Go 1.22 (February 2024)** added method matching and wildcards to `ServeMux`, with patterns such as `"GET /posts/{id}"`. The Go blog said third-party frameworks "remain a fine choice" for advanced routing needs [S38, S39]. The gorilla toolkit was archived in December 2022 and later revived by new maintainers [from memory]. This is a **standard library absorbing the most common pain that frameworks addressed**, roughly twelve years after the gap was first felt.

#### C9. FastAPI, 2018
- **Creator:** Sebastián Ramírez (tiangolo).
- **Prior tool and duration:** Several years of building APIs with Flask plus plugins, Django REST Framework and others. FastAPI's documentation contains an unusually explicit, documented survey of alternatives.
- **In his own words:** On the "History, Design and Future" page, Ramírez writes that he had avoided creating a new framework for several years, first trying to cover FastAPI's features with many different frameworks, plug-ins and tools, until "there was no other option than creating something that provided all these features, taking the best ideas from previous tools, and combining them in the best way possible, using language features that weren't even available before" [S40]. He says he spent months studying the OpenAPI, JSON Schema and OAuth2 specifications before writing code, and tested editor autocompletion across the editors most Python developers use [S40]. The "Alternatives, Inspiration and Comparisons" page goes through each predecessor in turn: Django, DRF, Flask, Requests, Swagger/OpenAPI, Marshmallow, Webargs, APISpec, flask-apispec, NestJS, Falcon, Hug, Molten, APIStar, Sanic, Pydantic, Starlette and Uvicorn. For each it lists what inspired FastAPI and what was missing [S40b]. It opens by saying FastAPI would not exist without the previous work of others [S40b].
- **Enabling technologies:** Python 3.6+ type hints (PEP 484 and 526), Pydantic and ASGI/Starlette (Tom Christie, 2018). Christie's earlier APIStar was the closest predecessor.
- **Extracted or designed:** Designed **deliberately, after a documented survey**. It is not extracted from one product, but the requirements were distilled from years of plug-in assembly. **It is the closest human analogue to what an agent might do: systematic comparison followed by synthesis around a newly available language capability.**
- **Key idea:** Type hints act as the single source of truth for validation, serialisation, documentation (OpenAPI) and editor support, combined with dependency injection.

---

### Lineage D: Build tools: Make, Ant, Maven, Gradle and Bazel

#### D1. Make, 1976
- **Creator:** Stuart Feldman, Bell Labs.
- **Pain, in his own words (as quoted in Eric Raymond's *The Art of Unix Programming* [S43]; wording from memory, could not be re-verified in this session):** "Make originated with a visit from Steve Johnson (author of yacc, etc.), storming into my office, cursing the Fates that had caused him to waste a morning debugging a correct program (bug had been fixed, file hadn't been compiled, cc \*.o was therefore unaffected). As I had spent a part of the previous evening coping with the same disaster on a project I was working on, the idea of a tool to solve it came up." He adds that it began as an elaborate dependency-analyser idea, "boiled down to something much simpler," and became Make that weekend. **[Exact wording unverified; the anecdote itself is widely reported.]**
- **Duration:** The pain had been felt by both men within a single day, but against years of Unix development by hand. It is the archetype of **the same pain felt twice, by two people.**
- **The famous scar:** The tab-in-column-one rule. Feldman's account (same source, wording from memory) is that he used a simple newline-tab pattern while learning Lex, and within weeks had about a dozen users, "most of them friends", and did not want to break them. **[Wording unverified.]** It is a lesson that early adoption freezes accidents into the design.
- **What later limited it:** Portability (which led to autoconf and imake, and in 2000 to CMake, built at Kitware for the NLM's Insight Toolkit), recursive builds (Peter Miller's 1997 paper "Recursive Make Considered Harmful"), and shell-specific rules. Java's cross-platform needs were the next big break.

#### D2. Apache Ant, 1998 to 2000
- **Creator:** James Duncan Davidson, also the creator of Tomcat at Sun.
- **Prior tool and duration:** GNU Make, batch files and shell scripts, used to build Sun's servlet and JSP reference implementation (later Tomcat) across platforms during 1997–98, so about a year of acute pain.
- **Pain:** In 1998, "frustrated by his efforts to create a cross-platform build of Tomcat using the build tools of the day, Davidson threw together his own build utility on an airplane flight from Europe to the United States" [S44, O'Reilly *Ant: The Definitive Guide*]. He wanted XML build files instead of Make's shell commands and formatting rules [S44, S45].
- **Extracted or designed:** Extracted. It started as an internal part of Tomcat's build, was checked into Apache CVS with Tomcat, and was released standalone as Ant 1.1 on 19 July 2000. At some point more people knew Ant than Tomcat [S44].
- **His own retrospective:** In the preface to *Ant: The Definitive Guide*, Davidson writes that everything in Ant ("the good and the bad") is a result of the decisions made up to that point [S44b]. He is widely reported to have said there that, knowing what he later knew, he would have used a real scripting language (such as JavaScript via Rhino or Python via Jython) instead of XML [**paraphrase from memory; exact wording unverified**]. The same book has a section titled "Ant Is Not a Scripting Language" [S44b].
- **What later limited it:** XML verbosity, no dependency management (JARs checked into source control) and no conventions, so every project's build was different. That pain produced Maven, and also Ivy (2004) for dependencies.

#### D3. Apache Maven, 2002 (in Turbine) to 2004 (1.0) and 2005 (2.0)
- **Creator:** Jason van Zyl and others in Jakarta Turbine.
- **Pain, from the project's own description:** "Maven … was originally started as an attempt to simplify the build processes in the Jakarta Turbine project. There were several projects, each with their own Ant build files, that were all slightly different. JARs were checked into CVS" [S41]. The history page says it began in Jakarta Alexandria before Turbine became its first real testbed [S42].
- **Extracted or designed:** **Extracted from duplication across sibling projects**, in effect the rule of three applied to build files.
- **Key ideas:** Convention over configuration (the standard directory layout), a declarative POM, a central artifact repository with transitive dependency resolution, and a fixed lifecycle. Maven 2 (2005) was a complete rewrite after Maven 1's Jelly-scripting approach proved painful, so the creators replaced their own first design.
- **What later limited it:** Rigidity. Anything outside the lifecycle needed a custom plugin, it carried XML verbosity, and builds were slow on large projects.

#### D4. Gradle, 2007–08 to 2012 (1.0)
- **Creators:** Hans Dockter and Adam Murdoch.
- **Pain:** Gradle's company history says it began as an open-source project in 2008 and that Dockter started it "out of frustration with the available technology" [S46]. In an interview, Dockter attributes it to "the toil and frustration developers deal with each day, building and testing their software" [S47]. A secondary summary puts the critique as: Ant was verbose, Maven was rigid, and neither could handle how software was actually built [S46b; promotional source]. A 2007 "Development Ideas" document by Dockter on the Codehaus GANT wiki shows the design evolving out of the Groovy and Gant community [S46c].
- **Extracted or designed:** Designed as a synthesis: Maven's conventions plus Ant's flexibility in a real programming language (Groovy, later Kotlin). It was the "real scripting language" that Davidson had later wished Ant had used.
- **Spread:** Google chose Gradle for Android Studio's build (2013). That was a **strategic adoption** that made it mainstream, independent of its merits.
- **What later limited it:** Build-script complexity and an unstable DSL. Bruce Eckel's "The Problem with Gradle" (2021) is a well-known critique [S48]. Performance at monorepo scale was another limit, and that is the Bazel niche.

#### D5. Bazel (Blaze), around 2006 at Google, open-sourced 2015
- **Origin:** Google's internal build system for its monorepo, developed from around 2006 for speed and correctness at enormous scale. An open-source port named Bazel (an anagram of Blaze) was released in March 2015, with 1.0 in October 2019 [S49]. An engineer's 2024 account describes proposing the open-sourcing and the difficulty of untangling it from Google's monorepo [S50].
- **Pain:** Non-hermetic, non-reproducible builds and slow incremental builds across a single huge repository.
- **Extracted or designed:** Extracted from Google's infrastructure needs, then partially re-engineered for open source. Google says Bazel shares most of its code with Blaze [S49].
- **Key ideas:** Hermetic, deterministic builds, explicit dependency graphs (BUILD files), content-addressed caching, remote execution, and a restricted Python dialect (Starlark).
- **The diaspora pattern:** Engineers who had lived with Blaze at Google and missed it rebuilt it elsewhere: **Pants** (Twitter and Foursquare, around 2010–12), **Buck** (Facebook, 2013), **Please** (Thought Machine) and **Buck2** (Meta, 2023, a Rust rewrite) [names and dates from memory]. This is the clearest evidence that **lived experience of a tool travels in people's heads.** These tools were built by people suffering from *the absence* of a tool they had used before.

---

### Lineage E: Testing frameworks: SUnit, JUnit, xUnit and pytest

#### E1. SUnit (around 1989–1994) and JUnit (1997)
- **Creators:** Kent Beck (SUnit, for Smalltalk). Beck and Erich Gamma (JUnit).
- **Prior tool and duration:** Beck had used his Smalltalk testing framework in consulting since the late 1980s or early 1990s. His paper "Simple Smalltalk Testing: With Patterns" appeared in *The Smalltalk Report* in 1994. Some bibliographies date the framework to 1989 [S51, date partly **unverified**]. The motive commonly given is that Beck kept arriving at client projects with no testing discipline and wanted to leave behind a simple, repeatable way for teams to test [**paraphrase; unverified wording**].
- **The famous flight:** Fowler: "JUnit was born on a flight from Zurich to the 1997 OOPSLA in Atlanta. The first version of JUnit was built there, pair programmed, and done test first" [S51]. One account says Beck wanted to learn Java and Gamma wanted to learn Beck's Smalltalk testing framework [S51 summary]. Fowler also notes the Smalltalk work came first, while JUnit "spread the idea more" [S51].
- **Extracted or designed:** A **port of an extracted idea**: seven or more years of SUnit experience compressed into a few hours of pair programming. The flight produced the code but not the design. The design was the lived experience.
- **Key ideas:** TestCase, TestSuite, setUp/tearDown, assertion methods and the green bar. Together with Gamma's design-patterns lens (Command, Composite, Template Method), it was later documented in "JUnit: A Cook's Tour".
- **Spread:** Extreme Programming and test-driven development (TDD). The xUnit family followed: CppUnit, NUnit, and PyUnit (Steve Purcell, which became Python's `unittest` in 2.1, 2001).
- **What later limited it:** JUnit 3 required inheritance and `test*` naming, and had no parameterisation or grouping. Cédric Beust's TestNG (2004) was built from that pain and used Java 5 annotations. JUnit 4 (2006) absorbed annotations. JUnit 5 (2017) was a re-architecture funded by the "JUnit Lambda" crowdfunding campaign.

#### E2. pytest, 2003–04
- **Creator:** Holger Krekel, with PyPy contributors.
- **Prior tool and duration:** Python's `unittest`, the Java-style xUnit port. Krekel had refactored PyPy's test framework by June 2003, but it still sat on `unittest` [S52]. That is roughly one to two years of working within it.
- **Pain:** The class-and-method boilerplate of `unittest` and its `self.assertEqual` vocabulary. PyPy also needed a scalable test runner. In mid-2004 PyPy converted to a new framework called `utest`. Around September/October 2004, the `std` project was renamed `py` and `std.utest` became `py.test`, split out from PyPy [S52]. The official history says it is hard to say exactly when pytest started, and offers EuroPython 2004 as one candidate [S52].
- **Extracted or designed:** **Extracted** from the PyPy project's needs.
- **Key ideas:** Plain `assert` statements with introspective failure messages (assertion rewriting), test discovery by naming convention, fixtures through dependency injection (later), and plugins.
- **Evolution:** pytest 2.0 (2010) split from `py`. 3.0 (2016) made `pytest` the recommended command [S52]. It displaced `unittest` in practice without replacing it in the standard library.

---

### Lineage F: Data processing: MapReduce, Hadoop and Spark

#### F1. MapReduce, Google, 2004 (paper)
- **Creators:** Jeffrey Dean and Sanjay Ghemawat.
- **Prior tool and duration:** Hand-written distributed jobs on Google's clusters for about five years (around 1999–2004).
- **Pain:** The paper's introduction (wording from memory, **verify against the PDF**) says that over the past five years the authors and others at Google had implemented hundreds of special-purpose computations over raw data. The issues of parallelising the computation, distributing data and handling failures "conspire to obscure the original simple computation with large amounts of complex code". "As a reaction to this complexity, we designed a new abstraction" [S55; abstract confirmed, introduction wording **unverified** in session]. The confirmed abstract reports that "hundreds of MapReduce programs have been implemented and upwards of one thousand MapReduce jobs are executed on Google's clusters every day" [S55].
- **Extracted or designed:** **Extracted** from a large body of repeated internal code. The key insight, borrowed from functional programming's map and fold, was recognised *across* hundreds of hand-written jobs.
- **What later limited it:** Batch only, writing to disk between stages, awkward for iterative or interactive workloads, and verbose. Google itself moved to FlumeJava (2010) and Dataflow.

#### F2. Hadoop, 2005–06
- **Creators:** Doug Cutting and Mike Cafarella. Cutting had already built **Lucene** (1999) after years of search work at Xerox PARC, Apple and Excite.
- **Pain:** Their open-source web crawler **Nutch** (2002) could not scale beyond a handful of machines. When the GFS (2003) and MapReduce (2004) papers appeared, they re-implemented them in Nutch (NDFS, then MapReduce in 2005), and split Hadoop out in early 2006. Yahoo hired Cutting in 2006 and funded scale-up.
- **Extracted or designed:** Re-implementation of a published design, driven by their own scaling pain. It is the "copy what the giant described" pattern.
- **What later limited it:** The MapReduce model itself (see F3) and its single JobTracker (YARN arrived in Hadoop 2, 2012–13).

#### F3. Apache Spark, 2009
- **Creator:** Matei Zaharia, at UC Berkeley AMPLab, with Mosharaf Chowdhury, Michael Franklin, Scott Shenker, Ion Stoica and others.
- **Prior tool and duration:** Hadoop. Before Spark, Zaharia had been a **Hadoop committer** and had worked with some of Hadoop's earliest large-scale users, including Facebook [S53, S54]. He is credited with Hadoop's Fair Scheduler, built while working with Facebook [from memory]. That is about **two years** of deep Hadoop operations experience.
- **Pain:** Hadoop targeted batch computation. Spark targeted "interactive queries and iterative computation, like machine learning" [S53, O'Reilly interview]. The story "began in 2009 with a different project, Mesos": Spark was first built as a demonstration framework on top of the Mesos cluster manager [S53, S54]. ML researchers in the lab, reportedly including Netflix Prize competitors, needed to run many iterations over the same dataset, and each Hadoop iteration re-read from disk [Netflix Prize detail **unverified**].
- **Evidence from the time:** The 2010 technical report says Spark "can outperform Hadoop by 10x in iterative machine learning jobs, and can be used to interactively query a 39 GB dataset with sub-second response time" [S56]. The Mesos paper repeats the 10x figure [S57].
- **Extracted or designed:** **Designed** by a researcher with deep operational experience of the predecessor, around a precise insight: resilient distributed datasets (RDDs), meaning in-memory datasets that recover from failure by recording their lineage. It was enabled by cheaper RAM.
- **What later limited it:** JVM memory overhead, micro-batch streaming (which Flink did natively) and Python interoperability. Spark absorbed DataFrames and SQL (2015) and Structured Streaming (2016). Ray (2017, also from Berkeley) addressed general distributed Python and ML.

---

### Lineage G: Infrastructure: from Borg and dotCloud to Docker and Kubernetes

#### G1. Docker, 2013
- **Creator:** Solomon Hykes and colleagues at **dotCloud**, a platform-as-a-service (PaaS) company founded around 2008.
- **Prior tool and duration:** About five years of running a multi-language PaaS on Linux containers (LXC). Docker began as an **internal tool** of dotCloud [S59].
- **Pain:** "Works on my machine", plus the difficulty of packaging and shipping applications in many languages on shared hosts. LXC was powerful but unusable for ordinary developers.
- **Launch:** A five-minute lightning talk, "The Future of Linux Containers", at PyCon US in Santa Clara in March 2013 (sources give 15 or 21 March), cut off at the bell [S59]. dotCloud's board was reportedly hesitant about open-sourcing it [S59]. By October 2013 dotCloud had renamed itself Docker Inc. and sold the PaaS business [S59; secondary].
- **Extracted or designed:** **Extracted** from an internal tool, and then pivoted the whole company. It is a dramatic case of a framework turning out to be more valuable than the product it was extracted from.
- **Enabling technology:** Linux cgroups (2007–08) and namespaces, plus union filesystems.
- **What later limited it:** Docker solved one host. Orchestrating many hosts was the next pain (Swarm against Kubernetes), and the monolithic daemon was later split into containerd and runc under the OCI. Kubernetes removed its Docker shim in v1.24 (2022).

#### G2. Kubernetes, 2014
- **Creators:** Joe Beda, Brendan Burns and Craig McLuckie at Google, building on Borg (internal, around 2003–04) and Omega (around 2011–13).
- **Prior tool and duration:** **About a decade** of operating Borg. The canonical account is "Borg, Omega, and Kubernetes: Lessons learned from three container-management systems over a decade" (Burns, Grant, Oppenheimer, Brewer and Wilkes, *ACM Queue*, January–February 2016) [S58]. Many of Omega's innovations, including multiple schedulers, "have since been folded into Borg". Kubernetes differs in being open source, "a contrast to Borg and Omega, which were developed as purely Google-internal systems" [S58].
- **Pain turned into design:** The paper's "things to avoid" are direct records of lived Borg pain [section headings from memory; verify against the paper]. Don't make the container system manage port numbers (Borg containers shared the host's IP address, hence Kubernetes' IP-per-pod). Don't just number containers; give them labels. Be careful with ownership. Don't expose raw state.
- **Extracted or designed:** **Redesigned from lived experience**, explicitly a second- or third-generation system. It was also **strategic**: Google wanted a portable container standard that would commoditise cloud infrastructure, where AWS led. That strategic motive is often cited by its founders in interviews [paraphrase; **unverified wording**].
- **What later limited it:** Complexity and YAML sprawl. These produced Helm, operators, GitOps and the "Kubernetes is too complex" backlash (PaaS revivals, and Kamal in the Rails world).

---

### Lineage H: The root: Multics to Unix to C

#### H1. Unix, 1969
- **Creators:** Ken Thompson and Dennis Ritchie, with Doug McIlroy, Joe Ossanna and others at Bell Labs.
- **Prior tool and duration:** CTSS and Multics, from around 1965 to 1969, so roughly **four years**. Bell Labs withdrew from Multics in 1969.
- **Pain, in Ritchie's words:** Ritchie describes the Labs' growing recognition that Multics would not deliver a usable system soon. For the group's interactive computing, Multics "could not then support many users, it could support us, albeit at exorbitant cost" [S60]. What they wanted to keep after Multics ended was "not just a good environment in which to do programming, but a system around which a fellowship could form" [S60]. The name "Unix" was Brian Kernighan's "somewhat treacherous pun on 'Multics'" [S60].
- **Extracted or designed:** A **deliberate simplification** of a system the team had lived inside, built bottom-up on a spare PDP-7. It famously started from Thompson's Space Travel game port, and in the well-known story he built the kernel, shell, editor and assembler in about a month in summer 1969 [widely reported].
- **Pipes, as an example of long-incubated pain:** McIlroy's 1964 memo asked for ways of "coupling programs like garden hose" [widely quoted; memory]. Pipes were implemented in 1973, about nine years later. The "Unix philosophy" (do one thing well, compose with text streams) was written down by McIlroy only in 1978. **The philosophy was extracted after the fact from practice.**

#### H2. C, 1971–73
- **Creator:** Dennis Ritchie, evolving Thompson's B (around 1969–70), which came from Martin Richards' BCPL (1967).
- **Pain:** B was typeless and word-oriented, and could not handle the PDP-11's byte addressing efficiently. Rewriting Unix itself (done in 1973) needed a systems language. This is from Ritchie's 1993 HOPL paper "The Development of the C Language" [summarised from memory].
- **Extracted or designed:** Evolved incrementally under the pressure of one concrete project, the Unix kernel. **The language and the operating system co-evolved, each extracted from the needs of the other.**

---

### Lineage I: ORMs and the "Vietnam of computer science"

- **TopLink** (around 1994, The Object People, Smalltalk, later Java) and other early object/relational mappers. **Hibernate** (2001, B2). **ActiveRecord**: Fowler named the pattern in *Patterns of Enterprise Application Architecture* (2002), and Rails' implementation came in 2004. **SQLAlchemy** (Mike Bayer, 2005–06) explicitly chose the data-mapper pattern plus an SQL expression language, in reaction to ActiveRecord-style ORMs hiding SQL [motive from memory].
- **Ted Neward, "The Vietnam of Computer Science" (26 June 2006):** "Object/Relational Mapping is the Vietnam of Computer Science. It represents a quagmire which starts well, gets more complicated as time passes, and before long entraps its users in a commitment that has no clear demarcation point, no clear win conditions, and no clear exit strategy" [S61, S62; the wording was confirmed in substance and the "quagmire which starts well" phrase located in the essay]. Neward says he first coined the phrase at an impromptu birds-of-a-feather session. Jeff Atwood dates the coinage to late 2004 [S62]. Ned Batchelder praised the technical analysis but said "the analogy is no help" [S62].
- **Significance for this dossier:** The essay is a **theory of a recurring lived pain**. It argues the pain is structural (identity, inheritance, encapsulation and schema ownership pull in different directions), so no framework can fully remove it. Every ORM generation, from entity beans to Hibernate, ActiveRecord, LINQ to SQL and Entity Framework, then micro-ORMs (Dapper, built at Stack Overflow around 2011 because of LINQ to SQL performance [from memory]), jOOQ (SQL-first, 2009) and sqlc (generating code from SQL), is a different trade-off against the same mismatch. **Some pains produce cycles of frameworks rather than a single winner.**

---

## 3. Summary table

"Years of prior lived experience" is an estimate of how long the creator(s) had worked with the predecessor tool or problem domain before the first public release. "Strategic" means corporate or platform motives dominated.

| Framework | Year | Prior lived experience (est.) | Extracted / designed / strategic | Trigger |
|---|---|---|---|---|
| CGI | 1993 | <1 (new web) | Designed (minimal convention) | Servers could only serve static files |
| PHP Tools / PHP/FI | 1994–95 | 1–2 (Perl/C CGI) | Extracted, accretive | Personal home-page chores: visit counts, forms |
| ColdFusion | 1995 | ~1 | Designed (product) | Connecting databases to web pages easily [memory] |
| ASP | 1996 | n/a | Strategic | Windows/IIS platform competition |
| Java Servlets | 1996–97 | ~1 | Strategic and designed | CGI process cost; Java on the server |
| JSP | 1998–99 | ~2 | Strategic | "Sun's answer to ASP" |
| Struts | 2000 | 2–3 (Servlets/JSP) | Extracted | Everyone hand-rolling Model 2 controllers |
| EJB | 1998 | n/a | Strategic, designed by committee | Sell app servers; enterprise components |
| Hibernate | 2001 | 1–2 (entity beans) | Extracted / alternative | Argument with boss over entity beans |
| Spring | 2002 / 2004 | 3–4 (J2EE consulting) | Extracted (book code) | EJB complexity in failing projects |
| JPA / EJB 3 | 2006 | ~5 (EJB 2 pain) | Designed, absorbing Hibernate/Spring | Insurgent frameworks winning |
| Spring Boot | 2014 | ~8 (Spring config) | Designed in-lineage | SPR-9888 "containerless"; Dropwizard/Rails competition |
| Rails | 2004 | ~4 (PHP) | Extracted (Basecamp) | Small team shipping Basecamp fast |
| Django | 2003 / 2005 | 1–3 (PHP newsroom) | Extracted (several sites) | Journalism deadlines; repeated site patterns |
| Sinatra | 2007 | ~1–2 (Rails) | Extracted | High-traffic POST/PUT/DELETE services |
| Flask | 2010 | ~3 (Werkzeug/Jinja) | Recombination after satire | April Fools' "Denied" response |
| Node.js | 2009 | 3–4 (since the Flickr progress-bar idea) | Designed around one insight | Blocking I/O; V8 availability |
| Express | 2010 | <1 | Idiom port (Sinatra) | Node lacked routing |
| Koa | 2013 | ~3 (Express) | Designed by same team | Callback error handling |
| Elixir | 2012 | 2–3 (Rails threading) | Designed | Rails/Ruby concurrency pain |
| Phoenix | 2014 | several (Rails) | Designed | Real-time features in Rails |
| Deno | 2018 / 2020 | ~9 (Node) | Designed by same creator | "10 Things I Regret" |
| Go 1.22 ServeMux | 2024 | ~12 (net/http gap) | Absorption | Ubiquity of third-party routers |
| FastAPI | 2018 | several (Flask + plugins) | Designed after documented survey | Type hints + ASGI; plug-in sprawl |
| Make | 1976 | years (manual Unix builds) | Extracted (one weekend) | Stale object file, the same bug twice |
| Ant | 1998 / 2000 | ~1 (Tomcat builds) | Extracted | Cross-platform Tomcat build; written on a flight |
| Maven | 2002 | ~2 (Ant) | Extracted | Divergent Ant files across Turbine projects |
| Gradle | 2008 | several (Ant/Maven) | Designed synthesis | Ant verbose, Maven rigid |
| Blaze / Bazel | 2006 / 2015 | years (Make at Google) | Extracted (internal) | Monorepo scale, hermeticity |
| Buck / Pants | 2010–13 | years (Blaze, as ex-Googlers) | Re-creation from memory | Missing Blaze after leaving Google |
| SUnit | ~1989–94 | years (Smalltalk consulting) | Extracted | Clients with no testing practice [paraphrase] |
| JUnit | 1997 | ~5–8 (SUnit) | Port of extracted idea | Beck/Gamma flight to OOPSLA |
| TestNG | 2004 | several (JUnit 3) | Designed | JUnit 3 inheritance/naming limits |
| pytest | 2004 | 1–2 (unittest in PyPy) | Extracted | unittest boilerplate; PyPy needs |
| MapReduce | 2004 | ~5 (hand-written jobs) | Extracted | Hundreds of special-purpose computations |
| Hadoop | 2006 | ~4 (Nutch) + decades of search | Re-implementation | Nutch couldn't scale; Google papers |
| Spark | 2009 / 2010 | ~2 (Hadoop committer) | Designed (insight + experience) | Iterative ML/interactive queries slow |
| Docker | 2013 | ~5 (dotCloud PaaS) | Extracted (internal tool) | Packaging multi-language apps on LXC |
| Kubernetes | 2014 | ~10 (Borg/Omega) | Redesign + strategic | Borg lessons; cloud competition |
| Unix | 1969 | ~4 (CTSS/Multics) | Deliberate simplification | Multics withdrawal; wanted a "fellowship" |
| C | 1972–73 | ~3 (BCPL/B) | Evolved for one project | B couldn't handle PDP-11 bytes |
| Hotwire (Rails) | 2020–21 | ~16 (Rails) / years of SPA pain | Extracted (HEY) | Avoiding heavy SPA front ends |

Rough observations from the table: of about 43 entries, about 22 are clearly extracted or re-created from lived pain, about 12 are designed by experienced practitioners around an insight or enabling technology, about 6 are strategic, and about 3 are absorption or recombination. The median lived experience before release is roughly **three to four years**. The long tail runs to a decade (Kubernetes, Deno, Go's ServeMux, McIlroy's pipes).

---

## 4. Counter-examples and complications

### 4.1 Strategic frameworks: corporate motive over lived pain
- **EJB (1998).** Designed up front by vendors and a specification committee to create a market for application servers. It produced a decade of pain and was rescued only by absorbing Spring and Hibernate ideas in EJB 3 and JPA (2006). It is the strongest single example that **designing up front without users' lived experience can fail at great cost**. It is also the strongest example that **failure generates the pain from which the next frameworks are extracted**.
- **.NET and ASP.NET Web Forms (2002).** A strategic answer to Java, launched amid Sun's lawsuit over Microsoft's J++ implementation of Java (1997–2001). Web Forms' design deliberately carried over *desktop* experience: an event-driven, stateful page model with ViewState, so that Visual Basic 6 developers felt at home. It was lived experience from the **wrong medium**, and it leaked badly on the stateless web. Microsoft's own correction, **ASP.NET MVC** (2009, Scott Guthrie's team), was openly influenced by Rails, and ASP.NET Core (2016) was a rewrite. Strategic frameworks can recover by importing extracted ideas.
- **JSP and ASP.** Both were competitive moves (JSP was "Sun's answer to ASP" [S72]). They were useful as platforms but left a gap (Model 2 controllers, separation of concerns) that practitioners filled with Struts and others.
- **JSF (2004).** Designed by a JCP committee (co-led by McClanahan) as the "standard" component web framework. It had lasting enterprise use but never displaced practitioner frameworks, and REST and SPA architectures overtook it. [Characterisation; adoption figures not checked.]
- **Gradle on Android, and Kubernetes.** Even pain-driven tools often owe their dominance to a strategic sponsor: Google's Android build choice for Gradle, and Google's cloud strategy for Kubernetes. **Lived experience explains invention; strategy often explains adoption.**

### 4.2 Single-insight or joke origins
- **Flask** began as a joke. The joke's punchline (a tiny API over solid parts) reflected three years of the author's own toolkit work, but the trigger was social feedback, not product pain.
- **Node.js** is a single-insight framework: everything non-blocking, using a language that had no blocking libraries yet. The insight was grounded in years of server work, but the design was not extracted from an application.
- **Sinatra, and the microframeworks that copied it,** spread as an **idiom** (a route is a block), with almost no feature set. Express is an idiom port with no felt pain of its own in Node; it was imported from Ruby.
- **REST** (Roy Fielding's 2000 dissertation) is a **theory extracted after the fact** from Fielding's experience co-authoring the HTTP/1.0 and 1.1 specifications. It then displaced the **designed-up-front** SOAP/WS-\* stack, which was itself a vendor-committee product much like CORBA.

### 4.3 Designed-up-front frameworks that failed or stalled
- **CORBA** (OMG, 1991 onward). Michi Henning's "The Rise and Fall of CORBA" (*ACM Queue*, 2006) blamed design by committee, specifications without reference implementations, and complexity [from memory; not re-checked]. CORBA and DCOM pain, felt by enterprise developers through the 1990s, fed both EJB's attempted simplification and the later move to HTTP and REST.
- **Zope** (late 1990s) was an ambitious object-publishing system with a radically different mental model. Zope 3 was a ground-up redesign that split the community. Django's and Rails' more modest, extracted designs won the mainstream [characterisation].
- **Maven 1 (Jelly scripting)** and **Ant's XML-as-programming-language** were self-acknowledged design mistakes by their own communities. They were not failures of the whole tool, but they show that **even extracted tools contain designed parts that fail and are later rewritten**.
- **Meteor (2012)** was a designed-up-front full-stack JavaScript platform with an elegant real-time vision. It saw rapid enthusiasm and then marginal use [characterisation; no adoption data checked]. It is a possible "fashion" case: a compelling demo rather than lived production pain.

### 4.4 Frameworks that evolved instead of being replaced
- **Rails** absorbed Merb (Rails 3), REST (1.2), the asset pipeline (3.1), Turbolinks and Hotwire (extracted from HEY), and Kamal and the Solid adapters (Rails 8, extracted from 37signals' own move off the cloud). Its creator's extraction method continued for twenty years.
- **Django** absorbed South (migrations, 1.7), moved toward async through Channels and ASGI (3.0+), and left DRF as a blessed external project.
- **Spring** absorbed annotations (2.5), Java config (3.0), Boot (2014), reactive programming (WebFlux, 5.0, 2017) and native images (Boot 3). It turned EJB's lessons into a twenty-year platform.
- **Hibernate to JPA.** An insurgent became the standard.
- **Go's standard library** absorbed the router features of gorilla/mux and chi in 1.22.
- **JUnit** absorbed TestNG's annotations (JUnit 4) and later extension models (JUnit 5).
- **Spark** absorbed SQL and DataFrames and streaming. **Borg** absorbed Omega's innovations [S58].
- **The lesson:** when a framework's maintainers stay close to production use, as DHH at 37signals, the Spring team with its customers, and Google with Borg have, the framework evolves. Replacement tends to happen when (a) a runtime constraint cannot be fixed (Ruby concurrency led to Elixir; Node's security model led to Deno), (b) the maintainers are no longer close to the pain, or (c) an enabling technology arrives that the old design cannot use (type hints led to FastAPI; containers led to Docker).

### 4.5 Complications for the "lived experience" thesis
1. **Experience is often borrowed, not personal.** Hadoop re-implemented Google's published lessons. The Buck and Pants authors re-created the absence of Blaze. The FastAPI author distilled other frameworks' trade-offs from documentation and use. A well-documented record of *other people's* pain can partly substitute for personal pain. This is directly relevant to agents, which have read the record but not felt it.
2. **The decisive moment is often a new capability, not new pain.** Blocking I/O was painful long before 2009. V8 made Node possible. Python developers wanted typed validation long before Python 3.6. Containers existed long before Docker (FreeBSD jails, Solaris zones, LXC). The new thing was usability on top of cgroups.
3. **The first version is defined by what it omits.** Make ignored the "elaborate dependency analyser". Rails 0.5 had no REST or migrations. Sinatra had no MVC. Flask had no ORM. Node had no Promises. Taste in leaving things out is a large part of the invention, and the omissions are chosen *because* the creator knows which pains are frequent.
4. **Accidents freeze.** Make's tab, PHP's function names and Node's `node_modules` were fixed in place by early adopters. A creator's later regret (Feldman, Davidson, Dahl) is common, which is itself evidence that lived experience keeps accumulating *after* the release.
5. **Social proof and marketing.** The Rails screencast, the Docker lightning talk and Spring's books mattered as much as the code. A benchmark measuring only technical superiority would miss why frameworks win.
6. **Some pains are structural.** ORMs (the "Vietnam" problem) and build systems keep cycling, because each tool trades the same tensions differently. There is no monotone "better", which complicates any benchmark that scores a successor framework as strictly better.

### 4.6 Implications for the benchmark (brief notes for the dossier synthesiser)
- The human record suggests the minimum ingredients are: **recurrence** (the same structural pain across many tasks, as with Maven's Turbine subprojects or MapReduce's hundreds of jobs), **memory across tasks**, **a trigger** (a new capability or a forced migration), **an omission test** (the successor must be smaller or more opinionated, not just larger), and **validation on held-out tasks** (as Rails was validated on Ta-da List and Backpack after Basecamp).
- Natural evaluation signals that appear in these stories: lines of boilerplate removed per task (JdbcTemplate, ActiveRecord), configuration surface reduced (Maven conventions, Spring Boot auto-configuration), bugs of a specific class removed (Make's stale objects), iteration latency (Spark's 10x on iterative jobs [S56]), and whether others *adopt* the abstraction unprompted.

---

## 5. Sources

Numbered sources were found or confirmed in search results during this session (2026-12-12). Several are secondary write-ups of primary talks or posts, as noted in the text.

- [S1] PHP Manual, "History of PHP". https://www.php.net/manual/en/history.php.php
- [S2] Lerdorf and Tatroe, *Programming PHP* (O'Reilly), ch. 1.2 "A Brief History of PHP" (quotes the 1995 Usenet announcement). https://oreilly.com/library/view/programming-php/1565926102/ch01s02.html
- [S3] Boing Boing (2021), on Lerdorf's quotes about not being a "real programmer". https://boingboing.net/2021/10/11/the-renowned-programmer-who-created-php-hates-programming-and-said-hes-not-a-real-programmer.html
- [S4] Computerworld, "PHP creator praises language's modest start". https://www.computerworld.com/article/1534282/php-creator-praises-language-s-modest-start.html
- [S5] Rod Johnson, "Spring Framework: The Origins of a Project and a Name", Spring blog, 9 Nov 2006. https://spring.io/blog/2006/11/09/spring-framework-the-origins-of-a-project-and-a-name/
- [S6] InfoWorld (Paul Krill), interview with Rod Johnson on the state of Java. https://www.infoworld.com/article/2169847/state-of-java-perspectives-offered-by-spring-framework-author.html
- [S7] Springer/Apress chapter "Spring Basics" (Interface21 naming). https://rd.springer.com/chapter/10.1007/978-1-4842-0268-5_2
- [S8] Wiley product page and O'Reilly front matter for *Expert One-on-One J2EE Design and Development*. https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0764543857.html ; https://www.oreilly.com/library/view/expert-one-on-onetm-j2eetm/9780764558313/pr02.html
- [S9] Tech Lead Journal #232, "Hibernate Creator on Why Developers Hate ORM (And How We're Fixing It) – Gavin King". https://techleadjournal.dev/episodes/232/
- [S10] Vlad Mihalcea, "20 years of Hibernate". https://vladmihalcea.com/20-years-of-hibernate/ ; Java Performance Tuning interview with Gavin King. https://www.javaperformancetuning.com/news/interview041.shtml ; Artima interview. https://www.artima.com/lejava/articles/gavin_king_hibernateP.html
- [S11] AWS News Blog, Amazon DevCon notes on Craig McClanahan's talk ("scratching my own itch"). https://aws.amazon.com/blogs/aws/amazon_devcon_c
- [S12] Apache Struts 1 user guide introduction (May 2000 launch; Model 2). https://apache.googlesource.com/struts1/+/refs/tags/STRUTS_1_2_9/doc/userGuide/introduction.xml ; Wikipedia, "JSP model 2 architecture". https://www.wikipedia.com/wiki/JSP_model_2_architecture ; Computerwoche "QuickStudy: Struts". https://www.computerwoche.de/a/amp/quickstudy-struts,576927
- [S13] Red Gate Simple Talk, "David Heinemeier Hansson: Geek of the Week". https://www.red-gate.com/simple-talk/opinion/geek-of-the-week/david-heinemeier-hansson-geek-of-the-week/
- [S14] The Next Web, "The Ruby on Rails origin story" (31 Jan 2024), and search summaries of DHH's 2004 blog post on PHP. https://thenextweb.com/news/the-ruby-on-rails-origin-story
- [S15] DHH, RailsConf 2013 keynote "Patterns of Basecamp's Application Architecture", auto-caption transcript. https://amara.org/subtitles/w4GtAntp55J1/en/1/download/Rails%20Conf%202013%20Patterns%20of%20Basecamps%20Application%20Architecture%20by%20David%20Heinemeier%20Hansson.en.txt
- [S16] Rails blog, "The story behind Rails at O'Reilly" (Jason Fried with Marc Hedlund), 11 Mar 2005. https://rubyonrails.org/2005/3/11/the-story-behind-rails-at-oreilly
- [S17] DHH, "Frameworks are Extractions" (quoting Tim O'Reilly), dhh.dk. https://dhh.dk/arc/000448.html
- [S18] Simon Willison, "What is the history of the Django web framework?" (2010). https://simonwillison.net/2010/Aug/24/what-is-the-history/
- [S19] Simon Willison, "Introducing Django" (17 Jul 2005). https://simonwillison.net/2005/jul/17/django/
- [S20] Django documentation, FAQ: General (v3.2 and current). https://docs.djangoproject.com/en/3.2/faq/general/
- [S22] Armin Ronacher, "April 1st Post Mortem" (3 Apr 2010). https://lucumr.pocoo.org/2010/4/3/april-1st-post-mortem/
- [S23] PyCon 2011 interview: Armin Ronacher, "Opening the Flask". https://us.pycon.org/2011/blog/2011/02/10/pycon-2011-interview-armin-ronacher-opening-flask/
- [S24] Armin Ronacher, "Opening the Flask" slides. https://speakerdeck.com/mitsuhiko/opening-the-flask
- [S25] Linux Magazine (2014), "Exploring the Flask web framework in Python". https://www.linux-magazine.com/Issues/2014/169/Flask
- [S26] SiliconANGLE, "The birth of Node: where did it come from? Creator Ryan Dahl shares the history" (1 Apr 2013). https://siliconangle.com/2013/04/01/the-birth-of-node-where-did-it-come-from-creator-ryan-dahl-shares-the-history/
- [S27] Wikipedia, "Mongrel (web server)" (citing Dahl's 2011 "History of Node.js" talk). https://en.wikipedia.org/wiki/Mongrel_(web_server)
- [S28] Elegant Code, "Solving the upload progress bar problem – The History of Node.js". https://blog.elegantcode.com/?p=4831
- [S29] Ryan Dahl, JSConf EU 2009 slides. https://tinyclouds.org/jsconf.pdf
- [S30] Notes on Dahl's JSConf EU 2009 talk. https://halyph.github.io/wiki/Lang-JS/talks/2009_node_js_jsconf_eu
- [S31] Notes on "10 Things I Regret About Node.js" (JSConf EU 2018). https://halyph.github.io/wiki/Lang-JS/talks/2018_10-things-i-regret-about-nodejs ; DEV summary. https://dev.to/nickytonline/10-things-i-regret-about-nodejs-14m3
- [S32] Changelog news item, "10 things Ryan Dahl regrets about Node.js". https://changelog.com/news/Lk6n
- [S33] Rich Trott, "A Response To 'Design Mistakes in Node'". https://medium.com/@Trott/a-response-to-design-mistakes-in-node-dcf3f7051f86
- [S34] The Changelog #147, "Elixir and Phoenix with Chris McCord". https://changelog.com/147
- [S35] Toptal, "Phoenix: a Rails-like framework for modern web apps on Elixir". https://www.toptal.com/developers/elixir/phoenix-rails-like-framework-web-apps
- [S36] Welcome to the Jungle, "A Brief History of Erlang and Elixir". https://www.welcometothejungle.com/en/articles/history-erlang-elixir ; DockYard, "All For Reliability: Reflections on the Erlang Thesis". https://dockyard.com/blog/2018/07/18/all-for-reliability-reflections-on-the-erlang-thesis
- [S37] José Valim, ElixirConf 2014 keynote, auto-caption transcript. https://amara.org/subtitles/CUlkWmo44Yls/en/4/download/Elixir%20Conf%202014%20-%20Keynote%20Elixir%20by%20Jose%20Valim.en.txt
- [S38] The Go Blog, "Routing Enhancements for Go 1.22". https://go.dev/blog/routing-enhancements
- [S39] Eli Bendersky, "Better HTTP server routing in Go 1.22". https://eli.thegreenplace.net/2023/better-http-server-routing-in-go-122/
- [S40] FastAPI docs, "History, Design and Future". https://fastapi.tiangolo.com/history-design-future/
- [S40b] FastAPI docs, "Alternatives, Inspiration and Comparisons". https://fastapi.tiangolo.com/alternatives/ ; Real Python interview with Sebastián Ramírez. https://realpython.com/interview-sebastian-ramirez/
- [S41] Apache Maven, "What is Maven?". https://maven.apache.org/what-is-maven
- [S42] Apache Maven, "History of Maven". https://maven.apache.org/background/history-of-maven.html
- [S43] Eric S. Raymond, *The Art of Unix Programming* (Feldman's account of Make's origin; could not be fetched in session). https://www.catb.org/esr/writings/taoup/html/
- [S44] *Ant: The Definitive Guide*, 2nd ed., ch. 1 (Ant's origin on a flight from Europe). https://www.oreilly.com/library/view/ant-the-definitive/0596006098/ch01.html
- [S44b] *Ant: The Definitive Guide*, 1st ed., preface by James Duncan Davidson; section "Ant Is Not a Scripting Language". https://www.oreilly.com/library/view/ant-the-definitive/0596001843/pr01.html ; https://www.oreilly.com/library/view/ant-the-definitive/0596001843/ch03s05.html
- [S45] Wikipedia, "Apache Ant". https://en.wikipedia.org/wiki/Apache_Ant
- [S46] Gradle, "Our story". https://gradle.com/our-story
- [S46b] No Fluff Just Stuff speaker biography of Hans Dockter (promotional). https://nofluffjuststuff.com/conference/speaker/hans_dockter
- [S46c] Gradle user mailing list archive referencing the 2007 "Development Ideas" document. https://www.mail-archive.com/user@gradle.codehaus.org/msg04012.html
- [S47] Pulse 2.0, interview with Hans Dockter. https://pulse2.com/gradle-profile-hans-dockter-interview/
- [S48] Bruce Eckel, "The Problem with Gradle" (2021). https://bruceeckel.com/2021/01/02/the-problem-with-gradle/
- [S49] Wikipedia, "Bazel (software)". https://en.wikipedia.org/wiki/Bazel_(software)
- [S50] EngFlow blog, "Birth of the Bazel" (1 Oct 2024). https://blog.engflow.com/2024/10/01/birth-of-the-bazel/
- [S51] Martin Fowler, "Xunit" (bliki). https://martinfowler.com/bliki/Xunit.html ; Wikipedia, "Kent Beck". https://www.wikipedia.org/wiki/Kent_Beck
- [S52] pytest documentation, "History". https://docs.pytest.org/en/7.1.x/history.html
- [S53] O'Reilly Radar podcast, "Apache Spark's journey from academia to industry". https://oreilly.com/radar/podcast/apache-sparks-journey-from-academia-to-industry
- [S54] Matei Zaharia homepage and CV. https://people.csail.mit.edu/matei/
- [S55] Dean and Ghemawat, "MapReduce: Simplified Data Processing on Large Clusters" (OSDI 2004). https://research.google/pubs/pub62/
- [S56] Zaharia et al., "Spark: Cluster Computing with Working Sets", UC Berkeley tech report EECS-2010-53. https://www2.eecs.berkeley.edu/Pubs/TechRpts/2010/EECS-2010-53.html
- [S57] Hindman et al., "Mesos: A Platform for Fine-Grained Resource Sharing in the Data Center" (NSDI 2011). https://people.csail.mit.edu/matei/papers/2011/nsdi_mesos.pdf
- [S58] Burns, Grant, Oppenheimer, Brewer and Wilkes, "Borg, Omega, and Kubernetes", *ACM Queue* 14(1), 2016. https://queue.acm.org/detail.cfm?ID=2898444
- [S59] Business Insider, "How an awful, misspelled presentation launched the most important startup you've never heard of". https://www.businessinsider.in/how-an-awful-misspelled-presentation-launched-the-most-important-startup-youve-never-heard-of/articleshow/45168107.cms ; Changelog, "Docker from dotCloud is now open source". https://changelog.com/news/qjj ; Kubelist Podcast ep. 36, "The Docker Story with Solomon Hykes". https://heavybit.com/library/podcasts/the-kubelist-podcast/ep-36-the-docker-story-with-solomon-hykes
- [S60] Dennis M. Ritchie, "The Evolution of the Unix Time-sharing System" (1979/1984). https://www.nokia.com/bell-labs/about/dennis-m-ritchie/hist.html
- [S61] Ted Neward, "The Vietnam of Computer Science" (June 2006, ODBMS.org reprint). https://www.odbms.org/wp-content/uploads/2013/11/031.01-Neward-The-Vietnam-of-Computer-Science-June-2006.pdf
- [S62] Jeff Atwood, "Object-Relational Mapping is the Vietnam of Computer Science", Coding Horror. https://blog.codinghorror.com/object-relational-mapping-is-the-vietnam-of-computer-science/ ; Ned Batchelder, "The Vietnam of computer science". https://nedbatchelder.com/blog/200606/the_vietnam_of_computer_science
- [S68] Spring Framework issue #14521 (SPR-9888), "Improved support for 'containerless' web application architectures". https://github.com/spring-projects/spring-framework/issues/14521
- [S70] Wikipedia, "Jakarta Servlet". https://en.wikipedia.org/wiki/Jakarta_Servlet
- [S71] Tomitribe, "Servlets and Tomcat: 23 years and counting". https://tomitribe.com/blog/servlets-and-tomcat-23-years-and-counting/
- [S72] O'Reilly, *Tomcat: The Definitive Guide*, "Where Did Tomcat Come From?". https://oreilly.com/library/view/tomcat-the-definitive/9780596101060/ch01s05.html
- [S73] James Duncan Davidson, "Tomcat's origin story". https://duncan.dev/tomcat
- [S75] Wikipedia, "Sinatra (software)", and sinatrarb.com "About". https://en.wikipedia.org/wiki/Sinatra_(software) ; https://sinatrarb.com/about ; InfoQ, "Sinatra 1.0". https://www.infoq.com/news/2010/04/sinatra-10
- [S76] thoughtbot, "Sinatra at Boston.rb, part 1". https://thoughtbot.com/blog/sinatra-at-boston-rb-part-1

**Items stated from training knowledge without a session-verified source** (for the synthesiser to treat with care): the exact Feldman Make quotes; Davidson's "real scripting language" regret wording; the intro wording of the MapReduce paper; the Borg/Kubernetes "things to avoid" section headings; McIlroy's 1964 "garden hose" memo wording; Express's "Sinatra-inspired" tagline and dates; Holowaychuk's "Farewell Node.js"; Martini/Negroni; gorilla's archival and revival; Dropwizard's origin; Dapper's origin; the Netflix Prize link to Spark; the `sync` gem link to Phoenix; the CORBA and Zope characterisations; Micronaut's motive; Bun's motive; Beck's consulting motive for SUnit.
