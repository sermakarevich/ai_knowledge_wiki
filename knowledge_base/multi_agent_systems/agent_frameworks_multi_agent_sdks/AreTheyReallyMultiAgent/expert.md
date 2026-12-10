> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems

This paper is a measurement study, not a new architecture: 443 deployed LangGraph systems,
coded by hand for claimed vs. implemented vs. deployed architecture under a control-based
definition of agency. Its value is corrective — it quantifies how far README language,
graph visualizations, and container boundaries each lie from what actually executes.

## Claims vs. evidence

The central claim — most "multi-agent" systems are not — survives unusually thorough testing.
Over the execution closure, 34.3% are workflows (no LLM-selected transition) and 33.0% are
single-agent, for a combined 67.3% [62.8–71.5]; only 21.0% are fixed-roster multi-agent
(median 4 agents, max 12, one-third exactly two) and 11.7% build their roster at runtime.

Of 359 system-scoped claimants, 52.9% are consistent, 40.7% [35.7–45.8] overstate multiplicity,
and 6.4% understate (exact binomial p < 1e-22). A multi-agent claim recalls 75 of 93
multi-agent systems but has only 49.0% [42.3–55.8] precision: 71 multi-agent claims describe
fixed workflows, nearly matching the 75 true hits. Single-agent claims do better at 68.9%
correct, yet 73.0% of measured workflows still claim to contain agents.

The gap is not a coding artifact. It persists across seven robustness variants (35.0–45.2%),
under both alternative agent definitions (43.2% and 37.6%), does not vary with stars
(Holm-adjusted p = 1.00), and widens by cohort: claimed multi-agent share rises 31.4% (≤2024)
to 55.1% (2026, p < .001) with no significant rise in measured 2+ agent share (p = .14).

Two deployment claims are equally well supported. First, 88.9% run the whole graph in one
container; only 3 of 443 give an agent role its own container, and service boundaries follow
agent roles in just 1 of 93 multi-agent systems. Only 4.7% are multi-instance. Second,
capability — not provisioning — separates classes: multi-agent and roster systems run
model-generated code at 45% and 50% vs. 6% for workflows (V = .38 [.31,.47]), with more MCP
subprocesses, human pauses, queue workers, and long-term stores, while packaging, probes,
privileges, and observability show V ≤ .11 and no significance after correction.

The safety evidence is the strongest call to action: of 111 model-code executors, only 27 use
sandboxed services and 6 an external API; 78 run subprocess or in-process unisolated, of which
75.6% run as root and most without resource limits. Overall, 32.3% ship unisolated model code
or MCP subprocesses in the agent container, 71.3% as root, 80.4% without limits.

## Genuinely new vs. repackaged

Genuinely new is the four-way architecture lens itself: claimed README architecture vs. outer
graph frame vs. execution closure vs. deployment mapping. Prior surveys taxonomize by roles or
components; this study operationalizes Anthropic's control criterion (Figure 1: thresholded
score vs. model-named next step) and applies it twice per system, exposing that 62 of 93
multi-agent systems (66.7%) are not multi-agent at the frame.

Also new at this scale is the closure-divergence mechanism catalog: deep-agent subagents (24),
in-node built agents (18), compiled graphs added as nodes (12), invoked graphs (10), agents
behind ordinary tools (7) — 69.4% via prebuilt constructors, 65.9% running only when
model-selected. That explains why fixed-input tests and frame-only tracers miss them.

The topology result reframes the field's vocabulary: control shape predicts conversational and
human-pause behavior better than agent count (V = .38 vs .28; .35 vs .26, all Holm p ≤ .002),
and hierarchies concentrate capability (64% model code, 43% human pause). "Pipeline, loop,
hub, hierarchy" is a better descriptor than a headcount.

Repackaged, by design, are the corpus facts: Compose dominance (68.6%), own FastAPI over
LangGraph Server (72.0% vs. 5.6%), Python slim images, MCP at 42.0% vs. A2A at 3.6%, and at
most 9.7% calling an externally deployed agent. These confirm the modules-in-one-app vision
over the independent-services vision rather than discovering it.

