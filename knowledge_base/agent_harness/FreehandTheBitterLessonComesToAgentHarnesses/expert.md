> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Freehand: The Bitter Lesson Comes to Agent Harnesses

## Claims vs. evidence

The headline claim — frontier models score higher at lower cost when the harness decides less — is unusually well supported.
Across all 11 frontier model-benchmark settings Freehand holds both the highest score and the lowest per-task cost, with the fastest average runtime, and the aggregate lead over first-party harnesses (+5.1 pp at 49% lower cost) is significant at p < 0.001 with wins in all 11 settings.

The decomposition of *why* is the strongest part: ablations inside the same Freehand loop show strategy and execution freedom carry the gain, not memory tricks.
Restoring Codex's prompt and toolset lowers accuracy by 3.8 pp on Agents' Last Exam and 2.5 pp on Terminal-Bench 4 while raising cost 68% and 53% with roughly doubled input tokens; removing model-side self-management leaves accuracy statistically unchanged while raising cost 19% and 7%.

The crutch-to-cage crossover is the paper's load-bearing second claim, and it survives the obvious objection that baselines were weak.
The identical DeepSeek Harness that helps its smaller model by 5.1 pp trails Freehand by 6.0 and 4.4 pp on frontier models, and the pooled difference-in-differences reversal is +11.0 pp and highly significant.

Mechanism trajectories make the statistics concrete rather than decorative.
Model-written scripts batch up to 14 GUI actions per call where Codex spends hundreds of single-action calls; grep over converted text avoids re-sending a 78-page PDF every turn; workload-matched waits of up to 24 minutes in one call replace hundreds of polling steps; a ~200-word prompt passes a benign docking task where a 3,000-word first-party prompt refuses in every run.
Leave-one-benchmark-out analysis rules out single-benchmark dominance: dropping any entire benchmark leaves +4.80 to +5.52 pp and 40.0% to 54.2% cost reduction, all p < 0.001.
Even against the adversarially chosen best baseline per setting, Freehand still leads by +2.7 pp at 38.6% lower cost.
Cost savings are broad-based rather than outlier-driven: 38 of 42 comparisons reach unadjusted significance on cost, and rank-based checks confirm lower cost on most individual tasks.

## Genuinely new vs. repackaged

Genuinely new is the simultaneous removal of all three prescription axes — strategy, interfaces, memory — in one general-purpose harness with zero per-model tuning.
Prior rethinks stayed narrow: Python-code tool calls, single-domain MLE and analytics orchestrators, or empirical per-setting selection among existing harnesses, without questioning the presets inside general-purpose harnesses themselves.

Genuinely new is also the capability-conditioned framing with a same-harness control.
Earlier parallel work argued external control remains essential or amplifies open-ended performance, but those studies used weaker or non-thinking models; Freehand shows the sign flips with frontier reasoning models.

Repackaged, or at least unsurprising, is each component in isolation.
Single-bash agents, transcript editing, and cost meters all existed before; mini-swe-agent already exposed only bash yet trails Freehand by 3.5 pp at 35% higher cost, which the paper attributes to its six-step template and fixed 30-second timeout.
The audit itself is valuable synthesis rather than invention: static prefixes from ~15.1K down to ~0.35K tokens, 4–34 tools per harness, and threshold auto-compaction at 80–90% of window were documented, not discovered, behaviors.

## Weaknesses and blind spots

Per-setting statistical power is thin where it matters most.
Only 7 of 11 first-party score comparisons reach unadjusted p < 0.05 and 4 of 11 survive Holm correction; on small N=63–70 benchmarks several headline gaps (e.g. +2.5 pp over Codex on Terminal-Bench 4, +1.0 pp over Claude Code on TB-Science) have confidence intervals crossing zero.

Runtime superiority is real on average but not universal.
Freehand runs longer than Codex on TB-Science GPT-6-astra by 23.5 minutes, where Codex terminates earlier with lower pass rates; the controlled lockstep rerun confirms fastest overall at 6.25 minutes, but several cells show baselines faster, so "faster" means cheaper-per-success, not always fewer wall-clock minutes.

