> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Your skills need an evaluation mechanism — Expo blog

## Claims vs. evidence
- Claim: direct invocation cannot measure discovery.
  Strong. Early traces showed apps looking successful while expected skills
  were almost never loaded — a gap visible only in trajectories, not answers.
- Claim: triggering → uptake → app behavior is the right layering.
  Sensible and well-argued. Unloaded guidance cannot help; loaded-but-ignored
  guidance is a distinct failure; correct output without skill use is fairly
  not penalized as skill subsumption by frontier models.
- Claim: the `expo-overview` router fixes discovery.
  Directionally convincing but fragile. On 10 greenfield PRDs × 3 runs
  (Claude Code + sonnet-5-high), downstream loading rose ~10% → 55%
  and Relevant Skill Recall 2% → 18%. Small N, one model, clean catalog.
- Claim: crowded catalogs truncate discovery.
  Mechanism is strong (Codex CLI 2% budget: 5,440 of 272k tokens;
  ~60 chars visible at 175 skills) but it is one version of one harness,
  not a cross-agent law.
- Weakest link: uptake and app-behavior judges are admittedly immature,
  so headline gains rest on the easiest metric — loading — not better apps.

## Genuinely new vs. repackaged
- New: treating skill *collections* as a navigation problem with pre-run
  annotations (expected skills, uptake evidence, feature primitives)
  plus CI main-vs-PR comparison owned by authors like unit tests.
- New: documenting the "superficially successful app, zero plugin
  contribution" failure mode and the early-hit/decay pattern —
  scaffolding and router load, while later needs such as
  `expo-data-fetching` and `expo-native-ui` are missed.
- Repackaged: the eval-loop pattern itself (define evidence → capture
  trajectory → compare under control) is credited to Georgian AI Lab.
- Repackaged: PRD-driven agents and agentic app-driving evaluators
  are standard practice; the entrypoint/router skill mirrors
  Sentry/Convex conventions and classic docs homepages.
  The novelty is measuring the router's effect, not inventing it.

## Weaknesses and blind spots
- Small-N, single-agent evidence: a 3-scenario PR check plus one 10-PRD
  study, with no confidence intervals and no cross-model replication.
- Clean-room bias, acknowledged by the authors: the harness runs only
  the Expo plugin, so competitive multi-vendor effects are inferred
  from one truncation probe rather than measured realistically.
- Recall stalls at 18%: 4-in-5 expected skills stay uninvoked, and
  routing decays after the first step — overview is used as a starter,
  not re-consulted mid-task. No re-routing mechanism is tested.
- Uptake checks are shallow: static pattern-matching in code says
  little about quality, security, or maintainability gains versus
  frontier-model priors.
- Cost and flakiness unaddressed: trajectory + build + iOS-launch
  agentic evaluation per PR is expensive and nondeterministic,
  with no data on runtime, flake rate, or borderline-diff adjudication.
- The subsumption escape hatch cuts both ways: not penalizing
  correct-without-skill output is fair, yet it lets persistent
  non-use be rationalized as "frontier caught up" instead of
  confronting whether the skill adds value.

## Applicability
- Use the three-layer split (triggering / uptake / outcome) wherever
  "it worked with my prompt" anecdotes dominate; it separates
  legibility, compliance, and product value.
- Copy the CI pattern for any curated guidance library: author-owned
  annotations, eval label on PRs, main-vs-branch diffs in the PR.
- Copy the annotate-before-run discipline: fixing expected skills and
  uptake evidence pre-run prevents post-hoc story-telling.
- Test under crowded catalogs, not clean rooms: truncation means
  titles and opening sentences carry disproportionate weight.
- **Relevance to my work**
  - AI/ML engineering: adopt pre-registered scenarios plus trajectory
    capture for prompt and pipeline changes; stop accepting
    direct-invocation demos as proof of usefulness.
  - Agentic systems: gate on triggering before outcome scores, and
    instrument re-consultation (does the agent return to the router
    mid-task?) to fix the decay pattern Expo observed.
  - Elisity data platform: mirror the harness for assistant skills
    (schema lookup, policy check, query authoring) — analyst requests
    become PRDs, uptake becomes audit-visible policy compliance,
    and app behavior becomes query-result correctness.

## What this changes
- Shifts skill work from content polish (better names and descriptions
  "did not get us far enough") to collection architecture once skill
  count exceeds a handful.
- Makes discovery a first-class measurable requirement: realistic broad
  prompts plus trace inspection replace hand-tried happy paths.
- Reframes 20+ skill libraries as needing an index layer with shared
  setup rules — at the cost of a new single point of failure that also
  competes for truncated catalog space.
- Normalizes "skills don't compose" as the default: individually useful
  guidance needs routing, relationship metadata, and continuous
  measurement rather than isolated tuning.

## Verdict
- The diagnosis (discovery gap, trace-over-answer, CI loop) is solid
  and transferable, even if 10%→55% is directional rather than precise
  and 18% recall shows the problem is far from solved.
- For teams shipping more than a few skills the process cost is
  justified: the harness already paid for itself by redirecting effort
  from description-tweaking to architecture.
- **trial**: pilot the triggering/uptake/outcome split with a small
  pre-annotated scenario set in CI on one skill collection before
  committing to full agentic app evaluation.
