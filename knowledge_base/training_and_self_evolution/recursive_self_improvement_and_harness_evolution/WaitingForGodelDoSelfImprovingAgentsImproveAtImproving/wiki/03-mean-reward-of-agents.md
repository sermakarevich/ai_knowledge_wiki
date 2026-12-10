[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Mean Reward of the Agents
**In one sentence:** All tested editors raise held-out validation task reward over their initial agent, with stronger models starting and ending higher, but evolved editors show only limited, inconsistent gains in editing ability over the initial editor on shared targets while mostly using fewer tokens per edit.
## Key points
- The evolved editor's mean advantage over the initial editor is averaged across m = 3 shared targets, each edited in 3 independent attempts, as e-bar(T; Ak, A0).
- Validation reporting uses mean validation reward only: editors see full train trajectories and per-task rewards but only each generation's mean reward on validation, which is also used for parent selection.
- On the normalised aggregate, Kimi-K3.1-Pro starts and ends above Kimi-K3, which starts and ends above GLM-5.3-Flash; with GLM-5.3-Flash fixed as task agent, Opus 5.5 finishes highest, then Sonnet 5.5, then GLM-5.3-Flash.
- Estimated editor advantages e-bar(T; Ak, A0) are positive in most configurations but vary by model and benchmark and are not uniformly distinguishable from zero, with both editors tending to improve low-reward targets and sometimes degrading already-strong targets.
- Evolved editors mostly generate fewer tokens per edit than the initial editor (completion plus reasoning tokens, excluding prompt tokens), suggesting harness evolution reduces token use without consistently increasing reward gains.
- Adding the sentence "The path to previously generated agents and their evaluation results is {eval_path}." to the Hyperagents starting prompt substantially narrows the full-method vs fixed-editor gap, and a longer prompt that also states the self-improvement objective closes the remaining gap in median scores.
---
## Mean editor advantage definition
**Covers:** Section 3.4 mean-reward definition (top of chunk) and multi-target editor swap

The chunk defines the quantity as the mean reward of the agents produced across 3 independent edits of target B by editor A, computing the evolved editor's mean advantage over the initial editor across the m shared targets, e-bar(T; Ak, A0).

In Section 4.3 the procedure is specified: from each run the evolved agent Ak with the highest mean descendant reward is compared with the initial editor A0, both editing the same m = 3 targets from the run's archive, with each editor making three independent attempts to edit each target, and e-bar(T; Ak, A0) is the evolved editor's advantage over the initial editor in post-edit reward, averaged across the shared targets.

## 4.1 Experimental setup
**Covers:** Section 4.1 (benchmarks, train/validation access, editor/task-agent roles)

Benchmarks are Polyglot (Aider, 2024), Terminal-Bench 2.0 (Merrill et al., 2026) and ARC-AGI-3 (ARC Prize Foundation, 2025), specifically the ARC-Interactive community corpus (ARC Interactive, 2026), each split into train and validation sets (Section A.7).

> "Editors have access to the full trajectories and per-task rewards of the train set. For validation set, editors can only access each generation's mean reward, not per-task results or trajectories. We use this mean validation reward for parent selection and report it throughout."

Five models serve as editors: open-weight KimiK3 (Kimi Team et al., 2026), Kimi-K3.1-Pro (Kimi Team, 2026) and GLM-5.3-Flash (Z.ai, 2026; GLM-5-Team et al., 2026), and Claude Sonnet 5.5 (Anthropic, 2026d) and Claude Opus 5.5 (Anthropic, 2026b).

Each agent's repository implements two roles: a meta agent that edits agent repositories, and a task agent that solves benchmark tasks. Each open-weight model plays both roles in its own runs. Claude Sonnet 5.5 and Opus 5.5 act only as the meta agent, while GLM-5.3-Flash backs the task agent for every agent Claude produces, which the chunk states makes Claude runs comparable with the GLM-5.3-Flash run.

## 4.2 All models improve, stronger ones stay ahead and find better edits
**Covers:** Section 4.2 agent generation and Figure 3

Agent generation iteratively modifies harnesses to improve both task performance and editing ability; generated agent trees are shown in Figure B.2 in Section B.2, and this chunk examines the resulting gains in task performance.

> "We find that all models are capable of producing agents with higher held-out validation reward compared to their initial agent A0 (Figure 3)."

When the same model serves as both meta and task agent, models ranked as more capable by external evaluations achieve higher initial and final rewards: on the normalised aggregate, Kimi-K3.1-Pro starts and ends above Kimi-K3, which starts and ends above GLM-5.3-Flash. With GLM-5.3-Flash fixed as the task agent and only the editor differing, Opus 5.5 achieves the highest final reward, followed by Sonnet 5.5 and then GLM-5.3-Flash, so among these three editors stronger models produce larger improvements when paired with the same task-solving model.

Figure 3 is captioned "All models improve task performance, with stronger models achieving higher scores and producing better edits," where each curve shows the best-so-far validation reward up to each generation, including agents produced when measuring editor advantage (Section 3.3); the Aggregate panel averages rewards across the three benchmarks after rescaling each benchmark to [0, 1] using the minimum and maximum rewards observed across all agents and models, and generation counts are divided by each benchmark's generation limit: 20 for Polyglot and ARC-AGI-3, and 10 for Terminal-Bench.

![Figure 3: best-so-far validation reward curves](images/source-p6-1.png)

The chunk relates this to prior work:

> "Prior work on harness optimisation similarly finds that more capable versions of the same model family achieve larger gains when improving an agent's harness (Ursekar et al., 2026). In our setting, the editor is itself an agent whose harness changes with every self-edit, so we extend this comparison from improving a fixed target to self-modification, where the editor and the target change together."

## Multi-target editor-swap display (Figure 4)
**Covers:** Section 4.2–4.3 transition and Figure 4 caption

Figure 4 is captioned "Evolved editors show limited gains in editing ability over the initial editors," comparing the initial editor A0 (blue) with an evolved editor Ak (purple): left of each dashed line, bars show the effects of edits by A0 and Ak on individual targets, each bar extending from the target's original mean reward (orange, the no-edit control) to its mean reward after editing, so upward bars indicate improvements and downward bars indicate regressions; right of each dashed line, the solid purple bar shows e-bar(T; Ak, A0) (Section 3.4), the difference in post-edit reward between Ak and A0 averaged across targets, with positive values favouring the evolved editor. All rewards are measured on validation tasks, and error bars show ± 1 standard error of the corresponding means or mean differences.

![Figure 4: multi-target editor swap, initial vs evolved editor](images/source-p6-2.png)

![Figure 4 panels: post-edit reward effects per target](images/source-p6-3.png)

![Figure 4 panels: mean difference bars across configurations](images/source-p6-4.png)

## 4.3 Evolved editors do not consistently produce better edits, but mostly use fewer tokens
**Covers:** Section 4.3 editor-ability test, token-use result (Figures 4–5), and qualitative repository changes

The chunk states the mean difference bars in Figure 4 show limited gains in editing ability: estimated editor advantages are positive in most configurations, but vary across models and benchmarks and are not uniformly distinguishable from zero, and both editors tend to improve lower-reward targets but can degrade the reward of already strong targets.

> "Thus, although agent generation explicitly incentivises improvements in both task performance and editing ability, the gains in task performance are accompanied by only limited improvements in editing ability across shared targets."

Qualitative inspection of evolved repositories reveals changes to the editing workflow itself, including machinery for analysing evaluation logs, maintaining editing guidelines, reconstructing repository lineage, identifying regressions across generations, validating code patches, spawning separate reviewers and context management; examples of code modifications are in Appendix D. Despite these changes, the evolved editors do not consistently produce better edits compared to initial editors.

They do, however, mostly generate fewer tokens per edit (Figure 5):

> "suggesting that harness evolution can reduce token use without consistently increasing the reward gains achieved by an edit."

Figure 5 is captioned "Evolved editors often generate fewer tokens per edit than the initial editor," where each subplot compares the initial editor A0 with the evolved editor Ak, named in purple, on the same targets as Figure 4; left of each dashed line, faded bars show the mean number of generated tokens per edit for each target, the solid bars on the right average these target means, error bars show ± 1 standard error, and token counts sum completion tokens across all model calls made during an edit, including reasoning tokens, and exclude prompt tokens.

![Figure 5: mean generated tokens per edit, initial vs evolved editor](images/source-p7-1.png)

The chunk offers two possible explanations: the evolved machinery may streamline operations that the initial editor can already discover and perform using its existing tools, reducing the work needed to analyse a repository and implement a change without improving the choice of intervention; and evolved editors may benefit from lessons encoded in their harnesses from earlier evaluations, though this experience offers less additional value when targets already include evaluation history and reusable editing tools such as log analysers that both editors can inspect and use. Evaluation on the validation set further limits the benefit of training-task-specific hints or memorised solutions, so accumulated experience must transfer beyond those tasks to improve measured edit quality.

## 4.4 Revisiting the Hyperagents ablation
**Covers:** Section 4.4 Hyperagents comparison and Figure 6

The chunk contrasts its limited-gains finding with the large benefit of editor evolution via harness modifications reported by Hyperagents (Zhang et al., 2026c), whose full method substantially outperforms an ablation that keeps the editor fixed at its initial implementation (DGM-H w/o self-improve), a gap interpreted as evidence of improved self-improvement ability (Zhang et al., 2026c, Section 5.1).

To investigate, the authors rerun the ablation on paper review and robotics reward design, with the same base models, varying only the starting editor prompt (Section A.8). With the original prompt, they reproduce a large gap in favour of full Hyperagents (Figure 6a). However, adding the following sentence to the prompt:

> "The path to previously generated agents and their evaluation results is {eval_path}."

substantially narrows the gap in median performance (Figure 6b). With a longer prompt that also explicitly states the self-improvement objective, the two methods reach similar median scores (Figure 6c; prompt in Section A.8).

> "These results show that the ablation gap is sensitive to the information made explicit in the starting prompt. They suggest that directing the initial editor to existing evaluation history recovers much of the benefit attributed to improvements in the self-modification process, while a prompt that also makes the objective explicit closes the remaining gap."

Figure 6 is captioned "The benefit of editor evolution depends strongly on the starting prompt," comparing Hyperagents (Zhang et al., 2026c) with the fixed-editor ablation under starting editor prompt (a) the original Hyperagents prompt, (b) the original with added location of evaluation logs, or (c) a prompt that also explicitly states the self-improvement objective; lines show the median best-so-far joint score across five runs, shading indicates 95% bootstrap confidence intervals for the median, the joint score averages paper-review validation accuracy and robotics walking fitness following Figure 2 of Zhang et al., and Figure B.1 shows results for each benchmark separately.

![Figure 6 panel](images/source-p7-2.png)

![Figure 6 panel](images/source-p7-3.png)

![Figure 6 panel](images/source-p7-4.png)

![Figure 6 panel](images/source-p7-5.png)

## Related-work fragment in this chunk
**Covers:** Section 5 opening (foundations of self-improvement) as present in the chunk

The chunk's Section 5 begins with Schmidhuber (1987) on collapsing multiple levels of meta-learning into a self-referential system of symbolic genetic algorithms; self-referential weight matrices (Schmidhuber, 1993) as a neural instantiation where a network may self-modify any of its own weights; the note that this self-modification capability alone is insufficient to enable recursive self-improvement without premature collapse; the Gödel machine (Schmidhuber, 2003) producing proofs of rewrites that increase its expected utility; alternatively the success story algorithm (Schmidhuber et al., 1997) empirically undoing self-modifications not shown to accelerate reward; and fitness monotonic execution (Kirsch & Schmidhuber, 2022) on self-modification generating an ever-growing tree of solutions with compute assigned by empirical reward. No mean-reward results are stated in this fragment.
