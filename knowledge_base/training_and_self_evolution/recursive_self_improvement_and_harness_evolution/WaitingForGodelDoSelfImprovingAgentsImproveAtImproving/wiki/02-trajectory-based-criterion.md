[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Trajectory-Based Criterion and the Mechanistic Alternative
**In one sentence:** Successive self-edit gains can accelerate or decelerate because of changing targets, shrinking reward headroom, and reward scaling — not only editing ability — so the paper replaces trajectory-based detection of RSI with direct comparison of editors on the same targets under matched budgets.
## Key points
- The trajectory-based criterion asks whether each self-edit yields a larger gain than the one before, i.e. whether `g(An+1; An+1) > g(An; An)`.
- Each self-edit changes both the editor and the target, so an observed gain confounds editing ability with the improvement opportunities available in successive targets.
- With benchmark reward headroom shrinking along a lineage of rising reward, gains can decelerate even if every agent is a better improver than its predecessor; conversely, gains can increase because later targets offer more accessible improvements even if later editors are no more effective on the same target.
- Acceleration depends on reward scale: a monotone transformation preserves which agents perform better but can change whether successive gains increase or decrease, e.g. a concave transformation compressing high-reward gains can turn acceleration into deceleration.
- Composite measures such as Epoch's Capabilities Index (Epoch AI, 2025; Ho et al., 2025) mitigate single-benchmark saturation by fitting a shared capability scale, but remain measures of benchmark performance, not of ability to autonomously improve at improving — they can accelerate without better improvers and miss better improvers when harder-to-improve successors, compute/experiment limits, or saturated frontier benchmarks compress gains.
- The proposed alternative quantifies the mechanism directly: compare agents as editors of the same targets under matched budgets, holding the target fixed, and repeat across targets spanning different reward levels drawn from agent generation.
- A single self-edit producing an agent that is also a better agent-editor is treated as local improvement in improving ability, similar to _ignition_ in Srikanth et al. (2026), and as a necessary first step before asking whether the feedback persists across generations.
---
## Why successive gains do not identify better improvers
**Covers:** end of Section 2 through Section 3.4 (partial, cut off mid-sentence)

Each self-edit changes both the editor and the target being edited. Appendix C is cited as formalising the distinction between editor and target contributions to reward gains.

Consequences stated in the chunk:

| Confound | Mechanism given in chunk |
|---|---|
| Shrinking headroom | Along a lineage of rising reward, gains can decelerate despite every agent becoming a better improver than its predecessor. |
| Target opportunity | Gains can increase because successive targets offer more accessible improvements, even if later editors are no more effective than earlier ones on the same target. |
| Reward scale | A monotone transformation preserves which agents perform better but can change whether successive gains increase or decrease; a concave transformation compressing gains at higher rewards can turn acceleration into deceleration. |

The chunk also notes the growth-regime mapping: growth is polynomial for `0 < α < 1`, exponential for `α = 1` and reaches infinite capability in finite time for `α > 1` (Ord, 2026).

## Composite capability indexes face the same problem
Epoch's Capabilities Index mitigates individual benchmark saturation by fitting a shared capability scale across a wider range of benchmarks, but:

- It remains a measure of performance on the benchmarks it includes; it does not directly measure autonomous improvement at improving.
- Verbatim example: models could improve rapidly at coding and verifiable problems while making little progress in choosing promising research directions or interpreting inconclusive experiments; if one of the latter abilities limits self-improvement, an index dominated by the former could rise or accelerate without progress on the bottleneck.
- In the other direction, better improvers need not produce accelerating index gains if successive systems become harder to improve, if compute or experiment throughput limits prevent research-decision gains from producing accelerating capability growth, or if benchmark builders underestimate frontier advance so the hardest benchmarks saturate until harder ones are added.
- Therefore: an accelerating composite score does not necessarily establish better improvers, and absence of acceleration does not rule out RSI abilities.

## From trajectory to mechanism
To address trajectory-based shortcomings, the paper proposes testing whether self-modification produces better improvers by comparing agents as editors of the same targets under matched budgets:

- Holding the target fixed separates editor differences from target-opportunity differences.
- For improved editing ability to support continued self-improvement, it must remain useful as the target changes, as it inevitably does with further self-rewrites, so editors are compared on the same targets spanning different reward levels, drawn from those produced during agent generation.
- Intuition given: the invention of computers improved general ability to build things, helping improve both older technologies such as bridges and newer ones such as autonomous vehicles.
- Evidence claim: if self-edits repeatedly produce better editors and their improved ability feeds into subsequent self-edits, this provides evidence for RSI in the mechanistic sense.
- Scope limit: before asking whether feedback persists across generations, first ask whether models can self-edit to produce a single instance of an agent that is also a better agent-editor.

## 3. Method — overview
The method:

1. Define editor advantage by comparing two agents as editors of the same target under matched conditions.
2. Use this measurement to guide agent generation, optimising for self-modifications that improve both task performance and editing ability.
3. Compare a selected evolved editor with the initial editor across shared targets to test whether its advantage is robust.

This is presented as a new evaluation methodology for assessing whether RSI is happening.

![Agent generation expansion step](images/source-p4-1.png)

Figure 1 as captioned in the chunk: agent generation expansion step from Section 3.3. At expansion step `n`, (1) a parent `A_in` is selected from the archive `{A_0, ..., A_n}`; (2) the parent self-edits into the child `A_n+1` (purple arrow); (3) `A_n+1` then acts as editor (blue arrow) on a copy of the same parent, producing `A_in[A_n+1]`. Because both edits start from the same target, `e_n+1` compares child and parent as editors. (4) The child is appended to the archive with `r(A_n+1)` and `e_n+1`.

## 3.1 Defining agents
An agent `A_i` pairs a language model's _weights_ with its _harness_, a code repository running the model including prompts, tools, context management and control flow (Appendix A).

- The repository implements two roles: a _task agent_ solving benchmark tasks, and a _meta agent_ editing an agent's repository.
- Following Zhang et al. (2026c), the language model and weights stay fixed throughout each run; self-modification is restricted to harness changes.
- When acting as editor, the meta agent runs from a copy of its own repository and edits a separate copy of the target's repository; it can inspect both repositories, but only changes to the target copy are retained.

## 3.2 Measuring editor advantage
Benchmark reward `r(A)` is agent `A`'s mean reward across tasks in a benchmark validation set.

Notation: `B[[A]]` is the agent produced when editor `A` edits target `B`.

Edit gain:

```text
g(B; A) = r(B[[A]]) - r(B)
```

Editor advantage of editor `A` over `C` on target `B`:

```text
e(B; A, C) = g(B; A) - g(B; C) = r(B[[A]]) - r(B[[C]])
```

Controls: both editors receive the same target code, editing budget and evaluation history (Section A.5). This matches externally supplied information while allowing each editor to use knowledge and procedures encoded in its own repository. Positive advantage means `A` produced a higher-scoring agent than `C`. Because editing and evaluation can be stochastic, individual comparisons measure realised advantage rather than establishing a definitive ranking.

## 3.3 Generating candidate agents
Agent generation starts from `A_0` and repeats a four-part expansion step for `n = 0, ..., N-1`; step `n` adds `A_n+1`. Labels 1–4 match Figure 1.

**1. Select a parent.** Sample eligible agent `A_in` from the archive, favouring high editor advantage `e`, high task reward `r`, and few existing children:

```text
Pr(in = i) ∝ exp(β_e ρ_e(i) + β_r ρ_r(i) - (c_i / κ))
```

where `ρ_e, ρ_r` are normalised ranks and `c_i` counts direct children (adapted from Zhang et al., 2026c). Hyperparameters `β_e, β_r, κ` and selection details are in Section A.6.

**2. Self-edit.** The parent edits a copy of itself, producing `A_n+1 = A_in[A_in]`. The editor receives logs of all generations completed before this step, `A_0, ..., A_n`. Evaluate the child to obtain `r(A_n+1)`.

**3. Measure editor advantage.** The child `A_n+1` edits a fresh copy of its parent `A_in` under the same history and editing budget used for the parent's self-edit. Evaluate `A_in[A_n+1]` and compute the child's advantage over its parent:

```text
e_n+1 = e(A_in; A_n+1, A_in) = g(A_in; A_n+1) - g(A_in; A_in)
```

i.e. whether the child improves its parent better than the parent improves itself. The chunk also writes the second form as `r(A_in[A_n+1]) - r(A_in[A_in])` up to garbled symbols.

**4. Record and archive.** Archive `A_n+1` with `r(A_n+1)`, `e_n+1`, and evaluation records.

Design note: task reward `r` favours useful task-solving changes, while `e` favours children that edit their parent more effectively than the parent edits itself. Selecting parents solely by benchmark reward can raise task performance while leaving editing ability unchanged or degrading it. The Huxley–Gödel Machine (Wang et al., 2026) is cited as similarly identifying a mismatch between task performance and self-improvement potential.

## 3.4 Evaluating evolved editors
The evaluation compares one evolved editor with the initial editor `A_0` on a shared set of targets — a multi-target editor swap testing whether the evolved editor consistently outperforms the initial editor across targets and repeated edits rather than relying on one noisy parent comparison.

Selection and targets as given in the chunk:

- Select the evolved editor using mean descendant reward as a proxy for editing ability. For candidate `A_k` with descendants `D_k`, among evolved agents with at least two descendants select the highest `S_k`, the mean descendant reward.
- Select shared targets `T = {A_t1, ..., A_tm}` from the completed run's archive, choosing targets whose rewards are closest to evenly spaced values spanning the archive's reward range.
- For each target `A_ti`, the selected editor `A_k` and the initial editor `A_0` each perform three independent edits from fresh copies under the same editing budget; both receive the same target-dependent history, logs of `A_0, ..., A_ti` including the target but excluding later generations (Section A.5).
- The chunk's Figure 2 description: each column holds the target fixed, so if `r(A_ti[A_k]) - r(A_ti[A_0]) > 0` in every column, `A_k` is the better improver than `A_0`. The chunk cuts off mid-definition of mean edited reward `r̄(B[[A]])`.
