[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Build Systems for Robustness, Like Delegating to Human Engineers
**In one sentence:** Treat AI-written code like delegating to human engineers or managing a product as a product owner/manager — accept that bugs are inevitable and build resilience systems (tests, observability, rollbacks, canaries, feature flags, backups, doc gates, and peer review) so you can ship code you do not fully understand line-by-line.
## Key points
- Build systems for robustness as when delegating to human engineers: tests are described as just an important but small part, alongside ownership, examples, peer reviews, and clear division of responsibilities.
- Adopt the product-owner posture: know your models and harnesses like a team, understand strengths and weaknesses, insist on automated testing plus hand verification, and judge by results rather than implementation while extracting and testing uncertain assumptions.
- Assume shipping bugs is a given because human engineers do it constantly; the protection comes from resilience systems — tests, canaries, rollbacks, feature flags, observability metrics/alerts, backups/point-in-time restore, and staging soak.
- Differentiate risk by area and stakes: low-stakes cases (e.g., like counters or reposts at Meta) tolerate AI speed tradeoffs, while ledger/money-movement code, account systems, or otherwise important code needs proper review, with some commenters refusing to ship anything they do not understand.
- Enforce checkpoint gates with design docs: Feature Design documents, Implementation Plans, RCA plus fix Implementation Docs, and a global Architecture and Design document with sub-component docs kept in synch after every feature or fix.
- Use layered verification: lead with examples (not just skills.md or what-i-want.md), peer review across agents or across models with disagreements surfaced, agent roles (manage/build/review), type constraints that fail loudly at compile time, simplification passes, and actually using the product.
## Opening guidance: robustness over line-by-line reading
**Covers:** chunk opening list ("Build systems for robustness, like")

| Guidance | Mechanism stated in chunk |
|---|---|
| Build systems for robustness, like delegating to human engineers | Tests are just an important but small part; take ownership |
| Lead with examples | Not just skills.md or what-i-want.md; "It cannot understand your abstractions" |
| Peer reviews | Across agents or across models |
| Clear division of responsibilities | Context engineering — Agents/SubAgents |

## Product-owner and manager analogy
**Covers:** seer; AbrahamParangi; jiejingzhang; sashank_1509; lacker comments

- seer frames it via product owners: they "definitely didn't know how to code, but they 'shipped' results regardless," developing relationships with engineers, understanding strengths and weaknesses, insisting on automated testing, hand-verifying results, and pushing to "extract the uncertainties" when an assumption proves untrue.
- The prescription is to slowly build understanding of what is possible, push back, not approve blindly, and rely "on results to guide them not the implementation."
- Direct quote: "you need to know your models and harnesses (e.g. your … team). You don't need to know the specifics of the code but doublecheck with different personalities if the assumptions are correct, test them."
- Direct quote: "ultimately shipping bugs is a given , human engineers do it _constantly_ it's the resilience systems you build around that which saves you, tests, canaries, rollbacks, feature flags, everything we already know how to do - just use that and imagine yourself the product owner."
- AbrahamParangi compares managing a team to managing agents ("managing agents is far easier"), saying one only has "the illusion of control," so contain worst outcomes and judge net efficiency/efficacy accepting they will "never be perfect."
- jiejingzhang applies team-management experience: a good team has people more skilled than the leader, so tell them the objective, how it will be judged, importance, resources, and time; claims managing many coding agents this way feels efficient, "even think they have much output then a 10 people team in old times" and "10x more efficient if old member have same coding agent."
- sashank_1509: "the job is now that of a manager with worse but more obedient underlings that you need to micromanage," calibrating review depth by task — sometimes read/write every line, sometimes "just test the feature."
- lacker recalls becoming an engineering manager approving production without understanding code the way a code author does: "With AI, now every software engineer gets to feel this way."

## Resilience systems: tests, observability, rollback, scope control
**Covers:** nisanthan; linsomniac; browningstreet; platformkaviar; espeed comments

- nisanthan lists: "Tests, observability metrics/alerts, and backups," with worst-case rollback "to a point-in-time where the system is stable," calling it a tradeoff for "increase in speed of features to market"; conditions comfort on industry, contrasting ledger money-movement apps versus "incorrectly handling like counters or reposts at Meta" as "low stakes."
- linsomniac, from Operations, says 95% of what is shipped to production is not self-written code and much is not understood, covering "tens of millions of lines of code" (Linux kernels, userspace, app servers, databases, monitoring); comfort comes from "testing, monitoring, soaking in staging and promoting to production."
- browningstreet limits exposure: two iOS apps in the App Store with high-exposure surfaces removed — "neither use accounts because I don't want to manage account systems" — plus internal apps/systems, shipping LLM output only where code does not run in user-accessible areas; "And tests, of course."
- platformkaviar notes working as System/Platform Engineer with "90% proprietary products" where "Understanding just enough" is a skill, unchanged by building more in-house: "we just don't have time to dig into every line of code."
- espeed emphasizes types as constraints: "Typestate when functions mint witnesses that can only come from it and are required to proceed and newtypes where you use custom types instead of strings so the agent can't forget," plus forcing the agent to use an implementation rather than reinventing the wheel, described as "a much smaller target to optimize" with constraints that "fail loudly at compile time."

## Verification, review, and grounding practices
**Covers:** lp92; petesergeant; spike021; alkonaut; thillel; yokto; nickabe; quibono; biggestriverman; imron; sshah03 comments

- lp92, building combined Aero sim/CAD/CAM for Group 1 to 3 winged UAVs, asks Opus/Gemini to explain unknown parts and independently verifies; requires for every new feature a Feature Design document plus Implementation Plan, for every fix an RCA document plus fix Implementation Doc, and a global Architecture and Design document with sub-component docs "always kept in synch after a new feature or bug fix," noting this overhead creates "check point gates" that catch misunderstandings before code edits and grounds future work.
- petesergeant: for important code ("much isn't"), uses Matt Pocock's /grilling, then agent peer-review with other agents surfacing disagreements, focusing own time on design questions without obvious solutions; satisfaction judged "by the ways it breaks, and by how agents who weren't part of the original committee describe it."
- spike021 iterates on feature implementation plans with Claude/GPT, requires many tests with tests updated when functionality changes, reviews changes, asks for explanations, and has the agent make disliked changes.
- alkonaut aims to understand WHAT rather than exactly HOW — large-scale design choices and how it is tested — saying even a "20 file 5k line change set" can be grokked at high level, and expresses more confidence against hidden off-by-one issues in LLM code than in colleague/self-written code.
- thillel: "differentiate between different areas of your code. you need a system in place making sure that some areas get proper review. other areas can go with agent review or more 'vibe coded'."
- yokto simplifies LLM code (removing unnecessarily handled edge cases and new vocabulary where simpler existing vocabulary suffices) and runs a /simplification-check skill after large changes to surface murky areas and accelerate review.
- nickabe recommends giving the LLM a design to follow plus "actually using the product you've asked it to build," noting pre-AI developers often claimed completion without testing inside the app.
- quibono plants "1-3 bugs into the code it writes (depending on the size of the MR)," from simple one-offs to structural issues, with minimal hints, as honour-code reading practice; otherwise reads tests to check "they fail without the code / fix" and that setup makes sense.
- biggestriverman designs process for more code than can ever be read, using https://github.com/mhalstrom/maximizepm with four takeaways: an agent to manage agents, durable task/dependency management, agents with multiple roles (manage, build, review), and self-management across projects.
- Tool pointers cited: https://github.com/imron/crt/ (imron local code review tool) and https://github.com/sshah03/perspica (sshah03 gist-of-complex-changes tool); nunez asks "Wasn't this supposed to be what Gas Town was meant to solve?"

## Counter-position: do not ship what you do not understand
**Covers:** aussieguy1234; josef_chmel; markus_zhang; pratikdeoghare; internet2000-ryandrake-bigstrat2003-platevoltage thread

- aussieguy1234: "I would never ship code I do not understand, no matter who or what wrote it," calling it "the road to hell" and predicting Meta will hire to fix resulting issues.
- josef_chmel: "Simply don't ! You are still responsible for code you are shipping. Generated by junior or AI." Reports building an AI-agent orchestrator and a public opensource service with "142 pull requests, 137.8 hours of AI work ~ 393 hours human work" at https://github.com/jchsoft/mcp4mail; personally checks diffs/PRs occasionally, relies heavily on tests, but claims ability "to understand every line of shipped code."
- markus_zhang still reviews every line where possible and pushes overcomplicated business logic (e.g., "four layers of CASE WHEN THEN ELSE END") to the next layer so each layer stays simple; ignores others' 5K-lines-per-day pushes, and for own projects has AI design architecture/steps while self-implementing as senior engineer.
- pratikdeoghare self-tests comprehension by withholding one of 5 requested buttons (tells Claude only 4, implements the fifth solo as if newly joined) and by implementing backend/frontend separately then connecting them; "I will never ship without looking," returning later to read code because understanding "makes you much faster."
- internet2000 notes shipping un-understood StackOverflow copy-paste: "if it works it works." ryandrake replies "It works" is "the lowest possible quality bar," criticizing mountains of barely-working output accelerated by LLMs. bigstrat2003 adds LLMs "sneak errors in that a human wouldn't make" beneath surface-appearing function ("tech debt dragons"). platevoltage asks whether professionals should ever do the not-understanding part.

## Abstraction and adaptation debate
**Covers:** joshmlewis-bigstrat2003; westurner; IAmGraydon; oladeji_olaleye comments

- joshmlewis argues layers of abstraction have long hidden details (frameworks, database adapters, languages compiling to machine code/bytecode, kernels), and agents now write better-than-average code so humans program in natural language on higher-level decisions; sloppy output is a "skill issue," requiring systems with standards, checks, balances, test and QA before production, and warns non-adopters will be out-leveraged except possibly critical infrastructure/financial institutions.
- bigstrat2003 disputes this: "LLMs are still noticeably worse than a typical (competent) human programmer," and judges tools by results: "If a tool gives bad results, as LLMs do, I don't use it."
- westurner treats incomplete whole-system understanding as normal, citing unqualified-to-validate Lean4 work (Layer Coding QEC derivation, Positive Grassmanians, Fresnel-Kerchhoff correction to Parallel-Axis theorem, Huygens intensity for double-slit interference) while letting the model tutor via visual proofs and formal/logic tooling; warns of overload, complexity growth, embedded mistakes, and LOC-per-day volume.
- IAmGraydon compares to startups where non-coding founders ship via engineers, now with a smaller structuring team plus LLMs, suggesting the questioner's validation job "is already being done for you."
- oladeji_olaleye: engineering was never coding but "using structured systems to solve problems"; AI clarifies this, and failure comes when the problem-solving system is "faulty, unstructured or inaccurate due to negligence."
