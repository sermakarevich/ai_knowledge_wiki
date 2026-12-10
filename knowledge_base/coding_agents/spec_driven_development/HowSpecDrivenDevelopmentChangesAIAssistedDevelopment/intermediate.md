> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# How Spec-Driven Development Changes AI-Assisted Development — Intermediate

## The problem

Prompt-driven AI coding feels fast at first, but it operates entirely at the level of code.
Every decision the engineer makes gets translated directly into implementation, and all later
maintenance happens on that implementation. The intent behind the original solution — what the
system was supposed to do and why it was shaped that way — is no longer available to the
coding agent when the next change arrives.

That loss of intent is painful everywhere, and it is most expensive in integrations. Building an
integration means becoming an expert in someone else's system: learning its domain, its API
quirks, and its current documentation. That expertise creates no differentiated value against
competitors, because every competitor integrating with the same third-party system must learn
the same things. As the portfolio of integrations grows, the undifferentiated learning and
patching burden grows with it.

The deeper issue is control. The outside systems keep changing on their own schedule, and the
team does not control them. Classic AI-assisted development leaves the team patching generated
code against those moving targets, over and over, with each fix requiring the agent to
reconstruct intent from implementation. What was quick to generate becomes slow and fragile
to maintain, because there is no durable, readable place where the intended behavior lives
apart from the code itself.

Spec-driven development is motivated by that maintenance trap. It asks what would change if
intent persisted in a simpler and more readable form than code, if behavior could be checked
against that intent, and if maintenance could shrink to small controlled edits followed by
automated rebuilding and validation. The answer proposed is to move the source of truth up
one level of abstraction, from implementation to specification.

## Main ideas

1. **Specs as the only source of truth.** The central move is to define the necessary detail
in natural language and treat the spec as the authoritative definition from which the system
is both built and validated. Intent therefore persists in a simpler, more readable form than
code. Daily work shifts from editing implementation to maintaining specs and regenerating
code from them, so later agents inherit the reasoning instead of reverse-engineering it.

2. **Agent-drafted, human-reviewed specs through agentic skills.** Developers generally dislike
writing specs from scratch but are willing to read them thoroughly, so the workflow divides
the labor accordingly. The agent drafts the spec incrementally while the developer reviews
and shapes it. This pairing reflects practical experience that engineers are not especially
good at writing precise specs while AI agents are, which justifies dedicated agentic skills
for writing and validating specs rather than leaving spec quality to chance.

3. **Structured specs plus spec-derived validation.** Good specs are complete, precise,
unambiguous, and free of conflicting requirements, with functionality split into smaller
chunks of reasonable complexity. Free-form specs are rejected because the agent must process
everything at once and validating the requirements gets hard; structuring the spec into units
is what makes it both readable and checkable. A precise specification language lets engineers
express intent exactly while keeping full control over what gets implemented. Validation then
follows from the spec itself: the generator builds the code and, more importantly, confirms
conformance through black-box tests written entirely from the specifications and executed
against the built code.

4. **Integrations as the beachhead for review-the-spec-not-the-code.** Integrations fit
because large language models already know third-party systems well, and agents are good at
researching the domain, understanding APIs, and checking implementations against current
documentation. Once an integration is fully defined in a spec, maintenance collapses to
reviewing spec changes while the rest is automated, with third-party changes usually needing
only a very small spec edit before regeneration. The same logic extends to scraper
development and ETLs, where full validation without a human in the loop is possible, while
domains such as user interfaces are treated as premature for the same level of trust.

## How it works

The lifecycle starts with spec authoring, not code generation. The agent researches the
domain and the relevant APIs, consults current documentation, and drafts the specification
incrementally in small reviewable pieces. The engineer reads each piece carefully, corrects
ambiguities, resolves conflicts between requirements, and insists on precision about edge
cases and expected behavior. Thorough review at this stage does much of the quality work
upfront, because once the specs are accurate, much of the hardest decisions are settled.

