> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: MediumOne Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product | by Provectus | Provectus Articles | Medium

## Claims vs. evidence

Numbers below are existence proofs from one team, not benchmarks.
Each headline claim has a plausible mechanism but thin measurement.

- **Onboarding: 1–2 weeks → day one.** Mechanism (clone one repo, run
  `setup.sh`, get all services plus docs and assistant config) is concrete.
  Evidence is a single-team anecdote: no cohort size, no "onboarded" definition,
  no before/after protocol.
- **Cross-repo shipping: ~30 min → under a minute of confirmation.** One `commit`
  command scans repos, cuts consistent branches, drafts messages from diffs,
  opens MRs via MCP, updates the ticket. Saving is typing toil, not review
  latency, CI time, or rollout risk; no data on failed fan-outs or MR wait time.
- **Live architecture baseline in one afternoon.** Running Product / Roadmap /
  Architecture commands against the running system plus senior correction
  plausibly yields a first draft — but generation is conflated with validation,
  and post-afternoon staleness is unmeasured.
- **Single-engineer end-to-end ownership.** Shared `CLAUDE.md`, per-stack agent
  profiles, skills, and AWOS artifacts let engineers borrow specialists'
  conventions. Missing: defect rate, rework, cross-stack bugs caught in review —
  ownership could mean leverage or overreach.
- **Safer assistance via shared whole-product context.** Directionally sound
  (less guessing at unseen contracts), but unquantified: no hallucination-rate
  comparison, no token-budget analysis, no account of wrong shared context.
- **Overall posture:** honest practitioner report with explicit non-fit
  conditions, yet still n=1, no control group, no longitudinal follow-up.
  Copy the mechanisms; discount the stopwatch.

## Genuinely new vs. repackaged

Most parts are known patterns; composition and placement are the contribution.

- **Repackaged: the orchestrating repo.** Meta-repos, manifest repos
  (Android `repo`), umbrella charts, env bootstraps, and service catalogs long
  solved "see everything without merging histories." Git-ignored `services/`
  from a URL list is a pragmatic manifest minus submodule pinning pain.
- **Repackaged: monorepo/submodule rejection.** Independent CI, lifecycles, and
  cadences blocking a monorepo, plus submodule drift pain, restate industry lore.
  "Don't rewrite pipelines while shipping" is sound, not novel.
- **Repackaged: Spec → Tech → Tasks → Implement → Verify.** RFC plus plan plus
  acceptance criteria, familiar from ADRs, Spec Kit, and slash-command
  workflows. Markdown chaining ("nothing lives only in chat") is hygiene.
- **Genuinely useful: AWOS lifted per-service → per-product.** The chain
  (frontend prop → API contract → migration → infra var) must live in one place.
  Most spec tooling is repo-scoped; product-scoped specs match how microservice
  features actually couple. This placement is the sharpest move.
- **Genuinely pragmatic: Commit Fan-Out plus compatibility discipline.** Multi-PR
  bots exist, but "one additive, backward-compatible semantic change, mergeable
  in any order, linked to one spec; human sequences incompatibility" turns
  scripting into a deployability contract, with `refresh.sh` preventing drift.
- **Framing novelty: Ж-shaped engineering.** T-shaped generalism repackaged as
  spine-of-judgment plus cross-stack arms, with the assistant supplying encoded
  conventions. Memorable, rhetorically effective, analytically thin.

## Weaknesses and blind spots

- **No partial-failure story.** 2-of-4 MRs opened, one push rejected, ticket
  update failed — no idempotency, rollback, or reconciliation is described.
  Atomicity across independent repos is unavailable; review-before-push
  does not supply it.
- **Shared-layer drift replaces service fragmentation.** Central instructions,
  profiles, skills, hooks, and `context/` rot unless owned. No CODEOWNERS,
  freshness checks, or conflict-resolution policy for specialist checklists.
- **Context-window economics ignored.** One IDE window of visibility is not one
  prompt of context. No token budgets, exclusion rules, compaction, or analysis
  of silent truncation of the product tree.
- **Verification = acceptance-criteria quality.** Admitted, then under-explored:
  no contract, integration, property, or mutation testing; "structured pass"
  can easily mean LLM self-grading without independent checks.
- **Any-order merging asserted, not enforced.** Schema migrations, app-store lag,
  and frontend/backend skew routinely defeat backward-compatible intent; the
  hardest cases fall back to manual sequencing with no automation help.
- **Clone-everything breaks least-privilege.** Honestly listed as non-fit, yet
  contractors, regions, and regulated services make that exclusion cover many
  real multi-repo products — narrowing applicability substantially.
- **Parallel-pipeline rule unenforceable as stated.** "Avoid stacking in-flight
  features on the same modules" needs a module map, lock, or conflict detector;
  otherwise two specs touching one contract will race.
- **Large version-sensitive surface.** Six config categories plus MCP servers,
  hooks, and custom commands must track Claude Code evolution; Cursor/Copilot
  portability is claimed ("equivalents exist") but not demonstrated.

## Applicability

Strong fit: 3–8 repos with independent pipelines, frequent cross-cutting
features, one assistant used daily, stable boundaries, uniform repo access.
Weak fit: single service, mid-reorg service map, access-walled services, or no
shared assistant practice — per the article's own non-fit list.
Adopt incrementally: per-repo Spec→Verify first, shared layer only when
per-repo context demonstrably binds, fan-out added last.

- **Relevance to my work**
  - **AI/ML engineering:** version prompts, profiles, skills, hooks, and MCP
    wiring as reviewed team artifacts with owners — not personal dotfiles; keep
    one product-level `context/` tree spanning API, pipeline, and eval harness.
  - **Agentic systems:** reuse the Spec→Tech→Tasks→Implement→Verify artifact
    chain as an agent harness — each markdown output grounds the next step, and
    Verify hosts contract tests, eval gates, and judge rubrics instead of vibes.
  - **Elisity data platform:** ingest-schema → migration → API-contract →
    UI/policy-surface → infra-var changes mirror the article's prop-to-var
    chain; product-scoped specs plus backward-compatible fan-out fit connector,
    policy, and telemetry changes merging in any order.

## What this changes

- **Unit of spec becomes the product, not the repo.** Once features couple four
  repos, repo-scoped specs re-fragment the reasoning the method meant to unify.
- **Assistant configuration becomes infrastructure.** Instructions, profiles,
  skills, MCP wiring, hooks, and commands deserve pipeline-grade ownership and
  deprecation — they shape every assisted diff.
- **Toil separates from risk.** Fan-out kills branching/committing/ticket-typing
  toil; it does not kill ordering, compatibility, or migration risk. "Automate
  the typing; engineer owns the judgment" is the right boundary if literal.
- **Brownfield spec-driven work becomes viable.** Extracting architecture from
  running code plus senior correction makes docs a byproduct of the workflow —
  provided someone curates them afterward.
- **Small-team whole-product ownership becomes conditional.** The Ж-engineer
  holds only when specs carry intent precisely and assistant conventions carry
  stack knowledge faithfully; remove either leg and it becomes end-to-end risk.

## Verdict

Field manual, not validated method: layout, scripts, config categories, AWOS
pipeline, fan-out rules, and non-fit list are concrete enough to copy, while
stopwatch numbers stay directional. Copy discipline before scaffolding —
artifact-chained specs, backward-compatible contracts, reviewed fan-out — and
defer the full layer until per-repo specs actually bind. For AI-assisted
platform teams with stable multi-repo boundaries, including Elisity-style
data-platform work, trial on one cross-cutting thread measured by review
latency and rework, not typing time: **trial**
