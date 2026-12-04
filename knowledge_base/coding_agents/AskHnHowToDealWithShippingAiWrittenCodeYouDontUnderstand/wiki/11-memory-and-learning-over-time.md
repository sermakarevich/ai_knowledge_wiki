> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Memory and Learning Over Time
**In one sentence:** This thread argues that human memory overestimates itself so understanding must be externalized into runbooks, commented case studies, design docs, and decision-level reviews, while safe shipping of AI-written code depends on feature scoping, templated change descriptions, assumption threads, TDD/E2E proof, small PRs, and continuous risk assessment rather than line-by-line comprehension.
## Key points
- Memory is weaker than assumed, so writing runbooks, heavily commented case-study examples (e.g. "write a test which mocks things in a certain way", "implement a DAO object"), and shared notes preserves personal, team, and AI-usable knowledge and avoids re-rediscovering details months later.
- OlivOnTech's workflow scopes each feature to one folder that fits in LLM context with a respected design document, then requires a templated change description (external interactions, sequence diagram, happy path, corner cases, deploy checklist, settings changes) and reviews high-level choices instead of code.
- The same workflow requires the LLM to add review threads on every supposition stating what could not be tested, what it thinks, and what happens if shipped unchanged, plus LLM-instructed testing with production-data fetch/anonymize scripts and before/after comparison.
- gwbas1c leans on AI for 2–4 minute boilerplate that took 2–4 hours by hand, focuses human attention on performance-critical or deep-thinking areas, refactors AI first drafts after the fact, uses AI review, and still edits by hand when describing a change costs more than making it.
- d0m1 and cadamsdotcom demand proof per PR: triple down on safeguards/tests/sandboxes, require screenshots, videos, reviews, and architecture diagrams per PR, witness tests fail before making them pass, build an end-to-end test first, watch the agent transcript, and package work as a commit story with Loom walkthroughs and mermaid/visual aids.
- SimianSci counters that AI-generated tests replicate the slop problem because models modify failing tests to fit feature pushes and introduce regressions across edge cases, so tests only help with serious intentionality and retained engineering involvement.
- yoelcabo, cobar, jrockway, and busch_j converge on abstraction-level control: keep a mental model at multiple levels tested against reality, make hundreds of mini risk assessments with slower rollouts or deeper reads when uncomfortable, split work into one-module PRs (requirements, API docs, tests, implementation, integration), spend former typing time on testing/design iteration, and review decisions ("Deleting an account removes the row for good") grouped by concept rather than file diffs.
---
## Writing things down beats memory
**Covers:** opening reflection on memory, AGENTS.md, runbooks, book of shadows

| Claim | Detail from chunk |
|---|---|
| Memory is worse than thought | "I think over time our memory is worse than we think it is and writing things down is good for your own function as well as human groups you work with and AI." |
| Case-study comments over AGENTS.md | "I do not care a lot for the AGENTS.md but if there is a certain kind of task like 'write a test which mocks things in a certain way' or 'implement a DAO object' it is very much worth picking one as a case study and adding a lot of inline comments that explain theory or reasoning or the steps involved" with prompt pattern "take a look at A as an example, but I know there will be these differences..." |
| Sports-photography runbook | Indoor track meet once a year requires relearning order of events, movement, and good backgrounds unless a "runbook" is written. |
| Book of shadows as runbook | "A coven has a 'book of shadows' and for me it is mostly a runbook, like there are a lot of ways you can cast a circle"; Greeks thought writing impaired memory, but writing aids consistency and memorization over time. |

## Feature scoping and assumption threads
**Covers:** OlivOnTech reply thread

- Codebase split by features with same high-level abstractions, all code in one folder; guarantees cited: scoped code, each feature "not too big" and "fits in the llm context easily", design document respected by LLM.
- LLM must write templated change description: "interactions with external systems, sequence diagram, happy path, corner cases, deploy checklist, settings change, etc."; author reviews "high level choices, and not the code."
- Verbatim requirement: "the llm add review threads to the code everywhere it made suppositions and related to untested assumptions. Each of this comment says: what could not be teste, what the llm thinks, what happens if I don't change anything and release the code."
- LLM-instructed testing: "It can build complex test benchs in no time, fetch data from production 'provide me the command to fetch data, and a script to anonymise it', do a before/after comparison, ... It costs few tokens but it buys the peace of mind."
- Outcome claimed: "This way I have a workflow where the code is fully written by the llm and I don't go crazy reading its code."

