[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Design-first AI workflow and why implementation details still escape it
**In one sentence:** Even with a firm upfront design, LLMs silently undermine it with awkward implementation details and creative hacks, so commenters argue you must direct architecture, babysit, and review code and comments — while disagreeing whether design-level understanding is enough or you must also know the lower levels, use verifiable specs, or let the AI design beyond you.
## Key points
- openasocket reports that even with a very firm design and an explicit alternative, the LLM claims it implemented the design while data structures and signatures look fine but the implementation body awkwardly does something totally different.
- koyote, stingraycharles, Shorel, and rdrsss argue the only workable mitigation is directing architecture upfront (specs → tech spec → testing → validation → roadmap), staying involved, correcting mistakes, and reviewing LLM code and comments, with rdrsss spending hours on specs and not letting the LLM design or ideate.
- frigg, websap, aflag, culopatin, and juliendorra counter that high-level design does not spare you from lower levels: most work is incremental features and bug fixes, real bugs live inside the abstraction (e.g. a query left outside a transaction, two queries instead of one, out-of-order events), and surface-level understanding leaves no one knowing how the code works underneath.
- apinstein, roomey, and red_hare debate design artifacts: reviewing rendered PlantUML diagrams, flowcharts, UML sequences, and component docs before code, a hoped-for shared interactive whiteboard, and whether English/Markdown is too ambiguous so a missing AI dialect is needed, plus whether design docs alone let a reader understand code or require an agent to explain/decompile it back up.
- jedberg frames AI work as principal-engineer work where everyone designs, the AI implements like junior engineers, and you review without ever understanding all details, while SftwareRenderer urges juniors to still build pet projects manually to learn where to ask for details.
- Silhouette, crabmusket, solidasparagus, and krial dispute the compiler analogy: compilers follow well-defined deterministic specifications and can be debugged, whereas LLMs produce far more frequent incorrect outputs (Silhouette: more bad LLM outputs in the past week than compiler bugs in an entire career), cannot be debugged except by re-asking, and are only reliable when fed fully fleshed-out specifications with verifiable outcomes.
- threethirtytwo versus datsci_est_2015 plus jlawrence6809 and greatvaluebrand debate limits: threethirtytwo says restricting AI to only your design wastes its ability to solve beyond your ability (e.g. N64 emulator, Navier-Stokes-level complexity) and you can verify by using the machine like a phone or car, while datsci_est_2015 argues finite compute versus limitless ignorance/stupidity caps this, jlawrence6809 says 99% of software is a ball of mud anyway, and greatvaluebrand prefers cheap AI slop now over artisan code at thousands of times higher cost.
---
## openasocket's complaint: signatures look right, bodies do not
**Covers:** openasocket9 days ago | parent |

| Claim | Detail |
|---|---|
| Firm design still undermined | "even with a very firm design an LLM will undermine it in the details" |
| Failure mechanism | Told not to do X and given a complete alternative, it says it implemented it as written; "if you just look at the data structures and function signatures things look fine" but "you look at the actual implementation details and it will try in some awkward way to implement things totally differently" |

Verbatim:

> "It will be convinced there is a particular way to do something, I will tell it not to do that and give it a complete alternative, and it will say it implemented it as written."

## Agreement: direct architecture, babysit, review everything
**Covers:** koyote, stingraycharles, mentos, Shorel, rdrsss, fercircularbuf, j451 comments

- koyote: "This is the only way to work with AI and ensure your code is still (somewhat) maintainable in a year+." Mechanism: "AI just gets dumber and slower the worse (larger + inconsistent) the code base gets (just like us humans do)" and with AI "you can get to the point where the code base is an unmaintainable legacy mess in a fraction of the time."
- stingraycharles: "it all comes down to more babysitting and being more involved with the actual architecture, correcting stupid mistakes, and reviewing the code (and comments!) the LLM leaves behind." Notes iterative development still works and "Sometimes you do need to see how things are implemented before you know that a design doesn't work."
- mentos: "I let the LLM work inside a framework that I made," arrived at only after "trial and error with an LLM showed me the shape of the problem."
- Shorel: "I have very particular ideas about how everything must work," tech stack, algorithms, and abstractions "Almost everything is different to what the AI would do if left to its own devices"; often patches code manually before giving up to AI; "Anything else leads to insanity."
- rdrsss: "I spend hours working on specs, project requirements -> tech spec -> testing -> validation -> roadmap. Making sure to capture intent and constraints. And then i let an llm orchestration have at it." Does not let the LLM design or ideate, only runs validation on own assumptions; feels like doing "way more 'software engineering' now than ever."
- fercircularbuf: "Spending time upfront designing is sound advice for any software engineer. LLMs can also save time here as well, if you're disciplined enough to not proceed until the design is polished."
- j451: "Agreed, otherwise the risk is receiving the average of what LLMs think are best practice."

## Rebuttal: design-level knowledge is not code understanding
**Covers:** frigg, websap, aflag, culopatin, juliendorra, wahnfrieden, tmoertel, __alexs comments

- frigg: most work is not greenfield but "delivering smaller features in incremental ways or fixing bugs"; high-level plan "still does not spare you from knowing (or not) how lower levels work, which is OP's original complaint"; "you don't read or review the code produced in detail, you just know the high level design."
- websap (over a decade of experience): rarely found an ASAP incident bug caused by poor abstraction; "The bugs are usually the actual code inside the abstraction which you are most definitely handing over to LLMs and losing context over."
- aflag: "llms are very good at creative hacks that undermine the whole design. I've caught it on the act multiple times." Result: "understandable at the surface level, but underneath I don't really know how it's doing it"; "When you're an engineer and you don't know how. It means no one knows."
- culopatin: "sometimes there are little bugs everywhere," e.g. "the implementation left a query outside a transaction and made two instead of one" or "a sequence of events is out of order and it matters. And you don't see that while abstracted away."
- juliendorra: "Understanding the plan is not understanding how the code exactly works."
- wahnfrieden: in OP's role at Meta, insisting on upfront UML would get you "disciplined or fired for taking too long," and you inherit colleagues' code shipped without UML.
- tmoertel asks how the design-first approach proves security, e.g. showing code "isn't riddled with XSS or other injection vulnerabilities."
- __alexs: "You've just decided that your level of abstraction is better than someone elses but where's the evidence it's actually better?"

## Design artifacts: what lives at the design level
**Covers:** red_hare, apinstein, roomey, forestry, herdrick comments

| Proposal | Detail |
|---|---|
| red_hare | Transition "Assembly to C" style: from "code to design of code"; asks what artifacts live there — design docs, standardized, readable without decompiling via agent |
| apinstein | Reviews "plans w rendered diagrams. Data structures, flowcharts, uml sequences, and component architecture docs"; making AI look at PlantUML plus rendering before presenting yields "much more legible designs"; peak would be "a shared interactive whiteboard w the ai during design" |
| roomey | Hand-wrote bootstrap MD in English for greenfield; asks what language to design in, whether UML is used, suspects English is unclear and "a missing language (abstraction) here ... Perhaps an AI dialect?" |
| forestry | Designs "for longevity but it can still type, search, and debug faster than we can" |
| herdrick / sroerick | Best way to get a good design is to talk it out with the LLM; sroerick adds LLM "still needs a lot of back and forth" but once aligned "it genuinely is better at it than me" |

## Principal-engineer analogy and pet-project advice
**Covers:** jedberg, SftwareRenderer, Silhouette exchange

- jedberg (Principal Engineer): sometimes PEs design and juniors implement, sometimes PEs inherit junior-built systems and must quickly grasp design plus details; "With AI, everyone now gets to act like a PE. Your job is to design, the AI builds like the junior engineers. Then you review their work. You may never understand the details, and that's ok, as long as you know the main ideas and where to ask for the details (in this case the LLM instead of a human)."
- SftwareRenderer: juniors should still "build a pet project manually. Primarily to develop the skill to know 'where to ask for the details'" and to build confidence to defend or dismantle a strategy.
- jedberg reply asks whether manual coding is like running a home lab (still useful) versus coding in assembly to understand the compiler (no longer needed): "Will it matter if you understand in a few years?"
- Silhouette reply: does not routinely code assembly but can read it and has used it to diagnose performance problems including bugs in popular compilers; rejects LLM-as-compiler comparison because compilers follow "well-defined specifications," are deterministic, and can be reasoned about or debugged, which "None of this is true for LLMs."

## Compiler determinism and debuggability dispute
**Covers:** solidasparagus, krial, littlecranky67, crabmusket, Silhouette exchanges

- solidasparagus: "How does it differ other than that people aren't currently choosing to write clear, well-defined high-level specs and feeding that into their agent?"; "Determinism is unimportant, likelihood of correctness is what matters. Plus agents are deterministic, no?"; "When I actually write fully fleshed out specifications and have the LLM handle the implementation, I rarely encounter bugs"; "I don't think I've seen a Sol 5.6 or later model fail at a task with a verifiable outcome."
- krial: "Their behaviour is deterministic — This isn't true for LLM generated code!"
- Silhouette: "I have seen more incorrect outputs from LLMs in the past week than I have seen incorrect outputs due to compiler bugs in my entire career. And without determinism there is no way to be sure that ratio will ever change."
- crabmusket: "You can debug a compiler. If an LLM writes code you don't like, how would you debug that? You wouldn't. You'd just ask again and hope it does a better job."
- littlecranky67: "Reproducible builds are possible, but - depending on your stack - not easy to achieve."

## Let AI design beyond you versus cost, rot, and stupidity limits
**Covers:** threethirtytwo, datsci_est_2015, binarin, cosmodust, jlawrence6809, greatvaluebrand, pftburger exchanges

| Voice | Claim with numbers/mechanisms |
|---|---|
| threethirtytwo | LLM "can often design thing superior to anything you can do"; limiting to only-your-design cuts off leverage; strategy was true 3–4 months ago but "Right now it's no longer true"; cites Navier-Stokes-level complexity requiring years of study; "ask it something beyond your intrinsic knowledge base. It can produce a working machine ... but you won't be able to understand it," verified by use like a smartphone/car; example prompt: "Hey LLM write an emulator for this Zelda n64 game" |
| datsci_est_2015 | "Compute is finite but human stupidity is limitless"; AI spends full capacity on stupid requests; failure leaves you unable to tell if prompt, context, or impossibility is the cause; limit example: "Claude build me a nuclear fusion reactor" |
| cosmodust | "LLM like Fable can design things better then 80-90% of the programmers which is more then good enough for most cases" |
| jlawrence6809 | "99% of software out there is a huge ball of mud even if the senior/architect ... started out by building it with the sexiest abstractions. Things just tend to rot and complexify." |
| greatvaluebrand | Most daily niche software "does not need to be particularly good"; prefers "AI slop that I can get now for a few tens of dollars" over "expertly crafted by a true artisan for thousands of times higher cost" |
| pftburger | Coding is one small aspect; LLMs remove the constraint of buffering the system in mind so you prompt from intuition; "If you don't get to the beat of the system your interaction with it will be jarring"; built a skill for voice-narrated walkthroughs, demo at https://theronburger.github.io/review-story/ |

**Covers:** Reply thread starting from openasocket comment on AI-code review workflow (chunk 04-openasocket9-days-ago-parent).
