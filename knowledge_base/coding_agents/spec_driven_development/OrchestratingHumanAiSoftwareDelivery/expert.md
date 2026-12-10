> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Orchestrating Human-AI Software Delivery: A Retrospective Longitudinal Field Study of Three Software Modernization Programs

This is an industrial retrospective field report, not a controlled trial: three modernization programs (30k LOC COBOL banking, 400k LOC accounting, 30k LOC .NET/Angular mortgage) crossed with Traditional plus Chiron V1–V4. Read it for workflow design priors and measurement discipline, not for causal effect sizes.

## Claims vs. evidence

**Claim 1: Mature orchestration delivers large joint gains in speed, quality, and coverage.**
Evidence is descriptive but internally consistent. Portfolio summed weeks fall 36.0 to 9.3 (3.87x, −74.2%), modeled raw effort 1080.0 to 232.5 person-days (−78.5%), senior-equivalent effort 1080.0 to 139.5 SEE-days (−87.1%), validation issue load 8.03 to 2.09 per 100 tasks (−74.0%), and task-weighted coverage 77.0% to 90.5%. Every project beats its own baseline on both quality measures by V4. Rating: supported as association, not causation.

**Claim 2: The trajectory is two-step — early AI speed first hurts downstream outcomes, later orchestration fixes it.**
Strongest pattern in the data. V1/V2 compress duration (28.6 / 26.4 weeks) while issue load rises to 8.63 / 8.17 and coverage collapses to 52.6% / 57.6% versus 77.0% baseline. V3 inflects (13.8 weeks, 4.19 issues, 83.4% coverage); V4 dominates on all three. Project tables repeat it: e.g. Bank validation lengthens 2.0 to 3.0 weeks in V1/V2 before falling to 1.0 in V4. Rating: the best-evidenced claim.

**Claim 3: Gains come from orchestration, not mere agent availability or staffing mix.**
Partially insulated. V1 already has agent analysis, documentation, backlog generation, and autonomous execution, yet V1-to-V4 (same 5-person / 3-SEE scenario) still yields 3.08x speedup, −67.5% time and modeled effort, −75.8% issue load, +37.9pp coverage. That rules out headcount composition as the driver. It does not rule out confounded model, prompt, context, review-habit, and operator-learning changes across versions. Rating: plausible system-level attribution, no component-level attribution.

**Claim 4: Review containment explains part of the quality gain.**
Directly measured for V4 only: ~51.4% portfolio-weighted containment before validation (Bank 20 of 40 reach validation, ACAS 90 of 188, Mortgage 12 of 23). So the 2.09 validation issue load is partly a shift in *where* defects are caught, not pure defect prevention. Operationally valuable — earlier rework is cheaper — but not defect-density reduction. Rating: supported, and honestly disclosed.

**Claim 5: Senior-equivalent savings are robust.**
Sensitivity analysis carries this: V4 SEE reduction stays 78.5% even at junior weight w=1.00 and rises to 91.4% at w=0.25, because elapsed-time compression dominates. Leave-one-project-out results are stable (duration ratio 0.243–0.275). But effort remains modeled (5 × headcount × weeks), not logged hours, so utilization, supervision overhead, and rework cost are invisible. Rating: arithmetically robust, empirically thin.

**Cross-check: stage data corroborate the mechanism.** Analysis and planning compress most consistently while implementation and validation compress less uniformly, which fits an orchestration story — context preparation and decomposition scale better than defect-surface-bound coding and testing — rather than a uniform "everyone types faster" story.

## Genuinely new vs. repackaged

Genuinely useful, even if not theoretically novel:

- **Team-delivery as the unit of analysis.** Most literature measures individual completion or SWE-bench-style issue resolution. Measuring a program from understanding to validated first release across analysis, planning, implementation, and validation is rare field evidence.
- **Observed-vs-modeled separation.** Defining T(p,v), L(p,v)=100×I/N, task-weighted coverage, and E[raw]/E[SEE] with explicit staffing assumptions is a clean reporting discipline other field reports should copy.
- **Documented J-curve with numbers.** The V1/V2 "faster planning, worse validation" failure mode is frequently asserted about AI pilots; here it is quantified per stage and per project.
- **Time-to-readiness framing.** Largest V4 compression sits in analysis and planning (e.g. Bank 2.0→0.2 weeks each; ACAS 5.0→0.8 and 3.0→0.6), suggesting orchestration accelerates engineering readiness, not just code emission.

Repackaged or confirmatory:

- Acceptance-criteria validation, PR-based review, hybrid human-agent execution, and shared task boards are standard delivery hygiene; the paper bundles them, it does not invent them.
- The scaffolding-matters-more-than-raw-capability argument restates SWE-agent, OpenHands, and long-horizon-agent literature already cited.
- SPACE-framework motivation and Copilot productivity framing are imported, not extended.
- CLI-orchestrated pipelines (V2) as "architectural normalization with modest gains" confirms prior platform-engineering experience: plumbing without workflow and review gates rarely moves downstream quality.
- The staffing-scenario arithmetic (6-person traditional vs. 5-person agentic, 0.5 junior weight) repackages familiar capacity-planning math; its value is transparency, not novelty.

## Weaknesses and blind spots

