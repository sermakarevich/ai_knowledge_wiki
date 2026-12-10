> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Waiting for Gödel: Do Self-Improving Agents Improve at Improving? — Intermediate

## The problem

Frontier laboratories report that models already play a substantial role in developing the next generation of AI systems.
Safety frameworks therefore need to measure how much better systems become at autonomously advancing that development.
Existing benchmarks measure capabilities relevant to the loop, such as machine-learning engineering and autonomous research ability.
But they test whether an agent can improve a model or method, not whether a system left to modify itself becomes a better improver.
A self-improving system here means an agent modifies itself and the modified agent carries out the next modification.
Weights stay fixed in these runs, so every change is a harness change to prompts, tools, control flow, and context management.
Current practice evaluates such loops by whether reward rises on a pre-specified task distribution.
The paper argues that rising reward shows the agent became better at benchmark tasks, not necessarily a better improver.
That distinction matters because a loop that already produces better improvers could show flat rewards while the mechanism is in place.
The core difficulty is that each self-edit changes both the editor that makes the next edit and the target it will edit.
Successive gains therefore mix changes in improving ability with changes in the target's opportunities for improvement.
Along a lineage of rising reward, shrinking headroom can make gains decelerate even when every successor is a better improver than its predecessor.
Conversely, later targets can offer more accessible improvements, so gains can accelerate even when later editors are no more effective on the same target.
Reward scaling confounds the picture further, because a monotone transformation preserves which agent is better while changing whether gains accelerate.
A concave transformation that compresses high-reward gains, for example, can turn apparent acceleration into deceleration without changing any ranking.
Composite capability indices mitigate single-benchmark saturation by fitting a shared scale, yet they remain measures of benchmark performance.
Such an index can rise rapidly on coding and verifiable problems while the bottleneck ability, such as choosing research directions, stalls.
It can also stay flat while improvers genuinely improve, if successors become harder to improve or frontier benchmarks saturate.
The proposed remedy is therefore to hold the target fixed and compare editors directly under matched budgets.
Repeating that comparison across targets that span low through high reward levels separates editor differences from target opportunity.
Any advantage that persists across changing targets is then a candidate mechanism for continued self-improvement.

## Main ideas

This section states each central idea once, with its name in bold, before the mechanism and results are unpacked below.
The emphasis throughout is on the improving process itself rather than on benchmark trajectories alone.

1. **Mechanism-versus-trajectory framing:** recursive improvement is defined as feedback in which a more capable system is also a better improver.
  Capability score plays the role of the growing quantity whose acceleration would be the trajectory signature.
  Successive self-edit gains are then shown to be neither necessary nor sufficient evidence for that feedback.
  Headroom, target opportunity, and reward rescaling can each move second differences without any change in editing ability.
  Detection must therefore target the mechanism directly rather than the curve.
  A single self-edit that yields an agent which is also a better agent-editor counts as local improvement in improving ability.
2. **Editor advantage on a fixed target:** an agent is model weights paired with a harness repository implementing a task-solving role and a meta-editing role.
  Benchmark reward is mean reward on validation tasks, edit gain is the target's reward change after editing.
  Editor advantage is the difference in gains two editors achieve on the same target, equivalently the difference in post-edit rewards.
  Both editors receive the same target code, the same editing budget, and the same evaluation history.
  Because editing and evaluation are stochastic, each comparison measures realized advantage rather than a definitive ranking.
  Positive advantage, compared with zero advantage, means the first editor produced the higher-scoring agent from the same start.
3. **Dual-objective agent generation with paired editor measurement:** expansion starts from an initial agent and repeats selection, self-edit, measurement, and archiving.
  Parent sampling favours high editor advantage more strongly than high task reward, with a penalty for parents that already have many children.
  The parent self-edits into a child with access to logs of all prior generations, and the child is evaluated for task reward.
  The child then edits a fresh copy of the same parent under the same history and budget used for the parent's self-edit.
  That paired edit yields the child's advantage over its parent on that parent, compared head-to-head on the identical target.
  Task reward favours useful task-solving changes while editor advantage favours children that improve their parent more effectively than the parent improves itself.
