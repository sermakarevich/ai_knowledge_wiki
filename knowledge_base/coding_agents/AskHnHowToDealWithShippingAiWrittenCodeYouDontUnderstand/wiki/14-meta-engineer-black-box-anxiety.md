[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Meta Engineer Black-Box Anxiety
**In one sentence:** Reactors split between condemning shipping AI-written code you don't understand as negligent and unprofessional, and normalizing it as another abstraction layer to be managed with architecture, tooling, verification, and selective understanding.
## Key points
- The dominant "you don't" position holds that knowingly shipping code you don't understand is grossly negligent with real-world harm, debases engineering, and forfeits the title of engineer.
- Ownership is framed as non-delegable: you cannot fire the AI agent when incidents force late-night fixes, so the human merger remains accountable and must justify agent choices.
- An older-rules camp prescribes architecture docs with approved deviations, consistency across modules, no clever code, true smallest-unit testing, and letting risky PRs sit for a couple of days with repeated poking.
- A normalization camp compares current black-boxing to the assembly-to-C switch and ORMs/ActiveRecord, arguing non-mission-critical code can be delegated while critical paths get contracts, tests, and verification.
- Formal-verification advocates propose proving relevant post-conditions, using TLA+ or Lean models, defining invariants/outcomes first, and only shipping un-understood code with a proof of correctness.
- A tooling camp proposes coping via review aids: interactive architecture diagrams, Theseus PR explanations, agent-squad reviewer/QA/CTO agents, runtime observability/alerting, dependency/vulnerability burndown artifacts, and docs-as-spec folders that could rebuild the system.
- Career anxiety runs through the thread: one commenter claims only ~30% will keep rebranded lower-paid maintenance jobs, another reports 13 years made meaningless and regional salaries slashed in half over two years, making blue-collar work easier for juniors to get.
---
## Opening jibe and "pure insanity" framing
**Covers:** chunk lines 1–10

The chunk opens with a jibe at the originating anecdote:

> "An engineer from Meta not knowing what they're doing is exactly how I imagined engineers at Meta. Thank you for confirming it's an actual reality."

followed by:

> "On the other hand, not even surprised anymore most people even try to provide serious answers to this. Welcome to the pure insanity."

A forward-looking reply predicts:

> "I'm calling it: the next (or soon-to-be-next) step forward is finding ways to understand AI-written code. For now, you can ask a frontier LLM, they've become much better at avoiding hallucinations." — armchairhacker

## The absolutist "you don't" bloc
**Covers:** chunk lines 15–25, 45–64, 240–250, 448–460

| Commenter | Verbatim position |
|---|---|
| majorchord | "That's the neat part, you don't. Or at least, I don't think people should. To me this completely goes against the whole point of engineering. IMO If you don't understand the code, then you're just a manager now. Soon your salary may also reflect as such, assuming you get to keep your job." |
| jacquesm | "You don't. If you do then please stop calling yourself an engineer because no self respecting engineer would ever sign off on something they don't understand." |
| netburst | "It's simple: you don't. You slow down. It's essential to understand what you ship, before you ship, as there are real world consequences for not doing so, ranging from wasting the time and energy of yourself and others, up to failures which cause a great deal of harm to people and the world. To knowingly ship code you don't understand is grossly negligent, regardless of how common it becomes." |
| archagon | "Don't. By doing so, you debase your own profession." |
| m4rtink | "Just don't - simple as that." |
| peterbower | "I don't. I understand it, and if there's anything I don't, I ask it about it and research until I do." |
| vips7L | "You don't? You have a responsibility to understand it. If you don't. You rewrite it until you do." |

Other short refusals in the same vein:

- "Bin it and start again but this time without AI." — 60317699
- "Write it in a theorem prover! No really!" — ggleason
- "I don't use AI for writing code, so I don't have to deal with it in the first place :)" — spacechild1
- "You just stop caring. Everyone else did about three months ago. Time to find something new to care about." — ramesh31, countered by bigstrat2003: "The only people who stopped caring are the people bad at their jobs. Most of us actually still care and put the effort in."

## Ownership, accountability, and selective understanding
**Covers:** chunk lines 127–144

| Commenter | Claim |
|---|---|
| willio58 | "Flat-out, you _need_ to understand the code you're merging. If you don't, ownership then lands on whatever AI agent you're using. Ultimately, you can't fire the AI agent in the same way you can fire the person at the driver seat when shit hits the fan and they've consistently caused incidents that force people to work late hours to resolve it." |
| xinu2020 (reply to willio58) | Adds nuance: "you have to pick what is important to understand and what you can delegate; not all code is mission-critical. In any case at the end you're the owner/accountable so you need to justify your and your agent choices." |
| jdthedisciple | "At the end of the day it's really about developing a feel for it: You will know intuitively if it's worth taking a closer look or if u can safely close your eyes and just commit it right away. I usually know which meta questions are crucial to clarify with colleagues and where to check the code punctually." Also: "Tbh if it's really crucial I let the PR sit there for a while and sleep over it, poking at it every now and then over the course of a cple days, until I'm comfy w it" |
| 8note / icedchai | "if you have to maintain it, you will still have to get an understanding of it when it breaks. not understanding the detail is quite similar to a coworker writing the code and another coworker approving and merging the changes." — 8note; reply: "If your plan is to have AI maintain it, you really don't. Honestly I hate being forced into this position. I want to understand it." — icedchai |

## Old rules: architecture, consistency, and boundaries
**Covers:** chunk lines 92–125

- kalabrium: "Creating rigid boundaries is the key. You can create the architecture doc along which the code can be built and any deviations needs to be approved first."
- hungryhobbit, citing another HN post: "Brain / AI / Brain / You start the thinking, you tell Claude what to do, you think about what it built. It's that simple."
- exabrial — "The same rules from 10-20 years ago: have an architecture / Be consistent. All parts of the app should look like all other parts of the app. / Dont allow clever code / break things into modules / do true unit testing, meaning test the smallest unit of code possible."

## Normalization as another abstraction layer
**Covers:** chunk lines 87–90, 208–218, 262–270, 310–345, 360–368

| Commenter | Abstraction / acceptance argument |
|---|---|
| NormalGoat | "I just think that the level of abstraction, or black-boxing, we are experiencing nowadays, is the same experience that developers felt when they switched from assembly to C..." |
| unsloppable | "I remember less than 1% of the code I ever wrote. AI hasn't changed anything for me." |
| ookblah | "build the contracts on the test and verification side around critical paths and things you want to optimize for. everything.. honestly, let it go lol. at some point it becomes another level of abstraction." |
| mattbrewsbytes | "It feels like another layer of 'conceptual compression'" such as Rails/ActiveRecord or any ORM: "You aren't writing the SQL directly, something else is and for the most part it works." Consequence depends on what is shipped: "Meta ships social media apps where in the grand scheme of things if something is broken software wise it largely doesn't matter. What's the worst case? lost ad revenue? Users can't do things?" versus "software for MRI machines or aerospace where software issues/bugs can result in lives lost then it matters much more." |
| thraway3837 | "I don't understand how my residence was built. I don't understand how my car was built. I don't understand how politics works. I barely even understand how humans work. I am perfectly comfortable prompting AI and then seeing the end result and not questioning any of the code." Cites nearly 20 years looking at code since QBasic and DOS scripts, calls programming over-glorified gatekeeping ("reverse binary trees," "culture fit," "misogynistic racist stuff"), and concludes "Programming was a means to an end... Now it's dying. I'm here for it." |
| halgir (ex-PM) | "my relationship with AI-written code is largely the same as it was with human-written code... I understood broadly how the infrastructure worked, but to a large extent I had to trust the quality of the code my colleagues were writing." |

## Tooling to stay in sync: diagrams, reviewers, observability, docs-as-code
**Covers:** chunk lines 27–32, 141–143, 228–232, 249–253, 348–358, 386–392, 414–436

| Proposal | Mechanism |
|---|---|
| thesiti92 / whiteboard | "open-source ide that is just meant for code review. https://github.com/devdotfast/whiteboard/ / your coding agents can draw interactive architecture diagrams with it that reference the underlying code so you can get familiar with a diff from a high level and drill down if you need to." |
| nkohari / Theseus | "https://theseus.dev / Basically, Theseus reads your pull request and your codebase, categorizes the kinds of edits that were made, and writes human-readable documentation that describes what changed. Then, it shows the explanation side-by-side with the code, but presented in a way where you can decide what you want to skim and what you want to deeply review." Rationale: "tools for code review are built for an age where code was expensive to write. Now that code is cheap, we need to start experimenting with tools that allow us to stay in sync." |
| gzurl / agent-squad | "https://github.com/gzurl/agent-squad / My conclusion was I had to elevate myself and make sure another agent reviews and tests the code (QA) under the supervision of a third agent (CTO) that defends my vision." |
| cloverich | "Build tools to help you understand. Build metrics that are proxies for the things you'd care about. Add constraints to the agent's work related to performance, error monitoring, language and architecture choices, review bots (that you tune and eventually, trust)." Examples: a Claude artifact tracking "dependency and known vulnerabilties with a burndown chart and (agent) run log" built in 5 minutes, and a Datadog notebook wiring "relevant API metrics depending on what code has gone out in the last week." |
| billylo | "I spend time to add extra observability, cross-checking and alerting at runtime to offset the risk." |
| barbacoa | "Written code is the new compiled code. You never look at it, not even once. Documentation is the new written code. Every repo has a /docs folder that holds the full specification of the code. Full architectural block diagrams, edge case behavior, style, problem statement, etc. I closely review these docs and make sure that the agent follows these specs and ensures the specs are updated after every code change. In theory an agent could fully rebuild the system from scratch using this documentation." |
| sunir / zork | "building a high level code explorer... a facility called zork that lets me and an agent explore the code system together like a dungeon, taking notes as I go... 'invoking spells' or rather commands like code references, call flow, data flow, exception flow, profiling, labelling design patterns and validating implementation, etc." |
| mandeepj | "Why not ask AI to explain it all line by line and write sequence, high level and low level docs? But I prefer not giving 100% control to AI" |
| xyzsparetimexyz | "Why not just force the llm to be much more concise and require that every line is worth its code. LoC is a inability after all." |
| tabs_or_spaces | Principles: "Code is meant for reading, not writing"; "more code means more bugs and more recently security vulnerabilities"; "Always add value, know your customer, know your product, know your business metrics" over vanity "merged X PRs" counts; start new projects "with a few commits to see if the agent understands my desired architecture," then skim while focusing design effort on complex features. |
| dboreham | Replace "AI agents" with "a bunch of human coders": ensure decent testing as the responsible person, including reviewing test code, deliberately introducing bugs to see if tests fail, checking logs, manual testing, and requesting advanced performance tests. |

## Verification: proofs over tests
**Covers:** chunk lines 51–56, 273–276, 430–436

- vjerancrnjak: "Formal verification, pick a language that has it integrated and prove relevant post conditions. AI still does not know how to even write code that makes impossible state unpresentable so testing won't help."
- tkz1312: "I only ship code I don't understand if it comes with a proof of correctness"
- butterisgood: "I like starting with defining outcomes, determining invariants, and then consider TLA+ or Lean models, or both. It's generally not good to ship stuff you don't understand, but if you work on big legacy code bases from 20-30 years ago, there's probably no one who understands all the code all the time. It's at least nice to be able to prove something about the code, rather than blasting it with tests which only prove that the tests that are written do not fail (and perhaps get you some amount of code coverage — necessary but insufficient for anything like quality)."

## Career, management, and refusal responses
**Covers:** chunk lines 35–43, 65–79, 161–168, 189–194, 279–292, 372–383, 440–458

- ge96: "My Jira tickets are written by AI started just feeding the ticket into AI (shrugs) / No I only do that for unit tests so far / I went through like a mid-life crisis when the thing I learned/spent last 13 years on became meaningless."
- bpavuk: quit/fired arc — "I'd quit. and I did... I got fired this summer for having called Claude Code 'a decent search engine' afther the first two weeks. I fell in love with making code run fast on poor hardware back when I was 8, and now there is a high likelihood that I'll end up a truck driver." Adds that surviving requires "Imperium/Mechanicus-level devotion," while "in my region... salaries were slashed in half across the board over last two years" and "for a junior, it's easier to find a well-paying blue-collar job than to get into tech."
- sdevonoes: "Product doesn't care. And most of us will get replaced by agents. I guess around 30% of the engineering workforce will keep their jobs which will be mainly to keep the product up and running... The ones who get to keep their jobs will be rebranded as Maintenance engineers with a lower salary."
- egorfine: "I believe it's the management's responsibility. If the management is in the state of AI psychosis and wants slop shipped as fast as possible - so be it... During my 30+ years career I have never worked in a project where shipping slop (AI or pre AI, doesn't matter) was an acceptable solution." Adds: "We should learn to differentiate between AI-generated slop and AI-generated code."
- YorickPeterse: "By taking responsibility of it, maybe by saying 'Hey this is not a good idea', and if that doesn't work perhaps by switching jobs if that's an option? The mental gymnastics developers are willing to go through just so they can avoid standing up for something is quite perplexing."
- liampulles: describes an energetic "AI colleague" whose confident plan for X is embraced by PM/senior roles, leaving the engineer nervous to raise flaws while peers speed through Y and Z: "maybe I'll raise my biggest concerns with X and not sweat the small stuff. Maybe next time I won't raise my neck at all, noting the gleaming axe sitting in the corner."
- adamddev1: "The only answer is to not ship code you don't understand. And I think the easiest way to do that is not use AI for ANYTHING except troubleshooting and doc searching."
- realo: "Maybe a related question: How do you keep the IEC 62443-4-1 auditors happy?"
- leowoo91: "If you want psychosis to end sooner, just approve it so they realize speed is not the answer."
- martin82 / senderista / sleepybrett: Meta-directed remarks — "I for one am very glad that Meta is actively 'engineering' it's own destruction... Please continue and press ACCEPT!"; "if I were an engineer at Meta I would have felt pretty uncomfortable well before AI showed up..."; "if i was working for meta i would be more concerned about my culpability in undermining american democracy."

**Covers:** Covers reactions to the Meta engineer anecdote and normalization of black-box shipping.