- **Retrospective provenance.** Compiled from records plus practitioner recall with no cell-level provenance matrix. Durable telemetry versus reconstructed memory cannot be separated; uncertainty is unquantified.
- **Single organization, n=3, serial dependence.** Fifteen cells are successive configurations of one platform family in one firm, not independent replications. No significance tests are appropriate — and none are claimed — but readers will still overgeneralize.
- **Confounded evolution.** V1→V4 bundles architecture, workflow, models, prompts, context construction, review culture, and operator skill. No ablation isolates acceptance-criteria checks versus repo-native review versus hybrid execution.
- **Denominator drift.** Agentic backlogs are 1.8–2x more granular (Bank 400→800 tasks, ACAS 2500→4500, Mortgage 300→550). Per-100-task normalization is pragmatic but a task is not semantically constant across versions.
- **Escape-only quality.** Validation-reaching issues miss pre-validation defects (except approximate V4 containment counts), post-release reliability, maintainability, and convergence after first handoff.
- **Deployment excluded.** Dropped for inconsistent representation; effects leak indirectly into validation and coverage, leaving integration and release risk understated.
- **Modeled effort, not cost.** No labor-hour logs, no supervision/coordination overhead, no license or infra cost, no total lifecycle cost. SEE savings assume full-time staffing arithmetic.
- **Conflict of interest.** Both authors are Taller Technologies executives; no independent audit or blinded adjudication. Mitigations (full tables, descriptive language, sensitivity checks) help but do not remove incentive bias.
- **Missing counterfactuals.** No concurrent control, no failed-program reporting, no discussion of programs where orchestration overhead exceeds benefit (small, ambiguous, or research-grade work).
- **Coverage adjudication opacity.** First-release coverage depends on requirement scoping and who judges acceptance; without blinded adjudication, coverage gains partly reflect the same team defining and grading done.
- **No learning-curve separation.** Later versions benefit from accumulated codebase familiarity and operator skill on the same three programs, so part of V3/V4 gains may be practice effects rather than platform effects.

## Applicability

Applies to brownfield modernization with legible requirements and reviewable increments — migrations, stack upgrades, accounting/business-logic replatforming. Transfers less well to greenfield invention, exploratory research, hard real-time or safety-critical systems, and settings without repository discipline or acceptance criteria.

Adopt the mechanism selectively: task-centric backlog with machine-checkable acceptance criteria, repository-native branches and PR review before validation, hybrid routing (agents draft, humans decide on high-blast-radius changes), and staged quality gates (review vs. validation vs. post-release) with per-stage denominators.

- **Relevance to my work**
  - *AI/ML engineering:* copy the observed-vs-modeled metric split (elapsed time, escape issues, coverage as observed; person-days and SEE as modeled scenarios) and the review-vs-validation-vs-post-release staging for every pilot; require acceptance criteria on generated pipelines, evals, and data migrations before claiming velocity wins.
  - *Agentic systems:* treat V1→V4 as a design checklist — shared workspace plus auto-pickup, acceptance-criteria validators, repo authentication with branch/PR workflow, process monitoring, hybrid human-agent execution — and instrument containment rate (≈51% benchmark here) as a first-class agent metric alongside escape rate.
  - *Elisity data platform:* run modernization epics (connector rewrites, schema migrations, policy-engine changes) through the V4 pattern on one bounded service first; track analysis/planning compression separately from implementation/validation, since the paper shows early-stage compression is easy and late-stage stability is the binding constraint.

## What this changes

- Evaluate delivery systems, not completions. A coding-assistant win that shortens analysis while doubling validation issues and halving coverage (the V1 pattern) is a loss at program level.
- Gate every agentic pilot on downstream outcomes from day one: validation escapes per normalized work unit plus first-release coverage, not just cycle time.
- Sequence investments V3/V4-first: backlog decomposition, acceptance-criteria checks, and PR-native review before scaling autonomous execution. Tool-centric rollout without these controls is the configuration the data punishes.
- Plan staffing around supervision, not substitution: the 5-person agentic team (1 architect + 2 AI operators + 2 QA) plus ~50% review containment implies reviewer and QA capacity is the bottleneck, and junior-operator output needs explicit senior review bandwidth.
- Demand provenance in the next field study: contemporaneous telemetry, cell-level source tags, logged hours, post-release defects, and ablation of validation versus review versus hybrid routing.
- Treat per-task rates as provisional. When agents inflate task counts, pair L(p,v) with per-requirement and per-LOC views so granularity games cannot masquerade as quality gains.
- Do not skip the V1 warning: rolling out agents as local tools without acceptance gates predictably trades planning speed for validation debt, longer V1-style validation stages, and coverage regression.

## Verdict

Useful as a cautionary J-curve plus a practical orchestration template, unusable as a causal ROI proof. Effect sizes are large and directionally consistent across all three programs, the V1-to-V4 contrast is the right comparison, and the authors disclose retrospective scope, denominator drift, escape-only quality, modeled effort, and executive conflict of interest rather than hiding them. But single-firm recall data, fully confounded version bundles, and absent post-release and cost evidence mean no organization should budget the 74–87% savings in advance. Pilot the V4 bundle on one bounded modernization stream with independent adjudication and full-lifecycle tracking, and expand only if review containment and validation escapes replicate. **trial**