4. **Multi-target editor swap for robust comparison:** a single parental comparison is noisy, so one evolved candidate is tested across shared targets.
  The evolved candidate is the agent with the highest mean descendant reward among agents with at least two descendants, compared with the rest of the archive.
  Shared targets are chosen with rewards spaced across the archive's range, from low-reward through mid-reward to high-reward targets.
  Each editor makes repeated independent edits of each target from fresh copies under the same budget and target-dependent history.
  Holding each target fixed in each column separates editor differences from target differences.
  Consistently higher post-edit reward for the evolved editor across columns, compared with the initial editor in the same columns, would signal a robustly better improver.
5. **Starting-harness relativity and prompt-sensitivity audit:** editor advantage is relative to whatever the starting harness already provides.
  The initial harness determines which editing capabilities are available and which remain to be acquired through self-edits.
  A rerun of the Hyperagents comparison makes this concrete by varying only the starting meta-agent prompt from terse through informative to explicit.
  Directing a fixed initial editor to existing evaluation history recovers much of the benefit previously attributed to editor evolution.
  Evolved harnesses are then read in the same light, as largely codifying routines a capable initial agent can already discover.
  Streamlined execution can reduce tokens per edit without improving the choice of intervention, and extra structure can even backfire by narrowing search.

## How it works

An agent pairs fixed model weights with an editable harness repository, so self-modification changes code rather than weights.
The repository implements a task agent that solves benchmark tasks and a meta agent that edits repositories.
When acting as editor, the meta agent runs from a copy of its own repository and edits a separate copy of the target repository.
It can inspect both repositories, but only changes to the target copy are retained for evaluation.
Editable code includes the task and meta loops and their shared harness, including prompts, tools, context handling, and test-time compute use.
Trusted code stays protected, including the controller and parent selection, the orchestrator and archive, evaluators and splits, launchers, patch helpers, and the model-client backend.
The protection exists because without it an agent could raise reward by changing grading or limits rather than by improving.
Editors never see per-task validation trajectories, only full train trajectories plus each generation's mean validation reward.
That restriction prevents copying solved validation tasks while still allowing selection on held-out means.
Each edit runs under a fixed wall-clock budget with no separate token budget, and histories are filtered and capped identically for paired editors.
Generation begins from the initial agent and iterates over an archive in which every later agent is stored as a patch stack against the initial snapshot.
At each expansion step a parent is sampled with stronger weight on editor advantage than on task reward, and with a cubic penalty that discourages repeatedly picking parents that already have many children compared with underexplored parents.
Concretely the parent-selection weight on editor advantage is four, compared with a weight of two on task reward, with additional exploration pressure against repeatedly picking parents that already have many children.
The selected parent self-edits into a child, the child is scored on validation, and the child then edits a fresh copy of its parent.
The resulting paired difference, child-improves-parent compared with parent-improves-itself on the same parent, is archived as that child's editor advantage.
For final evaluation the evolved candidate with the strongest descendant record is compared with the initial editor on shared targets drawn from low through high archive reward.
Each editor edits each shared target repeatedly from fresh copies, with target-dependent history that includes the target but excludes later generations.
Mean advantage is then averaged across targets, so a positive mean favours the evolved editor compared with the initial editor on the same set.

## Evidence

