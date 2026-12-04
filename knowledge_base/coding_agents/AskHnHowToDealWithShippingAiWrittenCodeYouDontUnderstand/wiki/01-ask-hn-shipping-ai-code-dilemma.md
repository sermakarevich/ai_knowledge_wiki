> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Shipping AI-written code you don't understand: the dilemma
**In one sentence:** A Meta engineer's viral discomfort at shipping AI-generated black-box code sparked HN debate over whether to enforce human design-first control, bite-sized reviewable jobs, or accept partial high-level-only understanding as the new standard.
## Key points
- The opening post cites a Meta engineer who feels uncomfortable shipping fast-moving AI code as a black box, understanding the high level but not every detail, and asks how much understanding is enough before moving forward.
- The thread metadata records 628 points and 766 comments on a post by rzk, showing large-scale engagement with the discomfort question.
- Commenter bitwizeshift argues for never letting the LLM design code, instead creating the full hierarchy of abstractions and actors up front and letting the LLM only implement the gaps, saving tokens and preserving long-term maintainability.
- Commenter davepeck describes English-only agent sessions as leaving "fractally busted" misunderstandings at every level, and counters with a shared Python scratch sketch using `pass` and `...` to pin signatures, fields, and invariants before pushing changes into a larger Rust+Tauri app.
- Commenter stickfigure reports a bite-sized user-story workflow with 10–15 minutes of question-driven design discussion before saying "do it," claiming 10X or more pace gains while never shipping code not understood and doing all commits personally.
- The chunk shows review and incentive strain: one senior engineer says it is impossible to review thousands of new/changed lines a week and just approves PRs, while another cites internal vs. external quality debt where leads ship barely maintainable code then leave it as the next person's problem.
- Tangential subthreads debate FAANG work norms, prestige hiring, and career exits, including 40/50/60-hour weeks over 21 years without breaking 200k base versus 300k base for 10-hour weeks, and several engineers considering healthcare or electrician retraining.
---
## The opening question
**Covers:** Post header, rzk prompt, Meta engineer LinkedIn quote

| Fact | Value |
|---|---|
| Title | Ask HN: How to deal with shipping AI-written code you don't understand? |
| Points | 628 points by rzk, 10 days ago |
| Comments | 766 comments |
| Linked source | LinkedIn post from Meta engineer Ali Hamie |

Verbatim core of the complaint:

> "I'm an engineer at Meta and I never felt this uncomfortable doing my job. I'm writing code these days and it all feels like a black box. This new standard of shipping with AI is moving so fast that if we're going to spend our time checking each line of code, it's going to take forever. That means you can end up with systems you've built where you don't truly understand how all the code works. You understand the high level, but not every detail."

The explicit question carried forward:

> "I'm used to understanding what I'm building. Now I'm trying to figure out how much I need to understand before I'm comfortable moving forward. Are other engineers feeling this too?"

Follow-up prompt from rzk: "How are you handling this?"

## Design-first answer: human owns abstractions, LLM fills gaps
**Covers:** bitwizeshift thread and direct replies

Claim: don't let the LLM design at all; human creates the full hierarchy of abstractions and actors, at UML level, then makes the LLM implement those gaps.

Mechanism cited:
- Human knows each unit's responsibilities and interactions even without knowing each unit's implementation.
- LLMs are described as "HORRIBLE at writing decent abstractions" and producing unmaintainable code requiring bigger refactors as requirements change.
- Up-front planning takes a few hours but uses fewer tokens, eases the LLM's job, and lets any suboptimal implementation be swapped later as long as the abstraction is right.

Supporting replies:
- davepeck agrees design-it-yourself matters but says UML is only one level; uses a scratch Python file or repo shared with Claude, where Python reads like pseudocode and `pass` and `... (Ellipsis)` skip unimportant parts while pinning method signatures, domain-model fields, and key invariants where it matters.
- throwaway219450 endorses pseudocode plus breadcrumb comments and an hour or two of pre-existing code before handing over control, saying even invalid syntax with guiding comments beats blind model implementation.
- fasterik calls this basic software design principles and wonders whether non-adopters are primarily juniors or leaking into senior levels.

## Fractal errors and bite-sized control
**Covers:** davepeck "fractally busted" framing; stickfigure, zahlman, jasonjayr, Shorel replies

Verbatim framing from davepeck, quoting a friend:

> "fractally busted" when it's wrong at every level, from single lines all the way up to the design of the system's main interfaces.

Applied to AI: a long English-only coding-agent session covers a lot of ground but leaves out details at every level, so the resulting misunderstandings are fractal too.

Counter-workflow from stickfigure:
- Bite-sized jobs about one traditional user story.
- 10–15 minutes discussing implementation, almost entirely asking questions ("How would you do Xyz? What about this problem?").
- Both AI and human reach shared understanding, then "do it."
- If the plan isn't fully understood, do the work then discuss afterwards and rework as needed.
- "It doesn't commit code. I do."
- Claimed result: "easily 10X'd or more my pace of development" while "never ship something I don't understand."

Related scale notes:
- zahlman: models will sketch designs in Python during proposal, supporting "what if we did xyz instead?" toward a full prototype, but that observation is at <1kloc scale.
- jasonjayr: larger features should be chunked into manageable functions assembled at higher levels, whether guiding LLMs or junior humans.
- Shorel: best results from writing 100% in one language then having AI port it to another language.

## Incentives, review overload, and career tangents
**Covers:** swatcoder through end of chunk 01

Incentive critique:
- swatcoder: most industry staff, even FAANG seniors, have little design experience after a decade of pulling JIRA tickets and pasting least-change patches ~10 hours/week.
- rdevilla: incentive structures reward slopping barely maintainable code meeting external quality while neglecting internal quality (citing Freeman & Pryce 2009), leaving technical-debt strain two years later to the next owner.
- BobbyTables2: the original product manager likewise banks the bullet point and promotion while watching from a safe distance.

Review overload and exit talk:
- birdsongs (Senior engineer, 10 YOE, patents, 3 years at a unicorn): "it's impossible to review thousands of new/changed lines a week. I just approve PRs, because I have to," has quit caring about quality after vocal complaints, and is considering becoming an electrician.
- NLP anecdote: a third-round interview allegedly asked about "Natural Language Programming" meaning Claude/GPT; birdsongs laughed, clarified as LLMs, and got no callback; hathawsh objects that NLP means Natural Language Processing and LLMs are only a subset.
- Career-exit replies: annzabelle plans retraining from tech into healthcare and debates nursing vs. PA school vs. medical physics vs. med school; Fantosism reports 6/30 of an O Chem II class are former software engineers.

FAANG work/prestige digression (verbatim numbers preserved):
- WesleyJohnson: 40/50/60 hour weeks for 21 years without breaking 200k base vs. belief others make 300k base on 10-hour weeks after memorizing LeetCode.
- Replies dispute whether pedigree, cultural fit, luck, or social signalling drives hiring, without resolving it in this chunk.

**Covers:** Opening question on discomfort shipping AI-written black-box code and how much understanding is enough; chunk 01 of HN item 50151036 (628 points, 766 comments).
