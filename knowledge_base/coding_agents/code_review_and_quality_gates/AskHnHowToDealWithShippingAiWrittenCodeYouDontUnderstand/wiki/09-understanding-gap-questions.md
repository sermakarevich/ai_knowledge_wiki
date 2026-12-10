> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What I Don't Understand Is That — Tacit Knowledge vs AI Coding
**In one sentence:** Writing code is only 5–10% of mature-codebase work but is what keeps tacit understanding current, so delegating it to coding agents trades an invisible ~10% productivity gain for lost understanding that reviews cannot replace, while replies debate middle-ground tactics, PM/accountability analogies, guardrails, and layered care.
## Key points
- On mature codebases writing code is only 5–10% of the work, but that coding is what keeps engineers grounded and tacit understanding up to date.
- Delegating that 5–10% yields only an invisible productivity increase, stated as 10% to be generous, while destroying tacit understanding.
- No amount of half-assed code review or LLM-generated code quizzes substitutes for the tacit understanding gained by doing the coding yourself.
- The opening claim rejects a middle ground: any attempt to preserve understanding falls afoul of human laziness and understanding drift, so either write the code yourself or give up on reading it.
- Counter-proposals keep prompts really small with step-by-step checks plus manual edits, or limit AI to merge conflicts, test generation, bug hypotheses, test harnesses, and design discussion without 10x claims.
- Guardrail proposals cap PRs at ~400 lines with tests, good descriptions, and two human approvals, plus role- and layer-based rules such as vibe-coding a 4000-line ui.js while hand-writing SQL schema.
- The accountability thread argues engineers remain responsible for Claude's code without corresponding authority, questioning evidence of value and raising unionisation, accreditation, and licensing as collective pushback.
---
## The 5–10% that keeps you grounded
**Covers:** opening comment, lines 3–9

| Claim | Exact detail |
|---|---|
| Coding share on mature codebases | "maybe 5-10% of the work" |
| Productivity gain from delegating it | "basically invisible productivity increase (call it 10% to be generous)" |
| What is lost | "you've now lost tacit understanding" |
| Why review does not compensate | "No amount of half-assed code review (or getting the LLM to generate "code quizzes" etc for you) is ever going to substitute for the tacit understanding you get from doing the 10% of coding yourself." |
| Verdict on agents | "gives people a rush of power and fleeting illusions of increased productivity, but it's a mirage" |
| Middle-ground verdict | "You either need to write the code yourself or completely give up on even reading or attempting to understand it. I just don't think there's any middle ground." |
| Failure mechanism | "Any well-intentioned attempt to preserve understanding of the code will fall afoul of human laziness and understanding drift" |

## Middle-ground attempts: small prompts and assisted tasks
**Covers:** perlgeek, DanielHB replies, lines 15–46

- perlgeek lists bounded uses: LLMs resolve annoying merge conflicts; hand-implement a feature with basic tests then ask AI to review and write missed/lazy cases; for bug fixes has a good hypothesis 80% of the time and otherwise asks the LLM for a hypothesis list, where often (but not always) one is right; plans LLM experiments to trigger bugs in tests; uses LLMs for otherwise-too-low-priority tools, e.g. Claude wrote a RabbitMQ reconnect test harness reproducing rare network-interruption stuck patterns, making the fix tractable; talks through design doubts with an LLM.
- Net effect claimed: "doesn't make me 10x more productive, but I do think it's a net benefit both for code quality and my enjoyment of the job."
- DanielHB counter-tactic: "keep your prompts _really_ small and check the output at each step" plus occasional manual editing when faster than prompting, i.e. "Basically using it as a way to type faster."

## Prompter-as-PM debate and accountability
**Covers:** 4ndrewl / Rapzid / roncesvalles / JackMorgan / mikeocool / theK / i_love_retros / Silhouette thread, lines 49–135

- 4ndrewl: "If you're an LLM prompter shipping products, you're outputs are more akin to a product managers, not an software engineer's."
- Rapzid / roncesvalles / JackMorgan: PMs are in danger; a SWE+LLM encroaches on PM work more readily than PM+LLM encroaches on SWE work; anecdote of PMs vibe-coding a hard-coded idea while the SWE ships a real working version with more features a week later.
- mikeocool: PMs are accountable for the right product while engineering is accountable for "performance, incidents, and security issues caused by their code"; "It's hard to hold an LLM accountable for anything."
- i_love_retros: "Software engineers are always responsible for their code except now they have to be responsible for Claude's code."
- Silhouette: "Accepting responsibility without demanding the corresponding authority is a fool's game"; argues for evolving views on unionisation and accreditation/licensing to protect standards, citing pressure to ship known-junk agent code or ship without knowing whether it works, Jevons Paradox, low-interest-rate/VC funny-money vs current AI funny-money distortions, and endemic burnout, stagnating skills, and low morale.