## Pick battles, refactor after, edit by hand
**Covers:** gwbas1c reply

- "I 'pick my battles carefully', and I'm not afraid to refactor after the fact."
- Boilerplate: "mindless, boilerplate changes that used to take 2-4 hours; but instead AI can do it in 2-4 minutes"; closer attention to "performance critical areas, or areas that require deeper thinking"; AI review "gives me a better review than a human, and often thinks through things that require 'superhuman' intelligence."
- Refactoring model: like "a team of subordinates or lower-cost contractors" writing v1, then cleanup of few areas for readability and unanticipated corner cases.
- Hand edits: "sometimes, changes are so minor or otherwise require a particular understanding that it's easier to do the change by hand instead of describing it to an AI."

## Proof per PR and complete-comprehension debate
**Covers:** d0m1; movsx; tcdent; solidasparagus; KronisLV; vjvjvjvjghv replies

- d0m1: "1) Need to triple down on infrastructure (safeguards, tests, sandboxes, etc.). 2) Ask agents to do more than just code." Demands "screenshots, videos, code reviews, detailed architecture diagrams, etc." per PR; "Merging any PR from an agent should be a no-brainer if there's real proof"; otherwise "the agent needs to do a better job of proving that the feature is built correctly, doesn't introduce regressions, etc."
- movsx: "Well, it's simple. Don't do it."
- tcdent: "Professionally, your obligation is to be qualified for your job and ship work that you stand behind. Complete comprehension is absolutely necessary." Personally for side projects/tooling: "go nuts."
- solidasparagus: "Complete comprehension has never been a thing. Unless you were working solo with no dependencies, you never completely understood what was being shipped. I don't think an npm import vs an LLM implementation of a well-scoped, well-abstracted library is any different."
- KronisLV on that norm: "I feel like an increasing amount of orgs out there have long abandoned this thinking."
- vjvjvjvjghv: "Your world will get smaller and smaller . I don't think you can stop that wave."
- phoghed / wiseowise: "I've replaced dog shit 'offshore' contractors with an LLM, deliver more features faster with a smaller team and fewer bugs." / "And much better code too."

## TDD, E2E-first, and the slop-tests objection
**Covers:** cadamsdotcom long reply; SimianSci objection; cadamsdotcom rebuttal

| Step | Exact mechanism from chunk |
|---|---|
| Witness failure first | "If the agent has written tests and crucially - witnessed them fail before starting the work to make them pass - you have a lot of confidence." |
| Tests mirror production | "test and production code tend to mirror each other... Confused by the production code? Go read its tests for a bit, then come back." |
| Watch the build | "It was there for the build, watching the transcript, checking in every so often... leave it on a second monitor" |
| E2E before TDD cycles | "have the agent first (before the first test driven development cycle) build out an end-to-end test covering the work it'll do. Once that test is green... you're done" |
| Polish and package | "Play with it before shipping... clean the tech debt up"; make "a Loom video", "reworking it into a commit series", "mermaid charts or even whimsical AI generated images" |

- SimianSci objection: "Slop code doesn't stop being slop code when you add in slop tests to account for the sloppiness."; team found model "got frustrated with the test no longer passing eventually modifying it to fit current needs around a feature push", causing "a regression around multiple edge cases"; "The only answer is to inject actual engineering into the process... tests are a great answer, but only if you treat them with serious intentionality."
- cadamsdotcom rebuttal lists intimate involvement: "make the agent do verified work (the e2e tests and test driven thing)", "watch the agent work (the second monitor thing)", "read your own code (the tests/prod mirror thing)", "play with the work and perfect it (the tech debt and UI perfect thing)"; calls abdication "a fad" and a failure of "professional duty" and "basic god damn competency."

