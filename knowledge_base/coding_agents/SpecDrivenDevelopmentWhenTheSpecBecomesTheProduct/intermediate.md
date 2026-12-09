> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Spec-Driven Development: When the Spec Becomes the Product — Intermediate

## The problem

For decades, code was the artifact that survived while design documents, tickets, and comments decayed around it,
so the running program became the only honest record of what a system actually did.
That arrangement made sense when prose could not build software, because only the code could be executed and tested,
while every other description drifted out of date within weeks of being written.
Teams learned to distrust documents and read the implementation instead, and review meant reading line diffs.

Language models change the economics of that arrangement, because prose and examples can now be turned into working code at low cost.
When intent is written precisely enough for a machine to build from, the written statement of behavior stops being documentation
and becomes the asset, while any given implementation is only a single regenerable projection of that intent.
The problem the article addresses is how to make that reversal stick across many agents and many changes,
so trust stays bound to intent rather than collapsing back into whatever code was last generated.

The difficulty is that generation is not yet predictable, review does not automatically get lighter,
and specifications develop their own form of debt.
The same intent statement can produce materially different implementations on repeated generation runs,
which means the generator rather than the spec is the real source of truth unless output is bound back to intent by tests.
Review shifts from reading every generated line to reasoning about how a change to a one-sentence clause ripples
through hundreds of generated lines without reading all of those lines, a different and demanding skill.
And specs themselves rot through contradiction, bolted-on exceptions, and unreadable growth,
while agents sometimes ignore even explicit constraints about existing code.
The working-engineer question is therefore practical: what to own, what to review, what to test,
and when this extra care is worth the effort at all.

## Main ideas

1. **Intent as the source of truth with a specify-to-implement flow.** The spec teams own describes users, journeys,
invariant rules, and success checks, while code is generated downstream as a replaceable projection of that intent.
GitHub framed the shift at the September 2025 launch of its open-source Spec Kit as moving from code as truth to intent as truth,
with a specify phase for what is built and why, a plan phase for stack and architecture and constraints,
followed by task breakdown into small independently testable tasks and focused implementation with review.
The idea builds on behavior-driven development executable examples and older model-driven generation,
with the new element being that models make prose cheap to act on, so even a one-page brief can carry real weight for small projects.

2. **Three levels of commitment from spec-first to spec-as-source.** Drawing on the October 2025 review of tooling by Birgitta Böckeler,
the article separates spec-first work where the spec guides a single task and is then set aside while agent and developers edit code,
spec-anchored work where the spec is kept and updated as long-lived features evolve,
and spec-as-source work where the spec is the main maintained file, code is regenerated from it, and only the generator edits code.
Every tool in that review remained at the spec-first level of commitment, with fewer tools even aiming at the higher anchored or source levels.
Keeping a spec true for the life of a system so it can regenerate code at any later date is therefore the much stronger claim,
and everything else in the article is about what that stronger claim costs.

3. **Review of intent with blast radius and fidelity failures.** When the spec is authoritative, reviewers read changes to behavior,
tightened constraints, and removed assumptions, and they only spot-check generated code instead of reading every line.
A one-sentence clause change can ripple through hundreds of generated lines of implementation, so reviewers must reason about blast radius without full reads.
Defects are traced by asking which clause produced the behavior, then whether that clause was wrong or the generator misread a correct clause,
with the misread-correct-clause case named a fidelity failure, a bug category with no equivalent in hand-written code.
Review can also get heavier rather than lighter, since verbose repetitive generated markdown output led Böckeler to prefer reviewing code,
so a spec only helps review when it stays shorter and clearer than the code it replaces.

4. **Test-bound regeneration with eager versus lazy strategies.** Because repeated generation from the same intent statement produced
materially different implementations that forced ever more specific specs, the article concludes that a spec can only stay authoritative
if every acceptance criterion becomes a test that any regenerated version of the implementation must pass.
Teams then choose eager regeneration that rebuilds the whole implementation on each meaningful change for low drift at higher compute cost,
versus lazy regeneration that rebuilds only the touched parts of the implementation for lower compute cost at higher drift and reasoning cost.
Small systems can afford the eager guarantee that output always tracks intent, while large systems drift toward lazy approaches
that reintroduce some of the divergence the approach was meant to remove.

5. **Specification debt and the discipline of spec-first change.** Specifications accrue debt as specification drift where stated intent
slowly diverges from what the system needs, as low projection fidelity where generated code adds or drops behavior,
and as semantic diffusion where any detailed single-session instruction gets loosely called a spec.
Agents ignoring specs belongs in the same picture, as when existing classes described in notes were duplicated by the generator.
Paying down that debt looks like refactoring: merge overlapping clauses, delete dead constraints, split along clear boundaries,
and keep each spec small enough for a single person to read end to end.
The disciplined change sequence runs from spec amendment through acceptance criteria and examples, regeneration with test confirmation,
behavior-against-intent review, fixing the spec rather than the output when surprised, and periodic pruning,
since every hand patch that bypasses the spec reopens the gap the approach was meant to close.

## How it works

