> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: AnchorOpt: Structured Runtime Optimization in Agent Harnesses

AnchorOpt fixes the agent and learns small, inspectable runtime rules — *anchors* — at named points in the loop.
This analysis uses only `summary.md` and `wiki/*.md`; every number below keeps its split, metric, and sample-size qualifier because several headline effects change meaning without them.

## Claims vs. evidence

- **Task success improves on several hosts, not uniformly.**
  - BFCL Agent Memory: +4.0 percentage points strict test success with MiniMax M2.5 in the summary's headline comparison.
  - AppWorld task-goal completion (TGC, not scenario completion): MiniMax 55.2% → 60.6%; Granite 4.1-30B 26.7% → 30.0% (+3.3 points).
  - The AppWorld Granite margin is fragile: nominally identical runs vary by roughly 2–5 successful tasks per 90-task pass, so +3.3 points is sensitive to repeat sampling.
- **It beats open-ended Self-Harness mainly by finding deployable edits where Self-Harness finds none.**
  - Self-Harness modifies only 2 of 6 BFCL hosts and retains the native harness `H0` on the other four; it also retains `H0` on Granite AppWorld, where an AnchorOpt post-generation/pre-execution controller gains +3.3 TGC points.
  - This is not a clean four-way treatment effect: gains are relative to each method's own recorded `H0`, on matched within-host queries, with different native configurations, selection rules, budgets, and repetitions.
  - "`H0` retained" is explicitly *not* a measured zero effect — it can mean no candidate was found or a candidate was rejected.
- **Global prompt optimization (GEPA) and local control solve overlapping but different failures.**
  - GEPA raises Qwen BFCL test success 19.1% → 35.7%, yet backend effects diverge: key–value 3/24 → 2/24, recursive-summary 7/20 → 17/20, vector 6/40 → 11/40.
  - Frozen composition: Granite 4.2-30B 36/84 combined vs 30/84 GEPA and 29/84 AnchorOpt; Gemma 4 12B 38/84 vs 25/84 and 27/84.
  - Only Gemma's increment is clearly separated from zero (paired bootstrap 95% interval [+7, +20] cases, single execution); Granite's is [−2, +14] cases, p = 0.21 — an observed gain, not a distinguishable one.
  - On TRAIN+DEV the same combinations overlap heavily (Granite combined only +5 cases over GEPA at 150 vs 145; Gemma 133 vs AnchorOpt-alone 137), because GEPA already removes many controller activations (e.g. Granite pre-execution firings 35→0, 43→4, 61→15 by backend).
  - Mechanism dependence is the strongest evidence here: on MiniMax a vector read-side controller adds nothing to a frozen GEPA prompt (29/104 either way, firings verified), while a key–value capacity/write-side controller adds further gains.
- **Zero-shot transfer works when the target host fails the same way, and fails otherwise.**
  - A frozen 11-controller portfolio learned on Granite 4.2-30B transfers unchanged to four BFCL hosts: test gains of +19.0 points on Gemma 4 12B (16 cases), +4.8 on Granite 4.2-8B (4 cases, p = 0.34), +3.3 on MiniMax M2.5, and 0.0 on Qwen3.6-35B (27→27 correct, +7/−7 flips).
  - The explanation is failure-profile match, not interface compatibility: Gemma's native host answers without a memory lookup in ~96% of test episodes, while Qwen already issues tool calls in ~97–100%.
  - TRAIN+DEV transfer gains cannot be read as unseen-query generalisation: those 303 queries selected the source portfolio, so they measure host transfer only. TEST (84 queries) was never used for discovery or selection.
- **Repeated-execution reliability improves in one concentrated cell, not in general.**
  - τ-bench, Granite 4.1-30B airline (n = 20): pass[1] 0.188 → 0.350, pass[4] 0.000 → 0.350, with 7/20 tasks succeeding in all four trials vs none natively.
  - Across nine host–domain cells the mean pass[1] gain is only +3.6 points, and MiniMax airline pass[4] *falls* 0.600 → 0.450 despite pass[1] rising 0.688 → 0.775.
  - Each τ-bench cell installs a single learned controller, not a converged portfolio, so this is evidence for a mechanism, not for portfolio-level reliability.
