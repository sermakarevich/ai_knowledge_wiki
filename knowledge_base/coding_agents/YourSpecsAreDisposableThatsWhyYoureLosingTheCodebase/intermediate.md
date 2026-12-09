> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# # Your Specs Are Disposable. That's Why You're Losing the Codebase. — Intermediate

## The problem

Spec-Driven Development promised working engineers a way out of knowledge loss in AI-assisted coding,
by writing intent first and keeping that written description as the authoritative record
while agents generate and change code.
In that promised workflow, understanding would live in a maintained document
rather than in generated files, fading chat history, and the memory of whoever
reviewed the last change.

What most teams actually do is weaker, and that gap is the problem this article names.
They write a markdown description once, run the agent, ship the generated code, and then never revisit the description again.
The file becomes disposable scaffolding for the first draft.
Real understanding of the system then lives only in the code itself and in the head of the last reviewer,
which is exactly the erosion the method was meant to stop.

That habit turns specs into quiet technical debt, not merely messy code but lost intent.
Edge cases, constraints, and the reasons behind decisions vanish from any maintained record.
Every later change therefore starts from incomplete context, and both humans
and agents must rediscover rules that were already decided or, worse, invent
plausible replacements.
First-draft quality improves while long-term intent still decays, so the same
decisions get re-decided and the codebase quietly loses its documented purpose.

## Main ideas

1. **Disposable specs as quiet technical debt.** The central name the article gives to current practice
is disposable specs: descriptions written once as scaffolding and then abandoned after generation.
The reframing matters for engineers because the debt accumulates as missing
rationale rather than as visible cruft.
Each later session inherits a degraded account of requirements and reasoning,
so rework and inconsistency become systematic instead of accidental.
You do not merely forget a detail; you lose the record that would have told
the next engineer and the next agent which detail was intentional.

2. **Three maturity levels from spec-first to spec-as-source.** The article organizes practice
into a ladder that runs from the weakest to the strongest form of the method.
At the weakest end, spec-first means writing the description once, generating
code, and thereafter treating code as the main artifact.
In the middle, spec-anchored means keeping the description updated as the
system evolves, so intent and implementation move together.
At the strongest end, spec-as-source means the description remains primary and code is regenerated from it,
with direct edits to generated code kept rare.
Most current usage sits at the weakest end of that ladder, the middle step is the realistic move most teams skip,
and the strongest end remains uncommon and experimental.

3. **Tools are not the problem; the write-once habit is.** The survey covers
GitHub Spec Kit with its Spec, Plan, Tasks, and Implement flow, OpenSpec with
its change-oriented delta markers, BMAD-METHOD with multi-agent roles,
AWS Kiro with requirements and design as first-class objects, and Tessl with
its regenerate-from-the-spec vision.
Each framework can in principle support stronger practice, from greenfield
starts through brownfield evolution to integrated or multi-agent work.
The article holds that tooling choice does not explain the failure, because as
long as the default workflow writes the description once and ignores it
afterward, the outcome is the same across tools: better initial generation
with no durable protection of knowledge.

4. **Contract-Driven AI Development as a durable direction.** The explored
alternative is Contract-Driven AI Development, attributed to Enrico Piovesan,
which replaces a one-off feature write-up with a machine-readable contract.
Where a specification describes what a system does, a contract states why it
can be trusted through preconditions, postconditions, invariants, and
exception flows.
Those elements can be checked and enforced by agents and pipelines rather than
merely read by humans, which makes the contract a lasting source of truth.
The wiki excerpts present this as a direction to explore rather than an
established replacement for everyday feature specs.

## How it works

The intended mechanism is simple enough to run on any team: intent is stated
first in a specification, that specification is treated as authoritative, and
agents generate and modify code from it.
When the system must change, the engineer changes the specification first or
alongside the code, reviews the generated diff against the stated intent, and
leaves the specification current for the next change.
Knowledge therefore compounds in the document instead of scattering across
generated files and chat transcripts.

The failure mechanism is the same loop with the maintenance step removed.
An engineer writes a markdown file, prompts the agent, accepts the diff, and
moves on without updating the file to reflect trade-offs made during review,
edge cases discovered during implementation, or constraints negotiated late.
The next task then starts from a stale account of intent.
The agent fills the gaps from code patterns and plausible defaults, the
reviewer corrects only what looks wrong in the diff, and the undocumented
rationale drifts further from what the team believes the system does.

