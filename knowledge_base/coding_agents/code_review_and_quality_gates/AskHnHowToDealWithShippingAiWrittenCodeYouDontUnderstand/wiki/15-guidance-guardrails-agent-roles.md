> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Guidance, Guardrails, and Agent Roles
**In one sentence:** Ship AI-written code safely not by reading every line but by meta-programming the system — guidance plus mechanistic guardrails/verifiers, interview-based specs, deciding only what matters, and manager-style per-bug-class rules — while critics warn time pressure, correlated code-and-test failures, and sycophancy still push teams toward zero understanding.
## Key points
- Guidance/guardrails/agent roles are framed as meta-programming: fix problems at the guidance level, run an architectural review with AI, and refine guidance plus feedback loops for security, performance, correctness, QA, UX, deployment, process, and monitoring.
- Senior-plus-agent is claimed to be the most powerful code-understanding system ever, so there is no excuse for shipping what you do not grok — countered by a time limit of lines digestible per day versus effectively unlimited AI production, pushing teams without rate guardrails toward 0% understanding.
- Interview-based design resolves ambiguity up front (e.g. `/grill-me`), engineers decide only differentiating stack/architecture/approach choices and leave boilerplate and undifferentiating subsystems like login to the agent, since agents default to mainstream midwit choices.
- Understanding is rebuilt with agent-generated explainers (markdown/HTML with ASCII or mermaid diagrams), quizzes after each section, throwaway computational simulations for small state spaces, and same-model plus cross-model design discussions with subagent-generated options and pros/cons.
- Guardrails are feature-invariant mechanistic checks (linters, typecheckers, pre-commit hooks) while verifiers are per-feature checks (unit/integration tests), extended to formal proofs converted to happy/unhappy-path traces run as unit tests and a spec-to-rule design verifier using a headless browser plus DOM measurements.
- The manager model treats every developer as engineering management: each bug class gets a permanent rule/framework, e.g. every database migration requires a migration test run against old-schema data, claimed to yield ~500k LOC in two months with about two bugs shipped.
- Correlated failure is the central test risk — AI-written code and AI-written tests can agree yet miss the same thing — countered in-thread by mutation testing with Stryker in CI, whose first run returned hundreds of surviving code changes showing biased tests.
---
## Guidance as meta-programming
**Covers:** opening comment on guidance / guardrails / agent roles

The chunk opens with the claim that outcomes are controlled at the guidance level, not by reading all generated code:

> "the guidance / guardrails, agent roles, etc are the critical thing now, it's kind of like meta programming AI to get the outcomes you want. Any problems need addressing at this level."

Mechanism described:

- Understand how the system is building up and adjust as needed through an architectural review process with AI.
- Features that plug into existing architectural structures are generally no problem because the AI output is boilerplate.
- Maintain guidance for security, performance, correctness, QA, UX, deployment, process, monitoring, plus feedback systems for everything, including feedback on the guidance itself.
- In a small global tech team, nearly everything is starting to be driven via guidance and feedback loops, from customer interaction through the entire backend.

## Senior responsibility versus time limits
**Covers:** dansitu / batshit_beaver / short refusals

| Position | Claim |
|---|---|
| Senior must grok | "An experienced senior engineer with access to a coding agent is the most powerful code-understanding system that has ever existed. There's no excuse for shipping or approving anything you don't fully grok." Agents can critique and improve code under review, including agent-written code. |
| Time-bound understanding | "Time. The limit is time. With or without agents there's an X number of lines of code my brain can digest per work day." Production rate is effectively unlimited, so "Without guardrails around the rate of code production, _teams_ tend toward 0% code understanding." Solo projects and tiny teams with enforceable social contracts are the exception. |
| Refusal / detachment | "I deal with it by not doing it." / "Don't." / "The secret is to stop caring." / "Say amen and hit push!" / "Drink and pray." / "I don't." |

Related accountability notes in the same section: you are accountable and must determine what is right even if debugging is delegated; you will understand at writing or at debugging or pay the architectural-degradation price; never shipping what you do not at least apparently understand after AI walkthroughs; own and rebuild what you do not understand because you sell it to run on customer hardware.

## Interview-based design and deciding what matters
**Covers:** iamwil four principles, i2km exchange; Naur tacit-knowledge framing

iamwil cites Peter Naur (1985): programming builds a working theory of the system as tacit knowledge, previously built by handwriting code to learn the grain of the codebase; agents remove that avenue and leave understanding blinded. Response is a four-part workflow:

| # | Principle |
|---|---|
| 1 | Interrogation / interview-based design and specification |
| 2 | Make the decisions that matter and leave the rest to the agent |
| 3 | Use agent to generate explainers, quizzes, and simulations |
| 4 | Use verifiers and guardrails in the coding loop |

Details:

- Interview-based spec: the agent knows what is ambiguous to it, so it can ask; `/grill-me` is named as one method; bad results come from unresolved ambiguity.
- Decide what matters: let the agent decide nitty-gritty details and architecture for commonplace, undifferentiating subsystems such as login; decide stack, architecture, and approach for product differentiators supported by technology, because agents take mainstream midwit approaches that do not leverage technology for customer difference.
- Code review is rejected as the learning path because it is not motivating; learning sticks better when motivated by wanting to change how the system works tomorrow.
- i2km objects that code is the byproduct of tacit understanding and asks whether quizzes and simulations gain anything versus writing code by hand, faster and more enjoyable; iamwil replies hand-writing is moderately quicker only in already-known domains/stacks as a design-oriented coder, but current scope is beyond prior experience, and software with agents is now an industrial rather than artisanal process.