- **Constraint reduction is real but decoupled from task completion.**
  - CCTU (Qwen3.6-35B, one human-authored controller): total violations −11.6% train / −8.8% test, but solve rate and perfect-solve rate are unchanged and train accuracy slips slightly.
  - Firing every turn removes 326 length violations but introduces 409 redundant identical tool calls; limiting to one activation per episode removes 188 and introduces 23 — local violation counts are a bad objective on their own.
- **Autonomous discovery works, within adapter limits and unmatched protocols.**
  - Blind Opus→Granite: five controllers, optimisation set 30.0% → 37.6%, test 16.7% → 21.4%; MiniMax: two controllers, test 42.7% → 46.7%; Qwen retains `H0`.
  - The learner independently finds a thin-retrieval condition (a successful call returning insufficient evidence → selective cross-container merge) and rediscovers a no-tool-call controller — but thin content is related to the human-guided weak-retrieval signal, not a wholly new failure class.
  - Human-guided search reaches larger training gains over more failure mechanisms, under a distinct, unmatched protocol; the gap is not an estimate of human guidance value at matched budget.
- **Deployment checks are cheap; everything around them is not.**
  - Activation checks cost ~4 μs per decision with no optimiser-model calls at inference.
  - But end-to-end input tokens rise 18–43% over native across three BFCL hosts, driven by retrieval/verification calls the interventions trigger.
  - Optimisation is token-heavy: normalised (~1 repetition) ≈157M tokens for AnchorOpt vs ≈67.5M Self-Harness and ≈257M GEPA; full runs reach 338M–778M.
  - "Higher TRAIN+DEV success at matched budget in 5 of 6 comparisons" is a selection-stage comparison on archived incumbents, not a test measurement — the authors state neither result establishes uniform superiority.

## Genuinely new vs. repackaged

- **Genuinely new as a synthesis and discipline, not as components:**
  - Making the boundary `ℓ` part of the learned object `A=(ℓ, φ, μ)`: choosing pre-generation, post-generation/pre-execution, or post-execution jointly constrains what can be observed (`φ(o)`) and what can still be changed (`μ(z)`), pruning impossible signal–action pairs *before* evaluation (no inspecting a future tool error; no suppressing a completed call).
  - Whole-corpus counterfactual acceptance against a moving incumbent: `Δtrain > 0` and `Δdev ≥ 0` vs the current portfolio, with trajectories regenerated and residuals re-mined after each acceptance — trigger-filtered gains are explicitly diagnostic only.
  - Sensor/actuator separation in the search itself: policy search under fixed signals first; signal expansion only when budgeted search stalls; changing boundary ≠ expanding signals.
  - Adapter/core split with offline optimisation: a strong model (e.g. Claude Opus) can do failure attribution and proposal for a fixed cheap host, then exit the inference path entirely.
  - The empirical programme itself: frozen composition with GEPA, zero-shot cross-host portfolio transfer, pass[k] reliability, and intervention-frequency ablations measured on the same framework.
- **Repackaged or prior art, competently assembled:**
  - The five operators (NoOp, Reprompt, Suppress, Substitute, Transform) are classic middleware/guardrail semantics — pre/post hooks and interceptors around tool calls.
  - Reprompt-on-failure is Reflexion-style feedback; runtime condition→action dispatch is conditional guardrails/enforcement, now search-optimised.
  - Backward localisation is hindsight/counterfactual credit assignment applied to traces, i.e. failure-taxonomy and error-localisation analysis with an intervention attached.
  - Alternating signal/policy search is block-coordinate-style greedy search, not continuous coordinate descent; sequential portfolio building is greedy forward selection.
  - Train-improve / dev-non-regress promotion with a frozen test is standard validation discipline from DSPy/GEPA-style program and prompt optimisation.
  - LLM-mined failures → proposed patches → regression-tested acceptance is the Self-Harness loop; AnchorOpt's contribution is restricting *what a patch is allowed to be*.
