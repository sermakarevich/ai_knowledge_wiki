> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Spec-Driven Development: When the Spec Becomes the Product

## Claims vs. evidence

**Claim 1: Intent can replace code as the durable source of truth.**
The central thesis — GitHub Spec Kit's September 2025 line moving from "code is the source
of truth" to "intent is the source of truth" — is framed as achievable: own the spec,
regenerate code as a projection, change only via spec amendment. The evidence undercuts the
strong form: Böckeler's October 2025 martinfowler.com survey found *every* reviewed tool was
still spec-first, none with sustained spec-anchored or spec-as-source practice. The claim is
therefore aspirational, not demonstrated; the article's honesty about the gap strengthens it as
analysis while weakening it as prescription.
**Claim 2: Review gets lighter by moving from line diffs to spec diffs.**
Plausible in theory — reviewers judge new behavior, tightened constraints, and removed
assumptions instead of large generated dumps — but the cited evidence points both ways.
Böckeler's verdict ("I'd rather review code than all these markdown files") plus the
blast-radius problem (one sentence rippling through hundreds of generated lines) show review
can get *heavier*. The load-bearing qualifier: a spec only helps if it stays shorter and
clearer than the code it replaces.
**Claim 3: Regeneration is trustworthy once bound by spec-derived tests.**
The binding mechanism is correctly identified — every acceptance criterion becomes a check
any regeneration must pass — with an eager-vs.-lazy tradeoff (whole-system rebuild for low
drift at higher compute vs. touched-parts rebuild for lower compute at higher drift). But the
finding is adverse: the same spec produced materially different implementations, forcing
ever-more-specific specs. Tests bound the damage; they do not make generation deterministic.
The eager guarantee is affordable only for small systems — exactly where a one-page brief
already suffices.
**Claim 4: Specification debt is manageable by refactoring-like discipline.**
Contradiction, bolted-on exceptions, unreadable growth, and the triad of specification drift,
projection fidelity, and semantic diffusion are well named. The hygiene — merge overlaps,
delete dead constraints, split along boundaries, keep each spec readable by one person, fix
the spec not the output — is sound but unevidenced: no longitudinal case shows a team
sustaining it over years. The strongest line admits a spec "can read cleanly while encoding
contradictory intent" with no compiler-like rejection.
**Claim 5: Selective fit plus a WisyLink on-ramp generalizes the idea.**
The fit taxonomy (good: clearly statable, shared, long-lived, money/access/legal-weight
behavior; poor: one-line fixes, throwaways, visual polish, early exploration) is the most
evidence-backed section, grounded in a small bug fix ballooning into four user stories with
sixteen acceptance criteria. The closer — WisyLink's chat-to-hosted-app builder with no code
editor or export as "spec-as-source by design" — is vendor demonstration, not independent
evidence, and reads as marketing annex rather than proof.

## Genuinely new vs. repackaged

**Genuinely new:**
- *Prose as executable input.* Model-driven development tried generation from formal models
decades ago; LLMs make informal prose plus examples cheap to build from. That cost collapse is
real and the only reason the old MDD dream is back.
- *Fidelity failure as a defect class.* "Was the clause wrong, or did the generator misread a
correct clause?" has no equivalent in hand-written code and names a new triage question.
- *Eager vs. lazy regeneration.* Framing rebuild scope as drift-versus-compute with divergent
failure modes (whole-system surprises vs. local inconsistencies) is a new operational concept.
- *Enforcement by platform constraint.* A builder with no code export where failed builds leave
the live version in place achieves spec-as-source structurally, not by discipline — a clever
existence proof, even if vendor-scoped.
**Repackaged:**
- *BDD with a bigger generator.* Gherkin-style executable examples, per-journey acceptance
criteria, and always-hold rules are behavior-driven development restated; the article credits
this lineage openly.
- *TDD's binding mechanism.* "Every acceptance criterion becomes a test" is TDD/BDD discipline
repositioned as glue between spec and projection, not a new testing idea.
- *Requirements vs. architecture.* Spec Kit's specify-then-plan split (functional intent first,
stack and constraints second) restates classical requirements-vs.-design separation.
- *The one-page brief.* Users, journeys, invariants, non-goals, and examples is a lean product
brief / README-driven development under a new name — which is why it is also the most
actionable and least controversial recommendation.

## Weaknesses and blind spots