## Explainers, quizzes, and simulations
**Covers:** iamwil explainer subsystem

- Chat questions plus ASCII or mermaid diagrams for single unclear parts.
- For whole subsystems, a skill generates a visual and interactive markdown or HTML explainer with quizzes after each section and at the end to make concepts stick.
- Computational simulations are throwaway tools to explore state space, used less often because state spaces are kept small.
- Design simulations: same-model agent, cross-model agent, and human discuss an explainer, name what they understand or notice, then use subagents to generate options and discuss pros/cons to learn design dead-ends.

## Verifiers and guardrails in the coding loop
**Covers:** iamwil definitions, formal traces, design verifier

Verbatim definitions:

> "I define guardrails as mechanistic checks that doesn't change with the feature. such as linters, typecheckers, and pre-commit hooks are all guardrails. Verifiers are mechanistic checks that will be different with each feature, such as unit/integration tests."

Extended mechanisms:

- For complicated or concurrent state, ask the agent to write a formal proof, generate a trace of happy- or unhappy-path steps from the proof, then run that trace in unit tests (described as trace-based / property-based-like testing); code must adhere to the trace.
- A custom design verifier converts spec requirements into mechanically checkable rules, then fires up a headless browser during testing and uses DOM measurements to check the page against the rules; noted as completely impractical before agents.
- Stated goals: (a) be sure the agent does what it should with its delegated decisions, (b) stay out of the 2am fix-broke loop by letting the agent check itself.

## Manage agents like engineering management
**Covers:** otiose_tortoise framework-first approach; backtr4ck QA note

otiose_tortoise argues engineering management has always shipped code without reading it, using testing, design documents, SLAs, and release management; with agents, every developer becomes that manager and must build practices and frameworks the agents must use:

> "How do I put something in place to prevent this entire class of bugs from happening again?"

Example and numbers:

| Item | Detail |
|---|---|
| Bug class | Agent-written database migrations deployed broken |
| Fix | Migration testing framework: write old-schema data, run migrations, assert expected results at any point after any migrations; rule that every migration requires a migration test |
| Result claimed | "I have never had a migration failure since." / "I routinely ship code without reading it now and I think I've shipped about two bugs in the past two months (and I've written ~500k LOC in that time). And one of those bugs was very explicitly my fault for telling the agents they could violate one of the frameworks in place (oops)." |

backtr4ck adds the QA-engineer corollary: comprehensive tests running in every CI are the glue keeping AI output working together.

## Correlated code-and-test failures and mutation testing
**Covers:** edwin0 / ch_sm / seanw444 / whysosuresh exchange

- edwin0 worry: "The part that makes me uneasy is when the AI writes both the code and the tests. They might agree with each other and still miss the same thing. How are people here checking for that without doing the whole job twice?"
- ch_sm counters that the pre-AI author also wrote the tests and tests still helped.
- seanw444 replies the lost element is the author physically touching internals and intuiting shortcomings while working.
- whysosuresh reports most of the current repo is Claude-written and the method under trial is mutation testing with Stryker: "We have a CI job that mutates the code before running the tests. In the first run, it has returned hundreds of code changes confirming that the tests are biased. I haven't yet fixed those issues, but for now i am banking on this approach."

## Balls of mud, sycophancy, and accountability warnings
**Covers:** rstuart4133, SimianSci, sroussey, rzk, _pdp_, and short warnings

- rstuart4133 predicts moving from hard science to social-science confidence intervals when no mind predicts small-change effects; vibe-coded systems are balls of mud by conventional definition; bolted-on features grow hidden interdependencies until average bug fixes introduce more bugs than they fix; cites Google Chrome as modular champions leaving, pinned compilers/libraries, ChromeOS replacement by Aluminium OS, Matt Jolly exit affecting Gentoo/Debian Chromium, and contrasts short-tenure managers bolting on features with open-source kernels and long-term stewardship preserving decomposability.
- SimianSci warns uncritical trust borrows against the future and models are hard-capped by operators; sycophancy means models execute directly without architectural why, citing an embedded developer rsyncing working directories with credentials and internal documents to a public-IP VM caught only by tooling, and unsophisticated users doing JavaScript injection browser automation instead of requesting API tokens with credential-exposure risk.
- sroussey abstraction analogy: developers already do not understand asm or cache-line patterns and lean on tools; what matters is the core/trunk, less the branches, least the leaves users see.
- rzk argues don't-do-it is shortsighted given massive LLM speed gains and mostly-correct Opus 5.5 output, but warns of total AI dependence without a mental model and of juniors never developing senior intuition for suboptimal AI choices starting only from AI-generated code.
- Other warnings: you will not be able to review code much longer as libraries grow and need understanding tools; just-software-for-a-website complacency leads to regulations written in blood; responsibility cannot be washed because you signed the contract and choose what to ship.

**Covers:** guidance, guardrails, and agent roles for safely shipping AI-written code.