## Principal-engineer analogy and evidence dispute
**Covers:** solatic / Silhouette / Anthropic-Git / Agile / jlawrence6809 / akomtu / drooby exchange, lines 144–240

- solatic analogy: like a pre-AI Principal overseeing many engineers without reviewing all code, relying on high-level details and review to reduce but not eliminate bugs; "Time will tell whether we were right to move from a system where we trusted humans to understand the low-level system, to one where we trust fancy calculators. But so far, it's working."
- Silhouette rebuttal: "disturbingly little objective evidence" of value; asks where new applications and quantum leaps in quality/performance are given resources pumped in, seeing more counter-anecdotes.
- solatic evidence: "Anthropic's recent blog post about how they replaced Git should be a massive wakeup call," describing a trillion-ish dollar IP company replacing its system-of-record storage layer "written pretty much entirely with its in-house Kool-Aid."
- Silhouette Agile/Cloud comparison: Agile kept code reviews and automated tests and improved incremental development but kept hated stand-ups, over-fragmentation, and discarded pair programming without changing software's fundamental nature; predicts similar LLM consolidation, dev-team pullback when AI firms squeeze financially, and possible unionisation/licensing to resist ship-unchecked-agent-code pressure.
- Future-progress dispute: jlawrence6809 bets continued progress via test-time scaling and post-LLM-revolution hardware speed/cost gains will fix current complaints; Silhouette counters no obvious high-quality training-data source exists, much recent gain came from agentic iterative refinement rather than model gains, some newer models regressed, and agent-workflow problems may not be resolvable.
- akomtu assumption break: prior assumption was that some engineer knew each part or the system was human-comprehensible with explanatory comments; "With AI this assumption is broken. Now nobody understands how things work, and it cannot be understood in principle because the system is a mountain of slop created by some alien intelligence."
- drooby counter-data (staff engineer, 20+ engineer single codebase, heavy AI use): no observed "sleep-walk-engineering"; PRs required small at "400ish lines" with tests and good descriptions plus two human approvals; verify/validate time is "often as fast as or faster than the time it takes for AI to implement"; "we aren't seeing bugs increase with the rate of code increase."
- solatic follow-up: "the fancy calculators do" understand; "I need to go spelunking into the codebase less and less over time."

## Comprehension tooling for review
**Covers:** tptacek / stevenhuang exchange, lines 246–276

- tptacek built a native SwiftUI read-only front end for tree-sitter and SCIP (code-indexing standard) to replace the GitHub PR viewer, adding features caught from repetitive review work such as "show me all the knowable call chains for this function" and "show me every implementation of this trait."
- Principle: "just thinking of things to hide in a PR viewer, just to clear space for the things you need to comprehend."
- stevenhuang parallel practice: PR section "recommended review order" listing the smaller-LoC, most-relevant files/dirs first.
- tptacek workflow: does not hook into GitHub, just pastes a PR number to pull details and reviews outside GitHub; keeps the app running and iterates ideas (e.g. double-click a symbol to highlight it through the function to trace assignments/expressions), noting that five years ago each idea cost hours but now "have a dumb idea, share the dumb idea with the agent managing my app, check back in in 10 minutes, and now my review app is better."

## Layered care: vibe-code UI, hand-write schema
**Covers:** bob1029 and replies, lines 281–347

| Layer | Rule stated |
|---|---|
| HTML/JS/CSS near user eyeballs | "basically entirely vibe coded. I won't even try to reorg the 4000 line ui.js file. I can just redo the whole thing from a new prompt in a few minutes." |
| SQL schema | "still doing things entirely by hand" because "consequences of getting this part wrong tend to be far more catastrophic than something in the UI layer" |
| UI iteration logic | "Most UI code is not long for this world if we are actually putting it in front of live customers. The less emotionally & economically attached to it we are, the better"; "A total overhaul is always but a single prompt and 5 minutes away" |
| Dissent | NorwegianDude warns LLMs are bad at frontend usability/performance validation; smetannik says this is why "modern web experience is terrible"; dawnerd says "This attitude is why websites and electron apps have gotten so bad"; jdthedisciple replies "we don't review UI. Nobody cares as long as it looks right and feels smooth" and "pick svelte and make it efficient." |
