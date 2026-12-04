[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shipping Culture and Accountability
**In one sentence:** Commenters argue shipping AI code you don't understand continues an older "nobody cares as long as it looks right" culture that trades bloat, lost system knowledge, and unclear accountability for speed, and they debate confidence checks, formal verification, and a forced shift to manager/spec work as responses.
## Key points
- "Looks right and feels smooth" shipping produces bloated apps that run poorly on lower/mid-end hardware with poor accessibility, a pre-LLM problem LLMs exacerbate unless explicitly instructed otherwise, mitigated by staying vanilla or using fast frameworks like Svelte.
- Confidence without full knowledge is rebuilt through standard checks — compile, static analysis/SAST, linters/style checkers — plus running tests strengthened by fault injection/fuzzing/chaos and mutation testing, plus knowing the product backwards and forwards instead of the code.
- Developers already shipped hundreds to thousands of dependencies from random internet authors plus Stack Overflow copy-paste without reading code or release notes, but one reply argues libraries are battletested with responsibility offshored to owners while solo AI-generated code leaves responsibility on the author.
- Gavin Ray reports losing the ability to explain a system built ground-up over ~4–5 years after moving from next-edit-prediction Copilot in the IDE to Codex/Claude CLIs, rejecting implementation-review revert on productivity grounds and proposing formally verifiable code/design-by-contract instead.
- One all-in infra-team user reports unlimited budget but ~$50 per day on busy days, 8 agents open, thousands of lines pulled daily by peers, and a degraded workflow of explore → pick 1 of 3 AI solutions → follow-ups → PRs → agent post-merge verification, often without reading code or fully understanding the problem.
- The thread splits over whether unread AI shipping is mania/memetic gaslighting of "Old Wisdom" versus an inevitable shift where the developer becomes a project manager who specs, unblocks, and verifies behavior, with disputes over complete specs, 67% best-case AI test-writing on SWEAtlas-TW with Fable, TDD/coverage guardrails, and who fixes breakage or absorbs LLM-uptime as a single point of failure.
- A practical counter-pattern is to ask the AI to explain existing code — "how does X happen when I use feature Y?" — but one user finds AI-consumed explanations have shorter brain TTL, preferring a living spec of API endpoints, schemas, and low-level behavior plus hammock-driven development.
---
## Looks-right shipping breeds bloat
**Covers:** opening "Nobody cares as long as" exchange

> "Nobody cares as long as it looks right and feels smooth."

> "That's how you get bloated apps that run poorly on lower/mid end consumer hardware and environments, with poor accessibility, and whatnot :p"

| Claim | Detail |
|---|---|
| Cause | Not caused by LLMs, happened a lot before too, but LLMs can exacerbate it |
| Counter-use | LLMs can also be effectively used to minimize it, though more often than not they don't without explicit instructions |
| Prevention offered | Stay on vanilla or pick a superfast framework like Svelte for your LLM |

Verbatim reply: "You can get a long way staying on vanilla or picking (for your llm) one of those superfast frameworks like svelte in ny experience :)"

## Rebuilding confidence without knowing everything
**Covers:** webarchitect thread on checks and product knowledge

> "So how do we build confidence anyhow when we can't know everything?"

| Check | Examples named |
|---|---|
| Standard checks | Does it compile? Static analysis, code quality, SAST, linters, style checkers |
| Tests | "Do the tests run?" plus fault injection (fuzzing, chaos) and mutation testing for confidence in tests and code |
| Product knowledge | "Spend even more time getting to know the product instead. Maybe I don't know the code as well as I used to, but I know the product backwards and forwards." |

Follow-ups in chunk:

- andreimackenzie: MVC/DI/ORMs were palatable because of a "well-structured interface between 'our code' and 'their code'"; agentic dev has no abstraction layer and is "more like a new coworker that needs to be steered toward team norms very quickly"; pressure for productivity creates scrutinize-too-much vs shipping-slop tension; best known path is "additional QA harnesses and feedback loops for agents."
- chrisjj: "Avoid known unreliable tools?"

## Dependencies were already black boxes
**Covers:** combyn8tor / p2detar / firemelt / joshmlewis exchange

> "Your comment made me think that people have been happily importing hundreds to thousands of dependencies into their projects that were written by some random guys on the internet, but they've just now started to become concerned they don't understand the code they're shipping."

| Position | Verbatim core |
|---|---|
| Agreement + Stack Overflow | "Exactly right. Many never check the release notes of those libs on bump either. To this add copy & paste from Stack Overflow we used to do. People are just afraid of losing their jobs now, so naturally we all got defensive." |
| Responsibility differs | "exactly right but think about it a bit, the responsibility is kinda off shored to the library owner and the library is used by many and battletested meanwhile / with ai the only one that use that code is only him and the reponsibility is still on him" |
| Abstraction continuity | "We have been working at various levels of abstraction for a long time using framework, packages, and even programming languages themselves." |

## Formal verification as escape hatch
**Covers:** gavinray subthread

> "I lost my ability to fully explain the systems I work on around the time I transitioned from next-edit-prediction AI running in my IDE (early Copilot) and working primarily via Codex/Claude CLI's."

> "The further away I got from the implementation details, the fuzzier the semantics became. To the point that now I could not in good faith say I understand the system I have built from the ground-up and worked on the last ~4-5 years."

| Detail | Value |
|---|---|
| Proposed solution | Adapt code/languages to make programs formally verifiable so code "does what it says on the tin", provably so |
| Rejected alternative | Reverting to reviewing implementation details — "economics ... don't play out well" |
| Link given | https://gavinray97.github.io/blog/design-by-contract-and-eff... |
| Challenges | oblio doubts 4–5-year LLM timeline ("You weren't programming with LLMs in 2021 or 2022"); gavinray replies with screenshot receipt (https://i.imgur.com/CNAUczi.png); epihelix guesses project started ~2021 by hand then maintained via agentic engineering |

Bridge-testing analogy in same span:

> "The bridge is built. How do we test the load? Drive bigger and bigger trucks until it fails, note the weight, print the sign and rebuild the bridge the same way."

Reply: 'Uniquely software "engineering" way to do things. And it works, because our code is dispensable, zero-cost stuff.'

## All-in on agents: no time to read
**Covers:** suralind report; mrbombastic reply

| Fact | Exact number/text |
|---|---|
| Budget/spend | "unlimited budget" but "only $50 per day on the busier days" |
| Parallelism | "Right now I have 8 agents open in my terminal" |
| Peer volume | "Some folks here pull thousands of lines of changes, day after day" |
| Workflow | "1. Ask AI to explore the repo. 2. Pick a solution that works for the 3 solutions that AI proposed. 3. Maybe do few rounds of follow ups. 4. Create PRs. 5. Ask agent to verify if everything works post merge." |
| Reading | "With this many agents I don't even have time to read what they output" / "Some of my colleagues apparently skim through the code. I pretty much don't look at the code anymore." |
| Understanding gap | "I literally have tasks right now where not only I don't understand what the agent is doing, I don't fully understand the problem either." |
| Context | Works in infra team, not product team; self-taught hobbyist who valued high quality |

Related complaint: "as someone using AI, it is mania, leadership has decided it is so and software is getting worse. we could have just accepted our 20% bump and been happy, fixed bugs, made things better quality, nope, ship half assed features at 2x speed..."

## Mania or new wisdom?
**Covers:** orblivion mania debate; omelet/eggs analogy

> "I'm miles away from all of this as a non-user of AI and it seems like a mania to me."

orblivion's mechanism:

> "'Old Wisdom' would have never allowed people to seriously start shipping code that they don't even understand. ... But now 'shiny new thing' is so shiny that people convince themselves that it's actually okay. ... You don't want to be stuck in the old ways, do you? So rather than coming up with real arguments, they're gaslighting people out of their defensive 'be prepared for the shiny new thing' posture."

| Position | Verbatim core |
|---|---|
| Mania scope clarified | "Note that the only thing I'm calling a mania here is agentic coding that is shipped with no human who understands it (to say nothing of code that nobody has even read!)." |
| Formal-verification caveat | Would exempt code "formally verified as correct, using a formal verification system that humans understand" |
| Horse-and-cart reply | "I expect the guy sticking to his horse and cart, as the first cars started to overtake him on the roads, felt similar." |
| Retrospective problem | "you can't really tell one from the other except in retrospect and in metrics" / agentic-coding metrics "look very promising" so likely "here to stay" |
| Eggs analogy | "You make eat omelets using sourced material you have no way to verify. You trust the label. ... Sometimes taste the shell." vs "Except in this case the label on the eggs says 'Eggs may occasionally be poisonous. ... Bob's Farm accepts no liability...'" / "Users are responsible for what their agents do." |

## Role change to project manager — and who understands?
**Covers:** skeledrew role-change thread and accountability replies

> "Technically it's just a role change. You're now the project manager or something, not the developer. It isn't a project manager's job to understand the code, only to ensure it does what it should and doesn't do what it shouldn't."

| Objection / question | Verbatim core |
|---|---|
| Forced embrace | "Why would you need to embrace something forced upon you?" / "There is no escape from Dario's basement." / "We just need to hold until people realize the crappy codebases that AI is generating" |
| Tech debt | "The tech debt being accumulated is astronomical. If ASI or whatever doesn't work...developers will be back on the menu." vs "Wait until you see the crappy codebases people were generating before AI." / pyspark-inside-javascript anecdote: "Like, it works (for now), but my eyes, the goggles they do nothing." |
| Whose job to understand? | "Then whose role is it now to understand the code?" → "That's the neat part; you don't!" / "You off-source it to Anthropic, of course." / "Ah yes the Santa dev fallacy. Noone understood the code to begin with." |
| Breakage test | "Understanding is needed when something breaks and you need to fix it immediately. Otherwise you become a meat proxy and now you've added Anthropic's uptime as a single point of failure to your application." |
| Spec completeness | "The moment you fully make you spec and requirement water-tight, what you have is similar to source code." / "I have never in my career been afforded the time to make a complete spec." |
| Test-generation trust | "AI can't be trusted to go from an English written spec to tests" citing "67% with Fable" best case on https://labs.scale.com/leaderboard/sweatlas-tw; counter: agents "don't shy away from writing tests" with coverage guardrails and red/green TDD, plus QA/PM actually trying X before shipping |
| Blame | "Except you can't blame Claude when sh-- hits the fan." vs don't-blame-humans links; "Subscribe to multiple providers, and maybe even self-host :)." |

## Ask the AI how it works
**Covers:** PaulHoule / physicles closing exchange

> "Ask the AI how it works!"

> "It's totally fair to load up some open source project into an agentic IDE and instead of asking it to write something ask questions like 'how does X happen when I use feature Y?' or 'can you explain how client code could accomplish Z'"

Counter-experience:

> "You certainly can do this for code, and it'll give you great answers. But I find that, for whatever reason, info that I consume this way has a much shorter TTL in my brain than something I wrote myself."

Working pattern named: "living spec — API endpoints, schemas, how things work at a low enough level that the LLM can fill in the details" plus "hammock-driven development necessary to build the right thing."

**Covers:** commentary on shipping culture and accountability when code quality slips.
