[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Not 1 in 1000 Software Engineers
**In one sentence:** The chunk debates whether LLMs are just like compilers — black boxes almost nobody can debug internally but manageable through systematic harness debugging, evals, releases, gates, testing and design responsibility — or fundamentally different because model weights are unreadable, AI bugs are far more frequent than compiler bugs, and shipping AI code can mean nobody understands it.
## Key points
- The opening claim is that not 1 in 1000 software engineers can debug a compiler, and similarly almost nobody can debug agent failures, so for the vast majority both are black boxes.
- Systematic LLM debugging described in-thread means inspecting model inputs at the trace level to separate context-construction failures from model deficiency, then collecting failure examples, building eval sets, and running ablations.
- The counter-argument is that harness debugging is ordinary software debugging, not debugging inside the model, and there is no LLM equivalent to "this LLVM release fixed a code generation issue on platform X relating to situation Y."
- The rebuttal equates LLVM releases with frontier-model releases: concrete issues are identified, evaluated against, RLVR'd on, and fixed in a new release, including self-serve fixes on open-source models given resources.
- The weights-as-black-box objection holds that even at similar byte size, LLVM source remains human-readable while model weights are binary data with no semantic content when examined plainly.
- The management/responsibility thread distinguishes "I don't understand all the code" from "nobody understands all the code": human teams retain distributed understanding and shared legal responsibility, while AI shipping puts full responsibility on the AI user named on the commit.
- Practical coping mechanisms reported are policy gates plus quality gates (testing, linting, PRDs, cyclomatic complexity), long planning plus massive testing (one reporter cites a hours-long release gate on 5 architectures over ~6 months), risk-proportional review, and using one AI to generate and another AI to review/explain.
---
## Compilers vs LLMs as black boxes
**Covers:** opening "Not 1 in 1000" claim through solidasparagus / crabmusket exchange (9 days ago – 7 days ago)

| Position | Mechanism stated in chunk |
|---|---|
| Same black box | Vast majority of engineers cannot debug either a compiler or agent failures. |
| Systematic black-box LLM debugging | Trace-level input inspection → context vs model root cause → failure examples → eval sets → ablations. |
| Fundamentally different | Harness is ordinary software; inside-the-model behavior has no discrete human-readable fix record. |

Verbatim quotes:

> "Not 1 in 1000 software engineers has the ability to debug a compiler. And you can absolutely debug agent failures, but similarly almost no does. In both cases for the mast majority of engineers, they are black boxes."

> "You look at the inputs to the model at the trace level to root cause context construction vs model deficiency. You collect examples of the failure cases, build eval sets, and run ablations. That's black box debugging, but systematic debugging nonetheless."

> "The model itself is more or less a black box - if tokens come out that you don't like, it seems like there's no equivalent to 'this LLVM release fixed a code generation issue on platform X relating to situation Y'."

> "Why is an LLVM release any different than a frontier model release? Well known, concrete issues get identified, evaluated against, RLVR'd on, and a new release comes out that doesn't have that issue."

> "Would you reject the characterisation of model weights as a black box then?"

Other claims in this section:

- LLMs are "simply complicated," not magic outside control; identifying issues, building evals, running ablations, and producing a model without that deficiency "happens every day."
- One commenter states coding agents "are not idea compilers, they are idea upscalers."
- A direct challenge asks how many times the average programmer has noticed a compiler-introduced bug versus found a bug in AI-implemented code, concluding "Stop drinking the cool aid and compare compilers with ai models."

## Assembly, CS education, and abstraction level
**Covers:** LPisGood / teirce / Scene_Cast2 / jvans / oxi113 / claytongulick / pnt129 / mongrelion / choppaface comments (10–8 days ago)

- Claim: any quality CS program has students do assembly for about a year plus theory; one reporter covered raw theory through architecture and assembly up to Python and Haskell, distinguishing a CS program from a SWE program.
- Claim: a quality ECE program goes lower still, from ALUs down to electrons and holes in semiconductors.
- One early-career report: a few weeks coding assembly helped understand CPUs and is recommended to early-career engineers; another says assembly is fantastic for understanding execution and chip architectures, fun on tiny 8-bit microcontrollers like the AVR, including exact clock-cycle counting that once debugged a bit-banging serial interface with randomly wrong characters.
- Counter-view: this low-level work is only needed in early days unless the work requires it or is enjoyable; developers should keep high-level understanding, orchestrate, plan, and make choices while "AI do the details."
- Direct counter: "No need to code in Assembly, just the same high level language you're using agents with."
- Framing claim: "I don't think llms are an abstraction - they're a delegation."
- Related practice claim: juniors are advised to reinvent the wheel to learn from the pain and then profit from reusable components; "You have to read through thousands of lines of code and write some more yourself to get good at programming."
- Caveat on the assembly analogy: it is not that abstracted from the higher-level language, at least not for prompt-to-webapp; consequences of design and implementation details matter because "Sonnet-class models can often miss these more easily than Fable-class"; refactoring and bug-fixing is faster than ever, so "LLM coding is actually quite a bit different than having a compiler. In ways we're still seeing?"

## Gates, principal-engineer responsibility, and delegation
**Covers:** mfjordvald / crabbone / ozgung / joshmlewis comments (9–10 days ago)

- Beyond "design while AI builds like junior engineers, then review," the job also includes designing tooling and feedback loops so AI improves over time.
- Two gate types named:
  - Policy gates: how the AI should act, plus a feedback loop checking adherence.
  - Quality gates: how the AI verifies correctness — testing, linting, PRDs, cyclomatic complexity.
- Claim: modern AI engineering is improving this system rather than manually reviewing output; staying only a human-in-the-loop reviewer is "where people lose all hope in still being software engineers."
- Principal-engineer analogy rejected: resemblance exists but the difference is whose name is on the commit and who embraces responsibility for failure; a PE at most shares responsibility with the actual author, while the AI user is always responsible for agent-written code.
- Supporting distinction: with a PE, an underling under contract bears legal responsibility and at least believes they understand their code; with AI, "there maybe nobody" who understands it.
- Precedent cited for already-shipped "magic" code: a bank-partner credit-check formula nobody could explain but extensively used in testing to validate results, and the folk tale of DB2 containing a binary blob whose Assembly source was lost.
- Regulatory prediction: regulators will tighten control over programming because of AI, potentially requiring companies under threat of criminal punishment to vow they understand product code; very few software criminal-negligence findings exist today.
- Two open questions raised:
  1. How to develop Principal Engineer skills, since designing and communicating design correctly is not straightforward.
  2. Whether forcing AI into an arbitrary workflow helps, since RL-trained systems may perform better their own way and forced workflows may confuse and reduce performance — called a "Bitter Lesson" adapted to SWE.
- Delegation description: lay out overall direction, architecture, and high-level behavior, delegate implementation and lower-importance decisions to agents; develop intuition to spot incorrectness from snippets and agent questions; models are weak at setting direction and designing cohesive user experiences across complexity, so those take most of the time while code writing is delegated.

## Letting go of line-by-line understanding at scale
**Covers:** koliber / tcgv / spacedcowboy / aurareturn / yulaow comments (10–9 days ago)

| Reporter | Exact numbers / mechanisms stated |
|---|---|
| koliber | Former employee nr. 1 / lead; later oversaw 50+ engineers with only high-level understanding; now uses one AI to generate from a design plus another AI to review the PR, asks for explanations/ratings/alternatives, intervenes or scraps and restarts; says at Opus / ChatGPT Sol and higher models AI on average makes fewer mistakes than humans did; slip-throughs attributed to rushing, i.e. process/management failure; review effort scaled to danger and rollback difficulty. |
| tcgv | Own code feels intuitive/correct; reviewer sees it critically and less trustworthily; at multi-team scale a manager cannot review every line and must use product/QA processes, architecture/design, principles/best practices, and comprehensive automated testing; developers move up to "coding agent managers." |
| spacedcowboy | Autovectorising-compiler project; "bazillion tests," real non-trivial compiled programs, hours-long pre-release gate on 5 different architectures; long planning with corner cases and test design, then overnight agent work; still reviews but admits missing things in complicated check-ins; prefers small contained check-ins; ~6 months of this working; code quality fairly high, possibly from upfront planning; compares it to learning a colleague's idiosyncrasies. |
| aurareturn | Reports the same approach with fewer mistakes and fewer outages than before. |
| yulaow | Cites Blind reports that META engineers spend no time in long planning or implementation-plan detail and could not anymore given how many parallel PRs they must manage. |

Verbatim quotes:

> "So far I've written more code without an outage this way than ever before with a team of human developers."

> "The more dangerous a decision and the harder it is to roll back, the more time I spend reviewing it."

> "So now developers are moving a bit higher up the tactical/strategic scale and facing challenges that used to be handled only by technical engineering managers. We've become coding agent managers now."

> "I try to keep checkins small and contained, but sometimes that's not easy to manage alongside the 'don't break stuff' rule as well."

Loneliness note: one commenter says working this way loses the satisfaction of seeing juniors grow, ask questions, struggle, and have breakthroughs: "I liked working with people. It's a lonely road ahead." A related reply expects juniors at least to understand their work and have a stake in the outcome.

## "Nobody understands" vs distributed understanding and on-demand explanation
**Covers:** crabbone / koliber exchanges (8–7 days ago)

- Objection: there is a "huge, insurmountable void" between "I don't understand all the code" and "nobody understands all the code"; in the human case the company retains distributed understanding through producers or reviewers.
- Hospital-radiology analogy: multiple radiologists read different images; the department head cannot review everything but shares responsibility and blame, judged on reasonable preventive effort; by analogy, software needs industry expectations for review percentage, span of control, and reasonable per-person output, eventually demanded by regulators and independent experts.
- Attrition counter: when people leave, understanding leaves too; handover-to-replacement is theory, while in practice understanding steadily decreases.
- On-demand-understanding counter: strictly there is no active human understanding of LLM code, but the same LLMs provide fast arbitrary-level explanation, slicing, dicing, and transformation; per-effort understanding is smaller than with humans, and summarizing/transforming foreign code is what LLMs do fantastically.
- Throughput objection: production outpaces understanding — "For every thing you understand, two new not-yet-understood things appear" — so speed of understanding matters, not theoretical ability given infinite time.
- Final positions: one side says AI code problems are an extension of the same longstanding problems — decision-makers getting enough context and who is accountable, now asking machines instead of people, with courts through fines and insurers through premiums enforcing accountability; the other side maintains this normalizes throwing away knowledge and keeping only the artifact, calling it cheap but dangerously run.

**Covers:** debate on engineer skill levels and whether design practices are widely followed (chunk 05-not-1-in-1000-software-engineers).