- **Non-determinism is load-bearing and unresolved.** If the same spec yields materially
different systems, the generator — not the spec — is the de facto source of truth. Tests
detect divergence; they do not confer reproducibility.
- **Review economics are asserted, not measured.** No data on review time, defect escape rate,
or spec-to-code size ratios; the "shorter and clearer than code" condition has no metric or
abandonment threshold.
- **Brownfield is waved through.** The hardest case — the spec must first describe what exists,
and agents demonstrably ignore existing-code constraints (duplicated classes despite notes) —
gets gradual-expansion advice with no tooling or verification story.
- **No enforcement theory for disobedience.** Beyond "fix the spec, not the output," there is
no conformance harness, no spec-contradiction linting, no pinning of generator versions.
- **Spec debt is harder to detect than code debt.** A clean-reading spec can encode contradictory
intent; the article offers only manual pruning, missing intent-diff tooling, clause-to-test
coverage, and dead-constraint detection.
- **Scale cuts against the thesis.** Eager regeneration works where least needed (small systems);
large systems drift to lazy strategies that "reintroduce some of the divergence the approach
was meant to remove." The realistic end state is hybrid, not spec-as-source.
- **Silent zones.** Nothing on merging concurrent spec edits, signing off legal-weight invariants,
secret handling in specs, or reconciling contradictory agent-proposed amendments.
- **Source bias.** The case rests on two 2025 sources (GitHub's launch announcement, one
Thoughtworks review) plus vendor self-description — no longitudinal production voice, no
failed-adoption postmortem, no cost data.

## Applicability

Adopt the *thin* version broadly, the *thick* version selectively. The one-page brief (users,
journeys, acceptance criteria, always-hold rules, non-goals, examples) with spec-anchored
discipline (every change enters through intent; hand patches get back-ported or reverted) fits
almost any team using coding agents. Full spec-as-source with generator-only edits and eager
regeneration fits only greenfield, small-to-medium, behavior-heavy services with strong test
harnesses — treat it as an experiment with an exit criterion, not a migration.
**Relevance to my work**
- *AI/ML engineering:* use spec-anchored briefs for evaluation harnesses and pipeline contracts
— dataset schemas, metric definitions, acceptance thresholds, non-goals (e.g., latency ceiling,
no PII in prompts) — with every threshold as a runnable check; do not spec-as-source model
code or notebook exploration, where intent is discovered and regeneration variance compounds.
- *Agentic systems:* apply the fidelity-failure triage ("wrong clause vs. generator misread") to
agent debugging — version system prompts and tool contracts as the spec, bind each capability
claim to an integration test, log which clause produced each tool call; rebuild only touched
skills while regression-testing the full suite for drift.
- *Elisity data platform:* highest leverage is invariant rules with money/access/legal weight —
permissions, tenancy boundaries, retention, audit trails — specified once, reviewed as intent
diffs, enforced by contract tests on every regeneration; expand brownfield coverage outward
from new-feature boundaries and keep the brief readable by one person.

## What this changes

- **Review moves up a level, conditionally.** Default to spec diffs and behavior deltas; reserve
line review for diagnostics (failing tests, surprising behavior). Kill any spec murkier than code.
- **Change protocol becomes directional.** State amendment, acceptance criteria plus examples,
regenerate affected scope, confirm by tests, review behavior against intent, back-port surprises
into the spec, prune periodically. Hand edits outside the spec are debt on creation.
- **Testing becomes constitutional.** Each acceptance criterion is a runnable gate any regenerated
implementation must pass; test coverage becomes spec coverage and untested clauses are void.
- **Code reading becomes diagnostic.** Daily work stops at spec and live behavior; code is opened
when the binding breaks to adjudicate spec-versus-generator fault — a real shift in senior
attention if honored.
- **Debt gets a second ledger.** Alongside tech debt, track spec debt (drift, contradiction, dead
constraints, diffusion of "spec" onto mere prompts) with its own refactoring cadence and test:
if nobody maintains it after the task, it was a prompt.

## Verdict

The article is a clear-eyed synthesis, not original research: its commitment-level taxonomy, fit
criteria, and naming of fidelity failure and spec debt give teams usable language, but the strong
thesis (spec-as-source for real systems) is unsupported by its own evidence — no reviewed tool
sustained it, regeneration stays non-deterministic, review can get worse. The durable
contribution is the thin discipline: a versioned one-page brief, intent-first changes, and tests
as the binding between words and system. Do that everywhere agents write code; test the rest only
where the blast radius is small and the invariants matter most. **trial**
