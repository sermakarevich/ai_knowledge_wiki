> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]

# What is spec-driven development?

**In one sentence:** Spec-driven development makes a precise written specification of intended behavior — not code — the durable source of truth that AI agents build from, so people change the system by changing the spec and bind trust with spec-derived tests.

## Key points

- SDD treats the spec as the primary artifact teams own — describing users, journeys, invariants, and success checks — while code is a regenerable downstream projection of that intent.
- GitHub's open-source Spec Kit (September 2025) frames the shift as moving from "code is the source of truth" to "intent is the source of truth," via specify → plan → task-breakdown → implement-and-review-focused-changes.
- Commitment falls into three levels — spec-first (guide then set aside), spec-anchored (kept and updated), spec-as-source (main maintained file, code regenerated, only the generator edits) — and every tool reviewed was spec-first while fewer aimed higher.
- Review shifts from line-by-line diffs to spec changes, because a one-sentence clause can ripple through hundreds of generated lines, and defects are traced as "wrong clause vs. generator misread a correct clause" (a fidelity failure).
- Regeneration is non-deterministic — the same spec produced materially different implementations — so every acceptance criterion must become a test any regenerated version has to pass, with eager (whole system, low drift, more compute) vs. lazy (touched parts only, higher drift, more reasoning) strategies.
- Specs accrue their own debt — contradictory clauses, bolted-on exceptions, unreadable growth — paid down by merging overlaps, deleting dead constraints, splitting along clear boundaries, and keeping each spec readable by one person.
- Fit is selective: a small bug fix ballooned into four user stories with sixteen acceptance criteria in one tool, so SDD suits clearly statable, shared, long-lived, money/access/legal-weight behavior, while one-line fixes, throwaways, visual polish, and early exploration are poor fits, with a kept-current one-page brief as the middle ground.

---

## What is spec-driven development?

**Covers:** "What is spec-driven development?" section

Spec-driven development (SDD) treats the specification as the primary artifact a team owns. The spec describes behavior: who the users are, what they need to do, what must always be true and how success is checked. Code is generated from it as a downstream product.

GitHub put the shift in one line when it launched its open source Spec Kit in September 2025:

> "We're moving from 'code is the source of truth' to 'intent is the source of truth.'"

Spec Kit's workflow shows what this looks like in practice:

- In the **specify phase** you describe what you are building and why, and the agent drafts a detailed spec focused on user journeys and success criteria.
- In the **plan phase** you add the stack, architecture and constraints.
- The agent then breaks the work into small tasks that can each be implemented and tested on their own, and implements them while you review focused changes instead of large code dumps.

The idea has ancestors:

- Behavior-driven development has long used structured examples as specifications; the Cucumber documentation says of its Gherkin format that, taken together, "your examples are an executable specification of the system."
- Model-driven development tried to generate code from models decades ago.
- What is new is that a language model can turn prose and examples into working code, which makes the spec far cheaper to act on.

The chunk's opening summary adds:

- The spec says what the software must do and why; code becomes an output that can be regenerated.
- AI agents generate plans, tasks and code from the spec, and people change the system by changing the spec instead of editing the generated code directly.
- For small projects, a one-page brief often beats a heavyweight process.

## Spec-first, spec-anchored and spec-as-source

**Covers:** "Spec-first, spec-anchored and spec-as-source" section

Not every team using the label means the same thing. Birgitta Böckeler of Thoughtworks, reviewing SDD tools on martinfowler.com in October 2025, separated three levels of commitment:

| Level | What happens to the spec | Who edits the code | Best suited to |
| --- | --- | --- | --- |
| Spec-first | Written before the task and used to guide it, then often set aside | Agent and developers | Individual features and changes |
| Spec-anchored | Kept after the task and updated as the feature evolves | Agent and developers | Long-lived features that many people touch |
| Spec-as-source | The main file people maintain; code is regenerated from it | Only the generator | Systems where behavior can be fully described |

In her review, every approach she found was spec-first, while fewer aimed for spec-anchored or spec-as-source. That gap is worth noticing. Writing a good spec before a task is a well-understood discipline. Keeping a spec true for the life of a system, so that it can regenerate the code at any time, is a much stronger claim, and the rest of this article is about what it takes.

## Why the spec, not the code, becomes the source of truth

**Covers:** "Why the spec, not the code, becomes the source of truth" section

For decades the code was the artifact that survived. Design documents, tickets and comments decayed around it, and the running program was the only honest record of what a system did. Spec-driven development reverses that. When intent is written precisely enough for a machine to build from, the spec stops being documentation and becomes the asset. The implementation at any moment is one valid projection of it.

A concrete clause shows the difference:

- Wish: "Users can book appointments"
- Spec: "A slot can be booked by one customer only; a second request for the same slot is refused with a message suggesting the next free slot; cancellations made more than 24 hours ahead free the slot immediately"

A generator can build from it, a test can check it, and a reviewer can argue with it.

This reorganizes ownership. The thing a person defends in review is the statement of behavior, not the lines that satisfy it. Teams that absorb this stop polishing generated functions by hand, because any polish that isn't reflected in the spec is one regeneration away from being erased.

## What changes when review moves from code to intent