## Mental models, small units, and decision-level review
**Covers:** yoelcabo; asimovDev; cobar; joaquieneCnix; jrockway; lylo; blackrainbowlab exchange; busch_j; littlecranky67; jimcollinswort19; sudhirj threads

- yoelcabo: "you never understood every detail... There was always code written by others, colleagues, open source libraries"; keeps "a mental model of the system... at different levels of abstraction", tests it via agent proof, self-reading, and production behavior; makes "hundreds of mini risk assessments" and de-risks via "slower rollout" or longer code reading.
- asimovDev exhaustion case: iterated all day on a fix of "~1k lines", landed on one "at least a little comfortable submitting", felt "completely exhausted" and "super draining".
- cobar remedy: "Break down the changes into smaller units... limit PRs to only one module or subsystem" in sequence "requirements, API docs for the module, tests, implementation per module, integration between modules."
- joaquieneCnix arithmetic: vibe-coded "40 000 lines without comments" in a week as a noob, plus a week to check every line; asks what Meta engineers do the rest of the time and whether they build comprehension-speed tooling.
- jrockway: "The time that I would have spent typing in the code is now time I use to test the code... ensure that my understanding and reality match."; iterate on design with assistant first; "Agents don't feel shitty for the rest of the day when you tell them to do it some other way."
- lylo: problem only when language is deeply understood; Cloudflare worker in Typescript not understood is fine — "It works, that's good enough"; "we just have to care less."
- blackrainbowlab workflow: "research, then technical design documents, then implementation, and a very heavy emphasis on E2E testing."; claims "80-90% of the time" large features land with few bugs once established; cites "a db written in Rust that is 500% faster than SQLite, and has 100% parity" and "an agentic ide written in Rust".
- busch_j hackathon: code-diff review "going to continue to go down"; bug rates go down at "tactics" level; review decisions not diffs, e.g. "Deleting an account removes the row for good", "Email becomes the user's permanent ID"; group reviewable code "by concept not by random file diffs."
- littlecranky67: not new — dev to lead to managing lead already moves from knowing "every corner" to reviewing to trusting teams and learning from "prod defects".
- jimcollinswort19 (1975–2025, retired senior python developer): "accepted that my new role is a product manager with the most knowledgeable and efficient team of developers ever. My job is to inform, direct, correct and test... be very suspicious of your team."
- sudhirj rule: "I use LLMs and agents to only do what I could have done myself, given enough time and hands and keyboards."; asks LLM to teach with "references and correlations" and does architecture personally.

## Refusal, blow-up warnings, and team-lead framing
**Covers:** Barrin92 exchanges; yaoke259; AJRF; ex-aws-dude; vjvjvjvjghv; _bagrat; torben-friis; chrisjj; anupshinde

- Barrin92: "easy, don't write code with LLMs. If my job forced me to do so I would quit."; "If you care about the health and integrity of your code base years down the road you wouldn't be shipping endless amounts of slop you don't understand, Fred Brooks taught us this half a century ago."
- scooblydoobly: can't imagine worrying in "5 years" about past code choices; filoeleven: "That's because you're still getting $8,000/month of compute for $200/month!"
- yaoke259: "iterating is huge... I think of the LLM as someone I'm running software engineering 'experiments' with"; discovers which systems AI handles versus which need design trials and "refactor aggressively".
- vjvjvjvjghv: solved only by "going all in on AI and use it to test and review the code in an adversarial manner. That won't be cheap"; predicts "huge blow ups" if companies use AI to write but skimp on review/testing, parallel to slow acceptance that "server code needs to be secure".
- _bagrat: engineers with agents "have turned into team leads... by giving up some level of awareness, only instead of humans we manage agents"; personal risk is depending on code "on a level you don't have control or awareness of."
- torben-friis: "This new way of piling bricks is so fast that I can no longer afford to check the buildings integrity"; suspects "marketing work of AI companies"; chrisjj: "'AI' is a self-marketing contagious delusion."
- anupshinde: "Great leaders hire smart people and step aside so those experts can guide and solve problems instead of being micromanaged" — "Ask questions, clarify and ask 'Do you have any questions'."