All tested configurations raise held-out validation reward above their own initial agent, compared head-to-head with that same initial agent.
When the same open-weight model serves as both meta and task agent, stronger models start and end higher on the normalized aggregate.
Kimi-K3.1-Pro starts and ends above Kimi-K3, which in turn starts and ends above GLM-5.3-Flash on that aggregate, compared across the open models.
With GLM-5.3-Flash fixed as the task solver so only the editor differs, Opus 5.5 finishes highest, followed by Sonnet 5.5 and then GLM-5.3-Flash as editor.
That ordering shows stronger models produce larger improvements than weaker editors when paired with the same task-solving model.
Despite generation explicitly rewarding both task performance and editing ability, the multi-target swap shows only limited gains in editing ability.
Estimated mean advantages are positive in most model-versus-benchmark configurations, compared with zero, but vary by model and benchmark and are not uniformly distinguishable from zero.
Both the initial and the evolved editors tend to improve lower-reward targets while sometimes degrading already strong targets, compared target-by-target within each panel.
In other words, post-edit reward depends strongly on where the target starts, not only on which editor edits it.
Qualitative inspection finds real workflow machinery in evolved harnesses, including log analysis, editing guidelines, lineage reconstruction, regression checks, patch validation, reviewer spawning, and context management.
Those changes do not translate into consistently better edits compared with the initial editor on the same targets.
Two explanations are offered: evolved code streamlines operations the initial editor can already perform, and lessons from earlier evaluations add less value when targets already include history and reusable tools.
The consistent efficiency effect is that evolved editors mostly generate fewer tokens per edit than the initial editor on the same targets.
Token counts here sum completion plus reasoning tokens across all model calls during an edit, excluding prompt tokens, compared identically for both editors.
Savings without higher gains could still accelerate progress by enabling more attempts within a fixed budget, if savings translate into faster or cheaper iterations.
Scale of code change itself differs markedly across editors over the same span: over twenty Polyglot generations, Kimi-K3 changes approximately three thousand lines, compared with approximately one hundred fifteen thousand lines changed by Opus 5.5 over the same twenty-generation span.
Benchmark scope behind these comparisons is Polyglot with one hundred twelve train tasks versus one hundred twelve validation tasks out of two hundred twenty-four total, Terminal-Bench with forty-four train versus forty-five validation out of eighty-nine total, and ARC-AGI-3 with one hundred twenty-six train versus one hundred twenty-six validation out of two hundred fifty-two total.
Generation budgets match that scope, with a twenty-generation limit for Polyglot and ARC-AGI-3, compared with a ten-generation limit for Terminal-Bench.
The Hyperagents rerun reinforces the starting-point reading on two further tasks, paper-review validation accuracy and robotics walking fitness.
Under the original terse prompt, the full method outperforms the fixed-editor ablation by a large gap, compared head-to-head on the same joint score.
Adding one sentence that states where evaluation logs live substantially narrows that full-versus-ablation gap in median performance.
Using a longer prompt that also states the self-improvement objective explicitly brings the two methods to similar medians, compared again on the same joint score that averages paper-review accuracy and walking fitness.

## How to apply it

Treat benchmark gains as task improvement until a fixed-target editor comparison shows otherwise.
When you run a self-modification loop, freeze representative targets across low through high reward and have the initial and evolved editors edit the same targets under matched budgets and histories.
Select explicitly for editor advantage alongside task reward, because selecting on task reward alone can raise scores while leaving editing ability flat or degraded.
Compare post-edit rewards editor-versus-editor per target, then average across targets, rather than reading acceleration along a single lineage.
Expect harness evolution to streamline execution first: log analysers, patch validators, regression checks, and reviewer scaffolds that cut tokens per edit compared with the initial editor.
Before crediting the harness, strengthen the baseline prompt so the initial editor is directed to existing logs and told the objective, since an under-informed baseline inflates apparent evolution gains.
Keep weights, evaluators, and orchestration protected and sandboxed, and remember the limited-advantage result holds only under those harness-only restrictions.
It should be read neither as proof that broader self-improvement is safe nor as proof that it is impossible.
To probe further, broaden affordances deliberately toward bottleneck capabilities, curricula at the edge of competence, model-directed training, and weight-level edits, and track whether local editor advantages accumulate into sustained feedback.