Structure is enforced during authoring rather than hoped for afterward. Instead of one long
free-form document, functionality is divided into units of reasonable complexity, each with
complete and checkable requirements. The precise specification language supports this by
giving engineers a way to say exactly what they mean without drifting into implementation
detail. Agentic skills for writing and validating specs guide both sides: they help the agent
produce specs that meet the completeness and consistency bar, and they help the engineer
verify that every requirement is stated plainly enough to be tested.

Code generation and conformance checking then proceed from the frozen spec. The generator
builds the implementation and produces black-box tests derived entirely from the
specifications, which are executed against the built code to confirm conformance. The
engineer reviews the specs themselves rather than line-by-line implementation, inspects the
generated test scenarios where desired, and performs manual testing for residual assurance.
When an outside system changes, the team edits the affected spec unit, re-reviews that
narrow change, and regenerates and revalidates the code automatically.

Trust therefore rests on two pillars: human judgment applied where it is strongest, and
automation applied where it is most reliable. Engineers supply careful spec review, which
they are willing to do well, while agents supply drafting, research, implementation, and
spec-derived testing, which they do at scale. The review cycle for an established
integration boils down to changes in specs, with everything downstream handled by the
pipeline rather than by hand-patching code.

## Evidence

The maintenance argument is quantified by a breakage rate of around 5% of
integrations breaking each month, stated against the total portfolio of live integrations
rather than as an absolute count of incidents. That rate, compared against a growing
integration portfolio instead of a single project, explains why a team holding many
integrations faces a continuous repair burden when each breakage is fixed by hand-editing
code against systems it does not control.

The operating model behind the alternative is supported by 2.5 years of
spec-driven practice at Codeplain, stated against the much shorter horizon of a typical
pilot or single-project trial rather than as an isolated experiment. Over that period,
compared with the starting assumption that engineers would write the specs themselves, the
team reports that engineers are not especially good at writing precise specs while AI agents
are, and that engineers are willing to review specs thoroughly — which is why the
agent-drafts, human-reviews division of labor held up in practice.

The validation claim is supported by the reported behavior of fully specified integrations
compared with integrations maintained as hand-patched code. Once an integration is fully
defined in a spec, maintenance is described as easier and faster because the review cycle
boils down to changes in specs while regeneration, black-box testing from the
specifications, and conformance checking are automated. Careful spec review carries the
quality work upfront, and spec-derived black-box tests written entirely from the
specifications, compared against ad hoc manual checks of generated code, carry conformance
checking afterward.

Scope evidence comes from verticals where full validation without a human in the loop is
possible, compared with domains where it is not. Integrations, scraper development, and
ETLs are named as verticals where behavior can be checked completely against the spec
automatically, while anything with a user interface is given as the cautionary example that
cannot be checked the same way today. That contrast, rather than a blanket claim about all
software, bounds where review-the-spec-not-the-code is considered trustworthy now.

## How to apply it.

Start where validation can be complete. Pick an integration, scraper, or ETL pipeline whose
behavior can be checked fully against a written spec without a human in the loop, and make
that your first review-the-spec-not-the-code pilot. Resist the temptation to begin with user
interface work, where automated conformance checking is not yet reliable and human judgment
about behavior remains load-bearing.

Invest the bulk of early effort in spec quality, not code polish. Have the agent draft the
spec incrementally from domain research and current API documentation, then review each unit
for completeness, precision, lack of ambiguity, and absence of conflicting requirements.
Split functionality into smaller chunks of reasonable complexity so every requirement stays
readable and checkable, and use a precise specification language where plain prose starts
to blur. Treat the moment the specs are accurate as the real milestone, since much of the
work is done at that point.

Close the loop with spec-derived validation on every change. Generate the implementation
from the spec, write black-box tests entirely from the specifications, execute them against
the built code, and inspect the test scenarios alongside targeted manual testing. When a
third-party API changes, force the fix through the spec: make the smallest spec edit that
captures the new behavior, re-review that unit, and regenerate and revalidate rather than
patching code directly. Over time, standardize the habits that made the pilot work into
reusable agentic skills for writing and validating specs, so each new integration inherits
the same authoring, structuring, and checking discipline.