**Covers:** "What changes when review moves from code to intent" section

When the spec is the source of truth, reviewers read changes to the spec (new behavior, tightened constraints, removed assumptions) and spot-check the generated code instead of reading every line. That is a different skill. A one-sentence change to a clause can ripple through hundreds of generated lines, and reviewers have to reason about that blast radius without reading all of it.

Defects get traced differently too. The question becomes "which clause produced this?" and then "was the clause wrong, or did the generator misread a correct clause?". The second case is a fidelity failure, a category of bug with no equivalent in hand-written code.

Review can also get heavier rather than lighter. Böckeler found that one tool produced many repetitive, verbose markdown files and wrote:

> "I'd rather review code than all these markdown files."

A spec only helps review if it is shorter and clearer than the code it replaces.

## Can you trust regeneration?

**Covers:** "Can you trust regeneration?" section

A spec can only be the source of truth if regenerating from it is predictable. If the same spec produces materially different implementations each time, the generator is the real source of truth. Böckeler saw exactly this: generating code repeatedly from the same spec produced different results, and the spec had to become more and more specific.

The practical answer is to bind the output to the spec with tests derived from it: every acceptance criterion becomes a check that any regenerated version must pass. Teams then choose how much to regenerate at once.

| Property | Eager regeneration | Lazy regeneration |
| --- | --- | --- |
| What is rebuilt | The whole implementation on each meaningful change | Only the parts a change touches |
| Drift risk | Low; output always tracks the spec | Higher; untouched regions can go stale |
| Cost per change | More compute, less reasoning | Less compute, more reasoning |
| Typical failure | Surprises across the whole system | Local inconsistencies |

Small systems can afford eager regeneration and its guarantee. Large systems usually drift toward lazy strategies, which reintroduces some of the divergence the approach was meant to remove.

## Where specifications build up their own debt

**Covers:** "Where specifications build up their own debt" section

Specification debt is the gap that opens when the written intent no longer matches what the system needs. Clauses contradict each other, edge cases are bolted on as exceptions, and the spec grows until nobody holds its whole shape. It is harder to see than tangled code, because a spec can read cleanly while encoding contradictory intent, and a generator never objects the way a compiler rejects a type error.

Three related terms from the chunk:

- **Specification drift:** The slow divergence between stated intent and what the system actually needs.
- **Projection fidelity:** How faithfully generated code realizes the spec, without adding or dropping behavior.
- **Semantic diffusion:** A term losing its meaning through loose use, as when any detailed prompt gets called a spec.

Agents can also ignore a spec. Böckeler describes an agent that disregarded notes about existing classes and regenerated them as duplicates.

Paying down spec debt looks like refactoring: merge overlapping clauses, delete dead constraints, split specs along clear boundaries, and keep each one small enough for one person to read.

## A spec-first change, step by step

**Covers:** "A spec-first change, step by step" section

Whatever the tool, a disciplined change follows the same direction: it enters through intent and flows outward to code, never the reverse.

1. State the change as an amendment to the spec, not as a code edit.
2. Express the new behavior as acceptance criteria and examples that both the generator and the tests can read.
3. Regenerate the affected part and let the tests confirm that it matches.
4. Review the change in behavior against the stated intent, not the line diff.
5. When the result surprises you, fix the spec, not the output.
6. Prune the spec periodically so it stays small enough to read.

Step five is where discipline is tested. Patching a surprising output by hand is tempting, but every patch that doesn't return to the spec reopens the gap the approach was meant to close. The patched line works today and disappears at the next regeneration.

## When does spec-driven development pay off?

**Covers:** "When does spec-driven development pay off?" section

Fit matters as much as discipline. Böckeler watched one tool turn a small bug fix into four user stories with sixteen acceptance criteria, and found another workflow overkill for a mid-sized feature. She also questioned whether heavy up-front specs sit well with the small, iterative steps most teams prefer.

Good fit: features whose behavior can be stated clearly, work shared by several people or agents, systems expected to live for years, and rules that carry money, access or legal weight.

Poor fit: one-line fixes, throwaway experiments, visual polish that is easier to judge than to describe, and early exploration where nobody yet knows what the product should do.

Middle ground: a one-page brief that names the users, the main journeys and the rules that must always hold, kept current and used as the starting point for every change.

The middle ground is where most small teams and solo builders should start. It captures the main benefit, a durable statement of intent that outlives any single chat or code change, without the review burden of a full toolkit. If the brief keeps growing and several people depend on it, that is the signal to adopt a more formal process.

## Spec-driven building without the tooling, with WisyLink

**Covers:** "Spec-driven building without the tooling, with WisyLink" section

You don't need a developer toolkit to work this way. WisyLink's AI app builder turns a chat into a hosted web app. There is no code editor and no code export, so the only way to change an app is to describe the change and let a new build run. In Böckeler's terms that is close to spec-as-source by design. Your description is what you maintain; the code is the platform's output. A failed build never replaces the live version, so a change that doesn't work leaves the last good app in place.

That makes a written brief the most valuable thing you own. Keep a one-page spec outside the chat: who the app is for, the main journeys, the rules that must always hold and what is out of scope. Use it for your first message, update it whenever you ask for a change, and test the live app against it.
