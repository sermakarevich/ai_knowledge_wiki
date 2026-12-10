> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Simplicity is Enough: ReAct Agents for Prompt Optimization — Intermediate

## The problem

Prompting has become the primary way teams adapt large language models to new tasks without
updating weights, so automatically improving the instructions themselves — prompt optimization
— is an attractive alternative to fine-tuning. The field has responded with increasingly
elaborate machinery: evolutionary operators, Pareto archives of trade-off candidates, Bayesian
surrogates over instruction-plus-example combinations, tree search over edit operators, and
hand-crafted per-module feedback functions. Each adds outer-loop complexity, thousands of
evaluation rollouts, and per-task tuning expertise.

The paper asks whether that complexity is necessary. Its central claim is one of sufficiency:
competitive prompt optimization does not require elaborate evolutionary mechanisms, and a
simple agentic loop guided by a natural-language protocol can match specialized optimizers with
far fewer evaluations. A second motivation is methodological: evaluation variance across runs
can materially change apparent rankings, so single-run comparisons mislead, and frontier-model
familiarity with public benchmarks may mask whether an optimizer genuinely reasons about
failures or merely recalls latent task knowledge.

There is also a credit-assignment problem. In multi-stage compound systems — say a
four-predictor retrieval pipeline where a summarizer feeds a query generator which feeds another
summarizer and a final answerer — a change to one module's instructions can harm downstream
modules, and localizing the responsible prompt is non-trivial. Single-prompt methods such as
APE (generate-then-select), OPRO (trajectory-conditioned proposals), APO (error-driven
refinement with bandit/beam tuning), and PromptAgent (tree search with per-node evaluation) do
not address this regime, while compound-system methods such as TextGrad (critiques
backpropagated through a user-defined graph), DSPy with MIPROv2 (Bayesian optimization over
instructions and demonstrations), and GEPA (reflective evolution over a Pareto archive, the
principal baseline) solve it at heavy rollout cost.

## Main ideas

1. **ReAct optimizer agent.** Optimization is cast as a ReAct-style loop, in the sense of the
Yao et al. reasoning-and-acting paradigm, where an optimizer model alternates thinking and acting
with tools. Each round it evaluates the target system on the training set, diagnoses the
worst-scoring cases against gold reasoning trajectories or expected outputs, clusters failures
into dynamically chosen error categories, and distills diagnostics into a revised prompt set. The
same skill prompt is used across optimizer models, so the optimizer is model-agnostic, and the
environment exposes inspection, editing, execution, results-analysis, and logging tools through an
MCP server with OpenTelemetry-backed traces.

2. **Single lineage with best-on-train selection.** Instead of a candidate beam as in APO or a
Pareto archive as in GEPA, ReAPO refines one prompt lineage and returns the best-scoring version
on the training split, with round-tagged checkpoints enabling rollback. This trades exploration
breadth for sample efficiency: cost is fixed in advance at most (R+1) times the training-set
size, with R equal to 5 by default and 6 on IFBench (a verifiable instruction-following
benchmark), independent of the optimizer model. No held-out validation drives selection; the
prompt freezes before test evaluation.

3. **Pipeline-aware attribution with anti-memorization.** In multi-stage systems the protocol
traces inter-module data flow to localize the prompt responsible for each downstream failure —
judging, say, a summarizer feeding a query generator by retrieval quality (bridge facts, entity
names, relations) rather than final-answer quality — unlike GEPA's round-robin module choice.
Revisions are cumulative and surgical, appending category-specific strategies per round rather
than rewriting. An anti-memorization constraint bans verbatim reuse of training inputs, gold
outputs, or traces and forbids worked examples from real datapoint data, requiring clearly
synthetic placeholders plus a pre-application leakage check.

4. **Uncertainty-aware and cross-model evaluation.** The paper reports bootstrap 95% confidence
intervals over five runs, compares complete procedures on shared programs, scorers, and splits
rather than information-matched controllers, and tests zero-shot transfer of prompts optimized
on GPT-4.1 Mini (a compact OpenAI model used as system model) to Qwen3.5-9B (a dense 9B open
model from Alibaba's Qwen team), plus full optimization with Qwen3.5-9B as both optimizer and
system model. Enterprise evaluation extends this to five real agentic tasks scored by batteries
combining LLM judges with deterministic checks of outputs, tool choice, arguments, and order.

## How it works

Runs start from an initial system and its component prompts — on public benchmarks the same DSPy
programs released with GEPA's artifact, run as-is: HotpotQA and HoVer (multi-hop QA and
fact-verification benchmarks) as four-predictor retrieval pipelines, IFBench and PUPA
(instruction-following and privacy-conscious delegation benchmarks) as two-predictor systems, and
AIME and LiveBench-Math (math reasoning benchmarks) as single predictors. The optimizer,
implemented as a LangGraph agent with no shell or file-edit tools, sees only its MCP inventory:
agent inspection, single-shot editing via update_prompt, async execution, results analysis,
scoped logging, and usage tracking, with a 600K-character context budget (400K for local models)
and an anti-termination guard against premature stopping.

Each round follows a fixed loop under zero-padded labels like round_001. The agent analyzes the
previous round's failures, focusing on the worst cases (up to 15 under the full skill prompt),
classifying them by reasoning-error type — quoting actual versus expected outputs and, where
gold solutions exist, extracting generalizable patterns such as recurring formulas rather than
copying answers — and prioritizes any prompts still at bare defaults. It saves the new prompt
with save_optimizer_log before applying it with update_prompt, launches evaluation with
run_agent_async, blocks with wait_for_run, and logs scores. Improvements are kept and regressions
reverted from the saved checkpoint, except that on small sets under 100 datapoints, shifts under
about 5 points are treated as possible noise and judged by which examples flipped.