The maturity ladder describes how tightly teams close that loop.
Spec-first leaves the loop open after the first generation, so code quickly
becomes the de facto record.
Spec-anchored closes the loop on every meaningful change, so the document
tracks evolution and remains usable as context for future work.
Spec-as-source inverts the default, so regeneration from the document is the
normal path and hand edits to output are the exception that must be
reconciled back into the document.
Contract-driven practice adds enforceability to that loop, because conditions
and flows expressed in checkable form can fail a pipeline when code and
contract disagree, rather than relying on discipline alone to keep prose
honest.

In framework terms, Spec Kit gives general teams a familiar staged flow from
intent through plan and tasks to implementation, OpenSpec gives brownfield
teams a lightweight delta format for describing changes to an existing system,
BMAD-METHOD distributes the work across specialized agent roles, Kiro bakes
requirements and design objects into the environment, and Tessl pushes hardest
toward editing the description and regenerating the result.
All of them presuppose the same discipline: if nobody updates the maintained
record, no flow, marker, role, or regeneration command can reconstruct intent
that was never written down.

## Evidence

The framework landscape shows where attention currently concentrates, with
community adoption highest for the general greenfield starting point when
compared against the lighter brownfield and multi-agent alternatives.
GitHub Spec Kit holds around 131k stars when compared against around 66k stars for OpenSpec
and around 52k stars for BMAD-METHOD, which places Spec Kit at roughly twice the adoption
signal of OpenSpec and roughly two and a half times the signal of BMAD-METHOD on that single public measure.
The comparison matters because it shows tooling interest is not scarce; the
scarce behavior is maintenance, since even the most-watched flow still
produces only better first drafts when its output description is abandoned.
AWS Kiro and Tessl round out the surveyed set without a comparable public
star count stated alongside them, which the excerpts treat as a difference in
maturity and distribution model rather than as proof of lesser relevance.

The maturity distribution tells the same story from the practice side, with
most current usage sitting at the weakest spec-first level when compared
against the neglected middle and the rare strongest end.
Spec-anchored updating, where the description evolves with the system, is
presented as the skipped realistic step when compared against widespread
one-shot generation, while continuous spec-as-source regeneration, where
generated code is rarely touched directly, is presented as uncommon and
experimental when compared against either of the other two levels.
That ordering explains the central observed result: first-draft quality rises
under nominal Spec-Driven Development when compared against unaided prompting,
while long-term intent still decays when compared against what a maintained
authoritative record would preserve.

The debt symptom is the repeated rediscovery of already-decided rules, with
later changes starting from incomplete context when compared against the
fuller context a current specification would have supplied.
Edge cases, constraints, and decision rationale disappear first, so agents and
newcomers reconstruct them from code shape when compared against reading them
from an explicit record.
The contract-driven direction is offered as a qualitative contrast on this
point, with machine-readable preconditions, postconditions, invariants, and
exception flows that pipelines can enforce when compared against prose
descriptions that can only be read and remembered.
The excerpts frame that enforceability as promising but exploratory when
compared against established everyday replacement, which is why the near-term
recommendation stays focused on maintenance discipline rather than on waiting
for a new formalism.

## How to apply it

Treat the specification as a living peer of the code, not as scaffolding to
delete after the first generation.
For every meaningful change, update the description to record what changed and
why, including edge cases handled, constraints respected, and alternatives
rejected.
Make that update part of the definition of done for the pull request, so a
change without its rationale cannot be called complete.

Move deliberately from the weakest level toward the middle before chasing the
strongest.
If your team currently writes once and then lives in code, the next step is
spec-anchored: keep the same tool, but require that implementation diffs land
with matching description diffs.
Reserve full regeneration, where hand edits to output are rare and reconciled
back into the description, for components where generation is already reliable
and review of regenerated diffs is cheaper than patching by hand.

Choose frameworks by context while remembering that discipline matters more
than tooling.
Use the general Spec, Plan, Tasks, and Implement flow for greenfield starts,
the lightweight change-oriented delta format for evolving brownfield systems,
multi-agent roles where hand-offs benefit from structure, and an integrated
requirements and design environment where that investment already exists.
Regeneration-first visions are worth piloting where they fit, but do not let
an aspirational end state delay the basic habit of updating what you already
wrote.

Where trust conditions matter most, experiment with contract-style elements
alongside prose.
State the conditions that must hold before and after an operation, the
properties that must always remain true, and the flows for exceptional cases,
in a form agents and checks can exercise rather than only humans can read.
Use those checks to fail fast when code and stated trust diverge, so drift
surfaces in the pipeline instead of accumulating silently.
Even without adopting a full contract-driven method, borrowing its emphasis on
checkable statements turns maintenance from good intentions into enforced
behavior, which is the shift that lets specifications stop being disposable.