Scope is frontier-reasoning-models only, by the authors' own data.
On three lower-tier models first-party harnesses still win by 5.1–6.7 pp, so any team serving mixed model tiers cannot simply delete scaffolding.

Operational risks of full autonomy are under-examined.
Mutable transcript.json with revert-on-malformed error feedback, model-set timeouts up to 86,400 seconds, and shell-only GUI control via generated scripts all assume a competent, well-behaved model inside isolated containers or VMs; the paper says little about failure modes when the model prunes badly, waits wrongly, or scripts destructively outside benchmark sandboxes.
Context-editing behavior itself is highly horizon-dependent and model-dependent: untouched on 99.8% of short AutomationBench tasks, but 59–64% of TB-Science episodes and 78–92% of OSWorld tasks with ~23–25 edits per task, so savings do not transfer uniformly.
On OSWorld 2.1 Freehand intentionally omits all domain-specific MCP tools and operates through bash alone, which is elegant in a benchmark VM but untested against production desktop-governance, accessibility, and safety constraints.

Cost accounting favors Freehand's design almost by construction.
Unified list-price accounting with normalized net time excluding backoff waits is principled, but Gemini CLI cost records with incomplete logs are lower bounds, and cache-rebuild penalties from transcript editing trade partial rebuilds for permanently lower volume — a tradeoff whose price sensitivity across vendors is not stressed.

## Applicability

The result generalizes best to long-horizon, tool-heavy, context-heavy work on frontier reasoning models: terminal work, science workflows, OS GUI tasks, and document-heavy research assistance.
It generalizes worst to small or non-reasoning models, short deterministic tasks, and locked-down enterprise environments where auditability, least privilege, and deterministic tool use matter more than raw score per dollar.

**Relevance to my work**

- AI/ML engineering: default to minimal outer orchestration for strong models — one shell-like primitive, model-set timeouts, no hard-coded six-step checklists — and verify with same-loop ablations before adding prompts or wrappers, since restored presets cost +53–68% and lose accuracy.
- Agentic systems: treat prompt length and tool count as cost centers to be audited longitudinally, because hidden instruction stacks expand across releases; prefer descriptive prompts stating what is *not* decided over prescriptive workflows, loop checkers, and budget reminders.
- Elisabetta data platform: for document-heavy pipelines, forbid whole-file reader tools that re-send large contexts every turn; convert once and grep selectively, since the PDF case cut tokens from 9.09M to 1.16M at equal accuracy, and add a per-turn meter (turn, context size, tokens, cost, elapsed time) so agents can prune stale outputs at subtask boundaries.
- Platform policy: keep scaffolding as a capability-gated fallback — first-party-style presets for weaker or cheaper models, Freehand-style autonomy for frontier models — rather than one harness for all tiers, given the measured 5–7 pp crossover in each direction.

## What this changes

It shifts the default hypothesis for harness design on frontier models from "add guidance until it works" to "remove guidance until it breaks."
Future work should test minimal control, model-managed memory, and model-set pacing as the starting point, and justify each added rule, tool, or compactor by controlled ablation rather than by intuition.

It reframes competing findings instead of merely contradicting them.
Claims that external control remains a bottleneck stronger models cannot eliminate, and that complex harnesses amplify open-ended tasks, are recast as true-but-tier-specific: true where presets are a crutch, false where they are a cage.

It makes cost a first-class harness metric alongside score.
The consistent pattern — leaner turns, fewer re-sent tokens, workload-matched waits — shows cost reduction comes mostly from strategy and execution freedom, with self-managed memory as a further long-horizon saving, not from cheaper models or shorter timeouts.

## Verdict

Strong evidence for a real, significant, mechanism-explained effect on frontier reasoning models, with honest limits: weak per-setting power on small benchmarks, non-universal runtime wins, no license to strip guardrails outside sandboxes, and an explicit reversal on weaker models.
Worth internalizing as a design principle now and piloting where sandboxing and frontier models coincide, not as a wholesale production migration today.
**trial**