After all rounds the agent writes final_summary.md with a score-progression table, what worked
and what did not, and the final best score, then resets prompts to the best version. Because the
loop evaluates the training set once per round plus the initial run, total cost is bounded by
(R+1) times the training size regardless of optimizer model — which is why rollout counts, not
latency- or price-dependent wall-time and dollars, are the paper's durable efficiency measure.

## Evidence & results

On six public benchmarks with GPT-5 (a frontier OpenAI model) as optimizer and GPT-4.1 Mini as
system model, ReAPO matches or exceeds GEPA with 2.5 times fewer rollouts on LiveBench up to 7.8
times fewer on HoVer. Recomputed at October 2026 GPT-4.1 Mini list prices without cached-input
discounts, totals are $17.4 versus $64.5 — roughly a quarter — with GEPA using 1.3 to 5.7 times
more tokens per benchmark, and wall-time totals of 5.3 versus 20.5 hours (GEPA 2.3 to 9.4 times
slower per benchmark, e.g. 46 minutes versus 7h16m on AIME). GEPA's extra rollouts rarely raise
test scores; it leads meaningfully only on PUPA under the GPT-4.1 Mini optimizer.

Prompts optimized on GPT-4.1 Mini keep their gains zero-shot on Qwen3.5-9B. Intervals overlap on
four of six benchmarks, but ReAPO leads HoVer by 3.6 points with non-overlapping intervals and
reverses PUPA (95.9% versus 90.5%). The PUPA score averages answer quality and external-request
privacy, and ReAPO's prompt separates the objectives with a strict privacy boundary on the
external-model request, while GEPA's entangles anonymization with task fidelity: on GPT-4.1 Mini
GEPA wins privacy 93.9% to 88.9% despite lower quality, but on Qwen3.5-9B ReAPO wins both
(96.1% versus 86.9% privacy, 95.8% versus 94.0% quality). With Qwen3.5-9B as both optimizer and
system model, its prompts match GPT-5-optimized ones within wide intervals on two enterprise
tasks, beating baselines by 41–48 points on Claim History and ~25 on Product Questions.

On five enterprise tasks at matched budgets with GPT-5 as optimizer, ReAPO beats GEPA with
non-overlapping intervals on three of four modified tasks — Product Questions (+19.3 over GEPA;
ReAPO +8.9 over baseline where GEPA regresses 10.4 below it), Meeting Management (+15.9), and
SQL (+4.1) — while neither method improves Customer Support Triage, where edits destabilize the
router loop and both return the baseline. GEPA keeps Claim History under the original protocol
(90.3% versus 80.2%) because an early ReAPO revision emitted plain-text JSON instead of the
required submission tool and the lineage inherited it; system-level finalization enforcement
raises ReAPO to 94.4% on repeat runs.

Ablations show when introspection matters. With weaker GPT-4.1 Mini as optimizer, removing
Results Analysis tools (per-datapoint scores, feedback, inputs, traces) collapses HotpotQA from
68.5% to baseline ~39.3%, so tools are essential without strong internalized task knowledge. With
GPT-5 the gap vanishes on public benchmarks — at most 3.4 points on HoVer, ablated variants above
baseline everywhere — consistent with distilling latent knowledge. But on enterprise workflows the
same ablation costs under a point on familiar SQL yet up to 35.0 points on Meeting Management,
supporting a saturation account: aggregate scores suffice where the optimizer knows the task,
traces matter where it does not. The full skill prompt over 15 worst cases beats a trimmed
unguided 5-case variant by 2.8–7.4 points except on IFBench, and Claude Opus 4.6 (an Anthropic
frontier model) as optimizer matches or slightly exceeds GPT-5 on five of six benchmarks.

## How to apply it

Fix a small round budget up front — five rounds plus initial evaluation is the default, six for
instruction-heavy tasks — since cost is (R+1) times training size and predictability is the
advantage. Give the optimizer a written protocol with the load-bearing rules: evaluate the full
training split each round, focus on worst cases, classify failures by error type across
datapoints, attribute to modules by tracing data flow, edit surgically and cumulatively, select
best-on-train with checkpoint rollback, and enforce anti-memorization with synthetic-only
examples plus a leakage check. Expose only narrow tools — run evals, fetch per-datapoint scores
with justifications, retrieve traces and gold behaviors, read/write named prompts, log and
revert — and withhold shell, dataset, and config access so the agent cannot game the eval.
Expect the strongest returns on proprietary multi-step tool-use workflows and multi-module
pipelines, report bootstrap intervals over at least five runs rather than single scores, and
validate transfer zero-shot to a cheaper deployment model before committing.

## Limitations & open questions

The protocol is natural language whose execution is delegated to the optimizer and never
enforced: weaker models deviate or stop early, and without tool references in the prompt a
GPT-4.1 Mini-class optimizer calls missing tools indefinitely. The budget is fixed rather than
progress-aware, so compute is spent after plateauing; the authors name plateau-triggered stopping
as future work. Single lineage is the deeper trade-off: an early accepted revision propagates
forever, so one interface misdiagnosis corrupts all later rounds, and checkpointing rolls back
but cannot recombine complementary candidates solving disjoint subsets — the mechanism behind the
residual PUPA gap to GEPA/GEPA-Merge and the corruption-and-repair dynamics on routing tasks.
Cost figures reprice both methods at identical list rates excluding test-evaluation calls,
wall-time comes from one machine without latency controls, and methods keep their own evidence
interfaces, so results compare complete procedures, not information-matched search. Open
questions include when a frontier optimizer is worth it versus a dense 9B tool-capable one, how
to add recombination without losing the fixed-budget guarantee, and which protocol parts can be
hardened into enforced checks without rebuilding the machinery the paper removes.