Work begins with intent before implementation, and the Spec Kit sequence from the September 2025 toolkit release gives the shape:
specify what is built and why through user journeys and success criteria, then plan stack and architecture and constraints separately,
then break the build into small independently testable tasks, then implement with focused review instead of large code dumps.
A proper spec for AI coding covers the problem and its audience, the main journeys, per-journey acceptance criteria,
always-hold rules for limits and permissions and money handling, explicit non-goals, and concrete examples,
while frameworks and architecture live in the separate plan so behavior stays readable on its own.
The booking example in the article shows the required precision: a wish says users can book appointments,
while a buildable clause says a single slot admits only a single booking customer, a second request for the same slot is refused
with a message suggesting the next free slot, and cancellations made more than 24 hours ahead of the appointment free the slot immediately.

Change then flows in a single direction from intent outward to code, never the reverse.
The team states the change as a spec amendment, expresses the new behavior as acceptance criteria and examples
that both generator and tests can read, regenerates the affected part of the implementation, and lets the tests confirm the match.
Review examines behavior against stated intent rather than line diffs, and surprise leads back to the spec rather than to a hand edit of the output,
because patched lines that are not reflected in intent survive only until the next regeneration erases them.
Pruning keeps the spec readable, and the separate plan keeps technical choices from clogging behavior,
so each spec remains small enough for a single reader to hold its whole shape.
Brownfield work follows the same direction but starts narrower, since the spec must describe enough of what already exists
for the generator to respect it rather than recreate it.

Reading code does not disappear in this workflow; it changes default position from everyday review to diagnosis.
Day to day the team reviews the spec and the behavior it describes, while code reads are triggered by failing tests or surprising behavior
to judge whether the clause was wrong or the generator misread a correct clause.
That diagnostic read is what keeps projection fidelity honest, because a spec can read cleanly while encoding contradictory intent
that no compiler-style check rejects the way a type error would be rejected.
The practical test of the whole loop is regeneration: if the same intent statement cannot reproduce behavior within the bounds
set by its derived tests, the team tightens the clause, strengthens the tests, or narrows the regeneration scope until it can.

## Evidence

The tooling survey behind the article found that every reviewed approach remained at the spec-first level of commitment,
compared against the stronger anchored and source levels where the spec is kept current for the life of the system.
That gap between spec-first practice and spec-as-source ambition is itself evidence that writing a good upfront spec
for a single task is a well-understood discipline, while keeping intent regenerative at any later date is the harder unsolved claim.
Trust in regeneration was limited by direct observation: repeated generation from the same intent statement produced
materially different implementations of the system, compared against the ideal of one stable projection per intent statement,
and each round forced the statement to become more specific before output converged.

Review burden did not automatically fall, compared against the hope that owning intent would mean reading less.
Verbose repetitive generated markdown output was harder to review than the corresponding code in Böckeler experience during the October 2025 review,
and a single small bug fix ballooned into four user stories carrying sixteen acceptance criteria in one tool,
compared against the single focused code change a developer would have made by hand.
The lesson the article draws is conditional rather than dismissive: intent review helps only when the statement stays
shorter and clearer than the hundreds of generated lines of implementation it replaces, and heavy upfront specs sit poorly
with the small iterative steps most teams prefer.
Fit evidence points the same way, favoring behavior that can be stated clearly, work shared across people or agents,
systems expected to live for years, and rules carrying money or access or legal weight,
compared against poor-fit work such as single-line fixes, throwaway experiments, visual polish easier judged than described,
and early exploration where nobody yet knows what the product should do.

Agents disregarding explicit constraints is documented rather than hypothetical,
compared against the assumption that written intent is automatically respected.
In the brownfield case Böckeler described, notes identifying existing classes were ignored while the generator duplicated those classes,
which is why the article treats greenfield builds as the easier starting point and recommends expanding brownfield coverage gradually
from new features outward rather than specifying the whole existing system at once.
The binding mechanism the article trusts most is tests derived from intent, compared against unaided regeneration:
every acceptance criterion becomes a check that any regenerated version of the implementation must pass,
with behavior-driven development sitting between test-driven development small-unit failing-test practice and full intent-driven generation.
A prompt sharpened the same contrast by definition: a single-session instruction consumed in a single agent session,
compared against a versioned and reviewed intent document that later changes start from, so anything unmaintained after the task
counts as a prompt however long that document is.

## How to apply it

Start with a kept-current one-page brief before reaching for a full toolkit, since that brief captures the main benefit
without the review burden that sank heavier attempts.
Name the users, the main journeys, the rules that must always hold, and the explicit out-of-scope items,
add per-journey acceptance criteria with concrete examples, and hold frameworks and architecture in a separate plan
following the specify-then-plan split from the September 2025 Spec Kit approach.
Use that brief as the first message to the agent and as the basis for every change request,
test the live system against it, and adopt more formal process only when the brief keeps growing
and several people depend on it for shared long-lived behavior.

Make every change enter through intent, especially for behavior that is clearly statable, shared, long-lived,
or carries money or access or legal weight, and avoid the machinery for single-line fixes, throwaways, visual polish, and early exploration.
State the change as a spec amendment, express it as acceptance criteria and examples, regenerate the affected part of the implementation,
confirm with the derived tests, review behavior against intent, fix the spec when surprised rather than hand-patching the output,
and prune overlapping clauses and dead constraints before the document outgrows a single reader.
For existing systems, spec new features to begin, record the existing constraints each feature touches,
and expand coverage outward step by step so the generator learns what already exists instead of duplicating it.
Reserve eager whole-implementation regeneration for small systems where the compute cost is affordable and the low-drift guarantee matters most,
and use lazy touched-parts regeneration for larger systems only with eyes open to the higher drift and reasoning cost it reintroduces.
