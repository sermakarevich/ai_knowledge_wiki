[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Craft Grief, Exit Talk, and Whether Design Still Matters
**In one sentence:** A veteran's grief over a decade-plus of craftsmanship feeling useless sparks exit talk (electrician trade, 2-year qualification in Norway) and splits the thread between solo-craft optimism, a two-camp industry diagnosis, and a fierce debate over whether design, tech debt, and token cost still matter when any design can be regenerated for single-digit dollars.
## Key points
- birdsongs says well over a decade learning safe, quality software now feels useless, with no joy, "keep up or fall behind" pressure, no spark fixing bugs, and fear that if buyers accept slop they no longer need highly trained engineers — prompting research into electrician work in renewables/Norway with a 2-year qualification because "AI can't rewire a hydro dam."
- Silhouette diagnoses the industry as dividing into "move fast and break things" (merge agent PRs barely checked as standard practice) versus "this actually needs to work" (that practice gets laughed out of the room), while BobbyTables2 adds the latter still spans "people could die" to "customers will be pissed" with polished outsides hiding a "steaming pile of crap."
- fasterik and alexfortin counter with frugal solo-craft optimism: living frugally while building an ambitious high-quality product, claiming there has never been a better time to start if passionate about quality and able to work only for oneself, albeit with no income yet.
- swatcoder frames the pain as existential/aesthetic/ethical crushing from drone work with no challenging demands — "mind-eroding secular purgatory" especially common among highly capable high achievers — which birdsongs echoes as "literally feels like rotting" and "I don't DO ANYTHING."
- The design debate pits tokioyoyo/brunooliv ("variable naming PR battle" obsolete; A/B-testable/rollable-out code doesn't matter; any amazing-to-terrible design regenerated dozens of times for literal single digit dollars; token cost only matters at hundreds of person-years) against swatcoder/tancop/fasterik (tech debt still needs larger contexts and speculative workspace ops; bad structure wastes tokens and causes off-target edits; duplicate code hardens changes; API design matters for external consumers).
- Practitioners report agents left alone produce a "big ball of mud" touching dozens of files, hill-climbing to reliably bad architecture without a human in the loop, requiring targeted single-file/small-set changes with human-defined APIs, prompt-grown plans via "why didn't you choose this pattern, what tradeoffs?" questions, slop detectors plus agent rewrites, and conservative oversight because an unmaintainable system costs more than shipping slightly less code.
- Experience claims diverge sharply and cite mechanisms: chasd00 spent more time in the last 3 months learning from LLM code than correcting it; darksim905 cites a 300 Mb NTP/PTP clock app as unoptimized slop; fn-mote says non-experts fail at novel (non-clone) builds and still need quit/rewrite/refactor/outline judgment; tokioyoyo says expert value is knowing what to build and how to prompt, not scratchpad cleanliness.
---
## Opening grief and exit talk
**Covers:** birdsongs root comment + follow-ups on rotting, burnout, and electrician retraining

| Claim | Detail |
|---|---|
| Tenure devalued | "spent well over a decade of my life learning and honing skills to engineer safe, quality software and now it's just, useless" |
| Workplace response | "No one cares at best, or I'm callously told 'keep up or fall behind' at worst" / "There's no joy in anything I do professionally" |
| Exit search | "Can I ask where you went? I'm seriously looking for an exit... Maybe a trade, in Scandinavia the pay is actually comparable, I just don't want to go back to school" |
| Rotting diagnosis | "it literally feels like rotting" / "I don't solve anything anymore. I don't get any spark of fixing bugs. I don't DO ANYTHING, and it's fucking chipping away at me" |
| Slop fear | "if they're happy with slop, they don't actually need highly trained engineers anymore" |
| Concrete plan | "prompted me to look into electrician work, especially in renewables that we have here in Norway" / "I might fix my burnout and go to school to get my 2 year qualification. AI can't rewire a hydro dam" |
| Survival constraint | "I had a job in a system that required jobs to survive that genuinely didn't bother me... Now it's permanently dead and I need something else, or I am homeless and starve to death" |

> "It's really bad now, yeah. :( It just really hurts that I spent well over a decade of my life learning and honing skills to engineer safe, quality software and now it's just, useless."

## Two-camp industry and spectrum of "needs to work"
**Covers:** Silhouette + BobbyTables2 replies

- Silhouette: "industry that is rapidly dividing into two camps - 'move fast and break things' and 'this actually needs to work'. Writing everything with agents and merging while barely even checking what is in the PR has become standard practice in the former but it will get you laughed out of the room in the latter."
- BobbyTables2: "Even 'actually needs to work' has a wide spectrum from 'people could die' to 'our customers will be pissed'."
- BobbyTables2: "the product looks nice and polished on the outside but makes 'steaming pile of crap' a gross understatement."

## Solo-craft optimism and frugal independence
**Covers:** fasterik + alexfortin replies

| Who | Claim |
|---|---|
| fasterik | "fortunate and saved up enough to live frugally and just work on passion/learning projects for a while" / "considering going back into commercial software development as a solo dev and leveraging AI, but keeping the focus on quality and craftsmanship" |
| fasterik | "there's never been a better time to start a new, ambitious project if you're passionate about quality software" |
| alexfortin | "living frugally in a cheap country while building an ambitious high quality pruduct" |
| alexfortin | "I never had a better time 'professionally' (albeit no income yet!) so far in my whole life! Apparently it's truly like the best of times and the worst of times to be building software, if you have the luck and the luxury to be able to work only for yourself than it's really a great time to be alive" |

## Meaning, drone work, and burnout
**Covers:** swatcoder, birdsongs, tomat_1000, fn-mote, Nevermark replies

- swatcoder: "Some people just can't turn off their brains and play drone for dozens of hours a week for decades. It feels existentially, aesthetically, and sometimes ethically crushing to spend a whole life doing work you can't expect yourself to respect or value, no matter how much you get paid or how little the work overtly demands of you."
- swatcoder: "lack of meaningfully challenging demands... can feel like a relief for a week or month or year, but if you catch a glimpse of that being your whole future, you can come to recognize yourself as being in a mind-eroding secular purgatory."
- swatcoder: "This anguish is especially common among on highly capable people, high achievers, and those used to some kind of ambition. And by accident of its history, there's a lot of those people in this industry and some of them are going nuts now."
- tomat_1000: "A long time in your life you build the career and now it's just feeling so empty, like you are not a engineer anymore, now everyone can use AI and without checking code they would have good results."
- fn-mote pushback: "No way. Are you sure? What kind of work? Here there's still a lot of care needed to navigate the LLM work, like knowing when to make it quit, rewrite, refactor, follow your outline." / "when I watch people who don't know what they are doing trying to make something new (not almost a clone of an existing product), they get pretty frustrated."
- Nevermark: "10 years of heaven. All the benefits and none of the downsides of my internal colleagues. Then 14 years of bureaucracy aimed at predictability over progress" / "I walked away from so much value, but I don't regret it for a minute."

## Does design, tech debt, and token spend still matter?
**Covers:** trio8453, fasterik, tokioyoyo, swatcoder, alexfortin, brunooliv, groundzeros2015, sillyfluke, tancop debate

| Position | Verbatim mechanism |
|---|---|
| LLMs know principles | trio8453: "The LLMs know design principles too, being an experienced developer doesn't make you as special as you might think." |
| Questionable decisions remain | fasterik: "current generation of models makes questionable decisions sometimes. Especially on project structure, API boundaries, and code duplication. I also think they just have bad taste in general" |
| It doesn't matter | tokioyoyo: "most of those things just... don't matter. It's just the next level of the 'variable naming PR comment battle', so will become obsolete very soon." / "if 'your code can be A/B tested' or 'slowly rolled out', chances are, it doesn't matter" |
| Accounting restores design | swatcoder: "You'll find that design matters when token spend starts facing real accounting." / "Tech debt is still tech debt, even if there exist models that can wade through, because it's going to require increasingly sophisticated models navigating increasingly large context windows and increasingly speculative workspace operations" |
| Vendor trap claim | swatcoder: "Vendors like Anthropic and OpenAI are laying a pit trap when they demonstrate how their models can independently code their whole platform as it becomes increasingly byzantine and inscrutable because not only do they benefit from internal/prerelease models but they have effectively unlimited spend because all that spending acts as a lure" |
| Local-model shrug | alexfortin: "I could probably be content for the rest of my days running something like Z.ai glm-5.3-flash locally, so I'm not that worried about the token spending" |
| Readability bet | alexfortin: "betting on readability, maintainablility, taste, etc, being an important aspect of software, at least until code will remain some sort of human readable artifact. We'll still want to be able to understand it and perhaps occasionally add/edit by hand, make sense of it without trusting blindly what any kind of program (LLM based or not) will tell us about it" |
| Regeneration cheap | brunooliv: "Now ANY design from amazing to terrible can be regenerated and generated dozens of times over for literal single digit dollars." / "Cost of tokens is NOT a problem unless you have a codebase with hundreds of person-years of effort. Not many people do." |
| Secret implementation | groundzeros2015: "Good implementation is secret sauce, and not re-producible for external observation alone. I'm even aware of software techniques which only exist within companies, despite much public effort to recreate them." |
| Implementation matters too | sillyfluke: "You're also find that implementation matters when token spend starts facing real accounting." |
| Concrete costs | tancop: "API design matters if anyone outside your app consumes it. Duplicate code makes changes hard and most compilers can't optimize it away. Bad file structure wastes tokens and makes off target edits more common." / "A project that's filled with tech debt will always be hard to work with no matter what latest frontier model you're using." |
| Slop detectors | tancop: "I think a lot of this can be automated with slop detectors that flag messy unreadable code and make agents rewrite it, but you can't say it doesn't matter." |
| Concession | tokioyoyo: "Yeah, fair point. I guess, my reasoning was pointed towards 'AI will resolve the issue, so I don't care that much about it'." |
| Cost-control practice | tokioyoyo: "There are legitimate FAANG-like companies that have general guidelines about 'when to use Fable/GLM/DS' and etc. to keep the costs down." |
| Maintenance cheaper claim | tokioyoyo: "The cost of 'maintenance' is going down, from what I can see internally, from other companies, and every story i'm reading from other organizations as well. Token budgets are changing, but model quality and effectiveness are going up as well." |

fasterik's challenge question quoted verbatim:

> "Would you say, for example, a team of 10 managers with no software experience can be as successful as a team of 10 expert programmers at building a large project like an operating system, with both teams having access to the same AI models and budget?"

tokioyoyo's answer quoted verbatim:

> "No, because expert programmers will not know what they're building, and skew the prompts and ask for the right things."

Additional tokioyoyo claims:

> "it doesn't matter how dirty your scratchpad was, because you got to the solution."
> "I've seen bad code that AI wouldn't even write. So there can be a case that the maintainability/code quality isn't even going down as the models get better."

fasterik's token-budget question and evidence:

> "How do you get the greatest quantity of maintainable, high quality code within a given token budget? The answer, at least so far, seems to be human experts in the loop."
> "software job postings are steadily rising. https://www.cnbc.com/2026/10/11/ai-software-developer-jobs.h..."

## Human-in-the-loop practices and limits of agents
**Covers:** fasterik, zmmmmm, solidasparagus, icoder, jonplackett, NorwegianDude, tstrimple, eli_gottlieb, Silhouette explanations

- Agent without guardrails: fasterik: "letting the agent make every decision leads to a big ball of mud that requires touching dozens of files to make a change. More context is needed, it burns through tokens much faster, and the agent takes shortcuts and builds technical debt."
- Preferred method: fasterik: "have changes targeted to a single file or small set of files where I've defined the API" / "If in a month I find that an agent can one-shot a 20k line project without creating an unreadable, unmaintainable mess, that will be great."
- Too early: zmmmmm: "We've still only been doing agentic coding for a year and capability significantly improved during that time. I don't think anybody on either side of this debate can have actual empirical evidence to support conclusions about where it lands longer term."
- Conservative rule: zmmmmm: "it probably pays to be slightly conservative because the cost of being wrong by maintaining too much oversight and shipping slightly less code is better than the cost of ending up with an entirely unmaintainable system."
- Rate limit: zmmmmm: "in almost all complex pre-existing systems, you are rate limited by a lot of other factors outside of code production, so the effective difference just isn't that high."
- Hill-climb: solidasparagus: "At agentic coding velocity, tech debt becomes obvious much more quickly." / "Today's agents hill-climb and their software architecture is pretty reliably bad without a human in the loop." / "Verifiable rewards for maintainability of software is, I think, possible but very hard."
- Refusal: icoder: "I don't think I'd want to work (at least for as long as I have the luxury of having a choice) on a project where an AI has been let loose."
- Expertise detector: jonplackett: "if you can't tell they do it suboptimally, you are just not that knowledgable in that area." / "They can do it - and very acceptably - but only to the untrained eye."
- NorwegianDude: "To be fair, if LLMs were good at decisions, we would not need people."
- Socratic steering: tstrimple: "I use a conversation with the model to build a plan. I let it do the things it thinks is right, and I add corrections where I want to see something different." / "I don't say 'use this design pattern here instead' but 'Why didn't you choose to use this design pattern instead? What are the tradeoffs that you see?'" / "When I notice a pattern in how the model deviates in how I prefer things, I add additional instructions to the prompt to try to close the gap over time and I get better first shot responses."
- Modularity failure: eli_gottlieb: "I keep hearing that humanity is going to be superseded by models that I can barely force to actually abide by a modular repository design." / Context: "I work on writing Jax and PyTorch machine learning experiments in Python"
- Three explanations, Silhouette: "1. We are working on different types of application and code. 2. I am in a bubble and no-one in it has experienced the standards and productivity that SOTA AI tools can achieve. 3. The advocates are in a bubble and no-one in it has experienced the standards and productivity that expert developers can achieve." / "I hope the answer is 1. I fear the answer is 2. I suspect the answer is 3."
- Training-data taste: flossly: "They are only as good as their training data." / "I expect them to have badder taste for PHP or JS, than, say, Kotlin or Ruby."

## Concrete anecdotes: bloat, learning, and friction
**Covers:** darksim905, chasd00, trio8453/birdsongs friction

| Anecdote | Exact numbers/quotes |
|---|---|
| Bloated clock app | darksim905: friend "coding a clock app in Window with NTP/PTP" / "I want to say the clock app came in at 300 Mb and god knows how much memory usage it was pulling" / "it still doesn't know the optimization that an engineer might know with experience" / "we're essentially line workers that deal with automation being implemented in factories. Very much the the technology version of the 'American Factory' documentary on Netflix" |
| Learning from LLMs | chasd00: "since the last 3 months or so i've spent more time learning from llm code than correcting llm code. It's not bad and takes approaches and makes decisions i wouldn't have thought of." / "a model just as access wider and deeper experience with code than I do" |
| Status friction | birdsongs to trio8453: "Way to come off as incredibly insecure. There's no need to randomly put people down." replying to "doesn't make you as special as you might think." / trio8453: "I'm not the one who's claiming to be above the latest models in some aspect of coding in this interaction." / trio8453 to fasterik: "Sometimes, not enough to believe you that you can do it better. And even if you could, to believe that it's overall worth it to work in that way." |

## Anti-work detour and rejection
**Covers:** Der_Einzige, birdsongs, gunslinger_meta, fluoridation, footy, a_t48

- Der_Einzige: "This exact mentality is extremely toxic" / Marxist view: "'is work good, but bad that you're exploited and not paid well?'" vs anarchist view: "'Work fucking sucks and we should abolish it'" / cites "https://en.wikipedia.org/wiki/The_Right_to_Be_Lazy" and "https://en.wikipedia.org/wiki/In_Praise_of_Idleness_and_Othe..." / "No, I fully reject any notion of life value coming from work, and those who hold your view are basically jailors to those who don't want our identity defined by work."
- birdsongs rejection: "That's not how the world works, and I don't need this in a thread where I'm dealing with the grief of a good career. Please shove off." / "I would gladly not work and learn cello and physics independently if that were a real possibility, but it's not, and it won't be within my lifetime." / "Fuck off."
- gunslinger_meta: "I wish society let nihilistic bums like you die of starvation instead of indulging your bullshit."
- Other fragments: senderista: "If that's what NLP stands for now then I want off." / iugtmkbdfil834: "You will get used to it. Even I accepted cyber eventually and now no one bats an eye." / fluoridation: "Sounds like a cushy job. Why would you want to leave?" then "I'd forgotten why I'd stopped commenting here. Thanks for reminding me, everyone." / footy: "it sounds soul-destroying" / a_t48: "I once lost out on 3 months severance and a laptop when I quit a place and they shuttered two and a half weeks later."

**Covers:** chunk 02-birdsongs10-days-ago-root, birdsongs root comment through its reply tree (craft grief, exit/trade talk, two-camp industry, design/token/tech-debt debate, human-loop practices, and anti-work detour).