- **Net assessment:** the novelty is the constrained representation plus the acceptance discipline, and the evidence that this restriction buys deployable controllers where open-ended source edits mostly buy nothing. There is no new learning theory, convergence guarantee, or optimiser in the usual sense.

## Weaknesses and blind spots

- **Reporting does not support head-to-head rankings.** Tables 2–3 are not fully paired, identically initialised four-way experiments; GEPA deploys its validation-selected prompt even if test later worsens, while AnchorOpt/Self-Harness can hide behind `H0 retained`. Absolute percentages across methods compare different native harnesses.
- **Small samples and unmodelled run variance.** BFCL test is 84 queries; several composition results rest on a single stochastic execution whose run-to-run spread (e.g. Gemma GEPA TRAIN+DEV 109 vs 128 across runs) exceeds what the query bootstrap captures. Granite composition and most transfer test gains are statistically inconclusive.
- **Greedy sequential acceptance has a demonstrated blind spot.** On Granite 4.2-8B recursive-summary, two individually rejected controllers jointly raise TRAIN 33/76 → 41/76 but DEV 23/33 → 22/33, so the pair is rejected. Beneficial joint moves that no single controller passes are systematically excluded, and order/conflict resolution (adapter-defined, portfolio-order) is under-specified.
- **Adaptive selection risk remains.** Repeated train/dev-gated selection over many candidates, sometimes on a 33-query dev slice, is exactly the setting where empirical acceptance does not guarantee safety or generalisation — the authors concede an untouched final evaluation is required, which is good practice but not a remedy for selection pressure upstream.
- **The adapter is the hidden research artefact.** BFCL ≈3.3K lines and AppWorld ≈1.9K lines (coding-agent assisted) expose the signals and executable actions that bound everything learnable; automated adapter construction/verification is future work. Some powerful actions (cross-container merge, capacity recovery) were adapter-added mechanisms composed from native tools — not native operations and not synthesised by AnchorOpt — so part of the "learning" is human interface design.
- **Expressiveness ceiling.** AnchorOpt optimises runtime control inside a fixed loop: it does not redesign memory, orchestration, or the agent loop; the operator vocabulary is five; Reprompt guarantees issuance, not host compliance. The blended context/text signal (Eq. 5) is explicitly an admissible extension, "not an additional accepted controller in the reported BFCL results."
- **Objective mismatch.** The main optimisation maximises task success; latency, intervention frequency, and token/tool cost enter only as possible extensions. CCTU shows why this matters: fewer violations, same solve rate, and a frequency policy that trades 138 extra violations removed for 386 extra redundant calls.
- **Cost-effectiveness is unproven at the margin.** On Granite 4.2-30B, GEPA reaches 35.7% test success with 3.45 calls/query vs AnchorOpt 34.5% with 5.20 calls/query and ~2.4× the input tokens/query (24.7k vs 10.4k native). The 4 μs figure benchmarks the check, not the episode.
- **No lifecycle story.** Portfolio maintenance under host-model, workflow, and task drift is future work; transfer evidence says reuse helps only with failure-profile match, so a shipped portfolio is a liability to revalidate, not an asset to assume.
- **Discovery audits reveal silent failure modes.** Boundary mismatches, unavailable signals, and unsupported actions can masquerade as "policy didn't work" (an earlier capacity prototype triggered but requested an unavailable action). Without the four-state audit — proposed / feasible / actually executed / downstream-accepted — negative results are uninterpretable, and the paper's own autonomous arm cannot yet replicate the human-guided signal-expansion step (T4) on its own.

## Applicability

- **Where the pattern fits:** an existing, instrumentable harness; repeated, consequential, locally observable decisions (tool call issued or not, write accepted or rejected, retrieval thin or sufficient); a stable-enough task distribution to amortise offline search; and permission to intercept execution, not just to edit prompts.
- **Where it does not:** no hooks into the loop; one-off or rapidly drifting tasks; failures whose cause is architectural (wrong memory system, wrong orchestration) rather than a located decision; or settings where an extra retrieval/reprompt call is more expensive than the failure it prevents.
- **Condition for composition with prompt optimisation:** re-mine residuals against the *current* (e.g. GEPA-optimised) incumbent and keep only controllers addressing a residual bottleneck. Frozen-then-glued composition works when stages differ (write-side vs read-side) and duplicates when they coincide.

