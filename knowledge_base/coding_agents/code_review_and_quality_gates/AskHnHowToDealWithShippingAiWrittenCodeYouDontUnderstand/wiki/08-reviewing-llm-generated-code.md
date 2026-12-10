[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reviewing LLM-Generated Code
**In one sentence:** Making engineers review LLM-generated code will catch some errors and vulnerabilities but can still leave insanely dangerous hallucinated code, sparking debate over whether every line must be checked, whether testing suffices, and who bears responsibility.
## Key points
- Review catches some errors and vulnerabilities but may miss rare, brain-dead, security-shattering hallucinations such as a `sum(a,b)` that deletes a home folder or a delete method that skips SQL `WHERE`.
- The g-b-r / JodieBenitez exchange frames the core disagreement as average output (JodieBenitez: 2026 LLM output beats 25 years of human slop on readability, performance, and security) versus worst output (g-b-r: an honest human will not write completely senseless, security-shattering code, so even rare LLM failures justify checking all code).
- JodieBenitez argues line-by-line verification is unnecessary and should vary by domain, citing decades of shipping libraries with real human-made bugs without reading every line; g-b-r counters that libraries had human authors, user review, and legal risk, while LLM code can only be looked upon by you.
- Testing is presented as insufficient: it does not verify design, scalability, performance, or reusability; AI-generated tests for AI-generated code leave both ununderstood; and LLM-written tests from the same task are called "less than worthless" unless a human reads and fully understands them.
- Economics splits the thread: p_kuni defends on-demand understanding for usual business CRUD apps (agent fix <10€ versus in-depth PR review at 100–1,000€, with care reserved for architecture, interfaces, and data) while plastic041, blub, and bigstrat2003 call unread reviewed-to-customer shipment gross negligence, malpractice, and a matter of responsibility rather than quality.
- Psychology and practice notes include egorfine's claim that reading AI code is morally taxing because it reveals a mess to scrap, JackMorgan's variable-reward/loot-box addiction framing with a review-every-line rule, and jaggederest's view that LLMs already exceed nearly every engineer at programming per se so reading is for operational/strategic forest-for-the-trees errors and learning.
---
## Review catches some, misses hallucinated danger
**Covers:** opening claim lines 1–4

The chunk opens with the thesis that review helps but does not solve hallucination risk:

> "Making them review LLM-generated code will probably catch some errors and vulnerabilities, but could well leave there insanely dangerous hallucinated code."

Concrete danger examples given later in the thread:

| Example | Mechanism |
|---|---|
| `function sum(a,b)` deleting home folder (egorfine) | Tests check `sum(1,1) == 2` but miss unrelated destructive side effect |
| "delete this record" skipping `WHERE` in SQL (egorfine) | Prompt prioritizing performance yields destructive query; "LLMs have no clue" |

## Average vs worst output: g-b-r vs JodieBenitez
**Covers:** lines 7–121

JodieBenitez position:

- "I've been dealing with so much human slop (including mine) for the last 25 years that what comes out of LLMs in 2026 is an absolute relief."
- "Current LLM output is so much better than what I or my colleagues used to write, on every levels. Better readability when properly steered, better performance, better security, everything."
- Dangerous nonsense is "very rare (and rarer than at the beginning of this year)"; "checking each line is definitely not necessary and the amount of verification should be adapted to your domain."
- Libraries precedent: "We've all been using libraries for decades with very real (and not rare at all) human-made bugs in them and almost never verified the code by reading each and every line."
- Summary rebuttal: "All your points so far boil down to the idea that the average LLM output is worse than the average engineer output. Sorry, it's not."

g-b-r position:

- "However bad 'human slop' can be, an honest human is not going to write the completely senseless, security-shattering code that an LLM can output..!"
- "it's going to spit brain-dead, extremely dangerous nonsense sometimes"
- "However rare it might be, do you agree that it justifies checking all of the code?" / "How can you verify the code if you don't verify 'each line'?"
- "even for the most frivolous domains, in most cases malicious software can cause a lot of damage (for on example on older systems), so it is irresponsible to not check it"
- Libraries differ because "if honest don't add obviously devastating code," open-source libraries may be user-reviewed, commercial libraries face legal risk, while "LLM code instead can only be looked upon by you."
- Summary rebuttal: "No, they boil down to the idea that their worst output is tremendously worse and more dangerous than the worst output of the average (honest) engineer."
- JodieBenitez closes that framing as "pure FUD."

g-b-r also adds a two-group psychology claim: developers split between those who enjoy code's mechanicality/predictability versus product/money focus, and between those who feel responsibility to protect users versus those who treat harm as the user's fault; limited capability or forced speed can make average LLM output better than personal average code.

## Libraries, compilers, and abstraction analogies
**Covers:** lines 410–488

Challenge (spongebobstoes, Dumblydorr, jlawrence6809):

- "why does someone have to read it?"
- "we don't read the assembly code produced by the compiler, nor do we read the code of all open source dependencies, yet we can successfully build software"
- "Do you read all libraries and basal low level code beneath your projects? Do you understand fully the entire stack from you to silicon? If not this is just more layers of abstraction."
- "when something the LLM wrote goes off the rails sometimes you have to look at code to debug too. But you don't need to make reviewing the code standard practice anymore than reviewing assembly code before shipping."

Rebuttals:

- plastic041: "The reason we don't have to* read the code of compilers or oss libraries is because the developers who created them have reviewed it to ensure that it works. But if you don't review your own code, who will?"
- bigstrat2003: "those things are either deterministic output, or produced by someone that was actually good at programming. LLMs are neither. If you don't read every line of code they produce, you are committing professional malpractice."
- userbinator: "When you actually have to debug, you sometimes need to."
- frankzinger / plastic041: "Code review done properly plays a very big role in ensuring programs are correct. Everybody knows how hard it is to get complete test coverage. You need layers." / "Code review __and__ testing."
- jaggederest dissent: "LLMs, natively, are better at programming than nearly every professional software engineer, full stop." Read not to beat them at programming but because "they may have missed the forest for the trees at the operational or strategic level, and so that you can learn from them"; "like trying to beat the engine in chess now."
- cdelsolar: "Opus 5.5 is almost paranoid about testing literally all its assumptions. It's already a better coder than me and I've been doing this for 30 years."

## Testing is not enough
**Covers:** lines 153–253, 488–514

Guardrails/testing proposals:

- onion2k moved project guardrails into portable skills/repo with many levels of testing; goal: "say with a good level of confidence that a change didn't break anything. It might be the wrong change, and it might be crap code, but I can ship it without anything blowing up."
- tesin reports AI-written app guide plus naive UAT testing clears "knuckleheaded things that would waste human UAT testers time."
- mbesto asks about a "QA factory" of VM/real-desktop/real-browser agents mimicking real-user timing in pre-prod.

Objections:

- mrheosuper: "Testing just solves a small set of problem with not reading the code. It does not solve scalability or performance," and optimizing to pass tests can discard designed architecture.
- AstroBen: "How do you test code that you don't understand? Black-box e2e testing isn't suitable, or practical, for a lot of applications. Unit and integration tests generally require you to understand the code."
- senderista: "Testing doesn't verify the design."
- adamddev1 / yjftsjthsd-h: testing as "dynamic verification" versus formal verification; "tests only check or verify a small sample of possible cases or inputs. They can never show that the program is correct. (Famous Dijkstra statement.)"
- crabbone two reasons testing fails: (1) writing tests takes more time than code review, AI-generated tests mean "both the code you don't understand and the tests you don't understand," plus test runtime can exceed code-writing time, erasing AI speed gains; (2) testing misses reusability — without understanding, a small modification/generalization for reuse is missed. Invokes Dijkstra's structured programming as response to code "we don't understand": programmers "can't even anticipate all the potential problems to be found in a 16-bit adder," exhaustive testing is prohibitively expensive, so restrict to easier-to-understand programs; calls for an AI harness imposing understanding-preserving boundaries, "absolutely sure that testing isn't it."
- martin828: "any test that was written by an LLM as part of the same task that created the feature is less than worthless. especially if no human reads AND fully understands the tests."
- spongebobstoes counter: "code review isn't why programs are correct. careful testing is"

## Responsibility, regulation, and CRUD economics
**Covers:** lines 255–408

Must-read stance:

- plastic041: "You must read the code before shipping it to production." / "At least one person in your company should be able to explain the code!" / "'We have tests.' They could help. But don't rely on them entirely because there's a high possibility that the tests are wrong." / "this is less a matter of quality and more a matter of responsibility." / "The comments are horrifying. They do everything they can to avoid reading the code they are responsible for."
- Aeolun dissent: "You just need to be reasonably certain it works to specification. That was always the case, with or without LLM generated code. If anything I now have a lot more confidence in some of the code produced because the lower bound has become the LLM."
- blub: "Releasing something to customers which hasn't been reviewed by any human is gross negligence." / "This profession really needs to be shaken up by regulators."
- rTX5CMRXIfFG9: regulating mostly non-critical CRUD output ignores macroeconomics.
- aiisjustanif: PCI/payment survivors (Shopify, airlines, rental-car firms, banks) can prove 2-party review on PCI code; regulating an ESPN Fantasy Football feature "seems silly."
- jlawrence6809: testing success may be all the "review" required; own-company pre-LLM bug severity rate was higher.
- p_kuni CRUD economics: "why would I need to know my code? It's vastly cheaper to understand code on demand, than digging into every single line of code preemptively." Reserves care for "architecture, interfaces and data, as they have a high cost of failure." Quantifies: "asking an agent to fix it costs less than 10€. Properly reviewing a big PR costs somewhere between 100-1.000€."
- globular-toast: if only CRUD, prior hand-coding wasted time given no/low-code options; real frameworks are used because "it's never just CRUD" — business rules, async tasks, caches — requiring understanding for correct results.
- spacebanana7 / egorfine / rTX5CMRXIfFG9 / globular-toast exchange: whether Claude resists dangerous code ("significant pushback"), egorfine says it drifts there alone, rTX5CMRXIfFG9 blames bad tests/prompts, globular-toast parodies: "'This thing is intelligent.' / 'But it did something stupid.' / 'That's because you treated it like it was intelligent, you have to treat it like it's stupid.'"

## Why people avoid reading: comfort, addiction, and team split
**Covers:** lines 320–358, 488–528

- egorfine: "The reason is simple. It's extremely morally taxing to read the AI code and realize this is a mess that has to be scrapped." Comfortable alternative is the "church of 'I don't read code anymore'": "1. You can ship fast 2. You can feel good about yourself 3. You avoid facing the uncomfortable truth 4. You get support from fellow believers" plus aiisjustanif addition "5. You do whatever works to Meets Expectations."
- JackMorgan: unaddressed "addiction-forming variable reward from pulling the LLM handle and sometimes getting what you want, sometimes getting garbage, and sometimes being thrilled. It's like opening loot boxes for a living." Review feels like drudgery; self-describes as "in the review every line camp."
- boogieknite: 4-person team split between vibe coders and every-line reviewers; senses evangelist coworkers fit points 1, 2, and 4.
- nexus2045: "Reading code is no longer the right level of abstraction to focus on with our limited brainpower everyday. Your reading of code is primarily to increase your feelings of conviction, code correctness is secondary."
- swah: "But the code always 'looks' correct.. its a hard job!"
- larsonian: "'Oh, as long as I understand what it's doing on a high level, it's fine'. Good thing the devil's never in the fucking details, then."

**Covers:** chunk 08-making-them-review-llm-generated-code-will, lines 1–528; planned page 08-reviewing-llm-generated-code.md per plan.md.