## Weaknesses and blind spots

The construct is definition-dependent by admission: role- or call-counting definitions would
reclassify much of the 40.7% "overstatement" as correct. The mapping of agentic-unspecified
claims to one agent and of any singular-noun "agent" to a single-agent claim risks inflating
overstatement for casual README language rather than deliberate multiplicity claims.

Reliability is strong for class (κ = .85 pilot, .74 main overlap; frame-vs-closure κ = .94)
but weakest exactly where it matters for coordination claims: topology κ = .68, with known
coordinator-vs-dispatcher ambiguity, plus single-annotator coding outside pilot and 10%
overlap, possible shared LLM-consultation bias, and a 43%-accurate static extractor (κ = .24)
behind the 91 deployment facts.

Bounds cut both ways: unisolated execution is a lower bound (static analysis misses runtime
behavior) while remote-agent use is an upper bound, so the safety picture may be worse and
the distribution picture slightly better than reported. Cohort trends use creation date, not
pin date; repository copies are unhandled; and the corpus — public Python LangGraph, ≥6 stars,
with deployment artifacts, median age 2.7 months — captures shipped configuration, not
observed production, and need not generalize to private, unpopular, or non-LangGraph stacks.

Notably absent: any performance, cost, reliability, or failure-rate comparison across classes,
so the paper tells you what ships and what risks it carries, not whether multi-agent pays.

## Applicability

The results transfer directly wherever LLM systems are mined, benchmarked, traced, or shipped.
Keyword-sampled "multi-agent" populations are ~half workflows and single agents; frame-only
recovery, coverage, and visualization inherit a two-thirds miss rate on fixed-roster systems;
and one-container packaging means restart, scale, and privilege boundaries do not follow
agent boundaries. The control-shape finding gives a cheaper stratification key than full
re-annotation: pipeline vs. loop vs. hub vs. hierarchy.

**Relevance to my work**
- AI/ML engineering: stratify benchmarks, ablations, and failure analyses by measured class
and control shape, never README keywords; gate any "multi-agent vs. single-agent" claim on a
code-level audit using the Figure 1 decision rule (who selects the next action?).
- Agentic systems: build closure-aware tracing, coverage (agents a model can reach), and eval
harnesses with model-selected and input-dependent paths, since 83.5% of hidden agents do not
run on every invocation; prefer hierarchical/supervisor decomposition deliberately, knowing
it concentrates code-execution and human-in-the-loop burden.
- Elisity data platform: treat agents as modules in one image with function-split services
(API/worker/scheduler), not per-agent containers, until independent scaling or blast-radius
demands it; default every code-executing or MCP-subprocess agent to sandboxed execution,
non-root user, resource limits, no Docker-socket or broad host mounts, plus provenance and
store-backed memory policies, since capability — not packaging — is where agent count bites.

## What this changes

For research, it invalidates unvalidated README sampling and frame-only tooling as neutral
defaults: both need a methods paragraph justifying class assignment and closure coverage, and
datasets should report Wilson intervals, Holm-corrected associations, and robustness variants
as this one does. For engineering, it moves the review checklist from "how many agents?" to
"where does control live, what is reachable at runtime, and what shares a container, user,
and limits with model-generated code?" For platforms, it sides decisively with module-style
runtimes (shared image, central API, whole-app scaling) while demanding per-agent logical
isolation, reachable-agent observability, and secure-by-default code-execution templates.

Concretely: add a claim-vs-code CI check on every agentic repo, a closure-coverage gate for
evals, and a deployment linter that fails unisolated code execution as root without limits.

## Verdict

A careful, well-calibrated corrective with honest threats and a replication package (Zenodo)
behind it. Its numbers should reset priors on prevalence, description accuracy, packaging,
and operational risk — even though its definition choice sets the size of the headline gap
and its scope stops at shipped LangGraph configuration. Use its codebook and audit pattern as
standard practice for any serious agentic work going forward.
**adopt**