**Relevance to my work**

- *AI/ML engineering:* treat the harness as an eval surface with three loggable boundaries — pre-generation context, post-generation/pre-execution proposed calls, post-execution results — and record proposed / eligible / executed / downstream-accepted separately for every candidate rule, so "didn't help" is never confused with "never fired."
- *AI/ML engineering:* adopt the acceptance discipline for any learned guardrail: whole-corpus marginal delta vs the incumbent (`Δtrain > 0`, `Δdev ≥ 0`, averaged repeats for stochastic hosts), frozen test afterwards, and cost (extra calls, tokens, redundant actions) inside the gate rather than reported afterwards.
- *Agentic systems:* when a failure surfaces (e.g. fact missing at retrieval), localise backward to the consequential earlier decision (rejected capacity write) before patching the symptom; a later-stage fix often mechanically cannot create the missing state.
- *Agentic systems:* never optimise intervention text without its activation condition — the same read-side instruction is accepted under a vector condition and rejected under key–value (and vice versa for capacity recovery); condition and action are one learned decision.
- *Agentic systems:* use a strong offline optimiser for attribution/proposal against a cheap fixed host, then deploy the portfolio without the optimiser in the loop; budget for re-mining after every prompt/host change instead of assuming frozen composition.
- *Elisity data platform:* the direct analogue is pre-commit interception in data/ETL agents — boundary = before write/commit, signals = schema/capacity/duplicate-id/partial-data checks, operators = suppress destructive operation, substitute corrected call, transform/repair payload — with one-shot caps to avoid CCTU-style redundant-call blowups in expensive pipelines.
- *Elisity data platform:* port the thin-retrieval lesson to data-quality checks: a successful query returning insufficient evidence should trigger a targeted enrichment/merge *before* downstream consumption, judged by end-to-end task/job success, not by violation counts alone.
- *Elisity data platform:* expect the adapter, not the algorithm, to be the cost centre (signals/actions per source/sink), and plan portfolio maintenance — inspect, revalidate, retire rules per host version — as an ongoing operational duty under drift.

## What this changes

- **The unit of optimisation moves** from "the prompt" or "the code" to a located decision: boundary + observable condition + executable action, each independently inspectable and removable.
- **Feasibility before empirics:** search spaces that can only propose mechanically valid interventions waste less budget than open-ended source editing — plausibly why Self-Harness retains `H0` on 4 of 6 BFCL hosts while AnchorOpt usually deploys something.
- **Debugging workflow changes:** residual mining → backward localisation → counterfactual whole-corpus test against the incumbent becomes the loop, replacing "read the failing trace, patch intuition."
- **Global vs local optimisation is sequenced, not opposed:** prompt optimisation first, then re-mine what survives; local controllers that duplicate the prompt's stage add cost without value.
- **It does not change** the underlying loop, memory architecture, or model — and its gains are host-, backend-, and mechanism-specific, so it should be read as a method for extracting residual value from a fixed system, not as a route to a better architecture.

## Verdict

AnchorOpt is a credible, unusually honestly reported framework whose core idea — constrain the search to boundary-feasible local decisions and accept only whole-corpus improvements against the incumbent — is sound and transferable.
The evidence supports conditional, mechanism-specific gains (clearest: capacity/write-side and no-tool-call/retrieval controllers; Gemma transfer; Granite airline reliability) and does not support uniform superiority, cheap optimisation, or push-button autonomy: adapters are hand-built and large, samples are small, several headline increments are statistically inconclusive, and inference cost rises materially.
The right adoption shape is a narrow pilot on one instrumented harness where a pre-execution failure is expensive, with paired evaluation, cost-inclusive gates, and a frozen untouched test — judged on downstream task value, not violations prevented or firings counted.
**trial**