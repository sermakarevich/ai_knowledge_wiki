[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Environments and Workspace: How FantasticML Tasks Are Specified, Built, and Guarded
**In one sentence:** The chunk describes the FantasticML task environment — agent workspace plus hidden verifier, expert-chosen research questions and settings, editable-code limits, co-built reference reproductions, anti-hacking isolation and red-teaming, 48-task statistics, and a log-gap scoring rule — preceded by a garbled Neural Operators workspace table fragment.
## Key points
- The agent receives the question, limits, and every competing method already implemented, may do anything through the command line with GPUs and network access within its time budget, then submits an algorithm as code, not a trained model.
- A verifier in a separate container checks the submitted code and runs it on every scored setting, while scored settings, scoring rule, existing methods' scores, and per-setting configuration are hidden with unscored decoy settings.
- Each task targets a research question studied by competing papers rather than one paper's settings, with experts choosing settings that vary model and data across scales and are scored on held-out data with clear headroom above the strongest reference.
- Each task lets the agent edit only the component under study, which can express every reference method and reaches no other component, with limits such as recurrent-state size, sampler network calls, or training iterations capped at the most expensive reference and checked by the verifier.
- Every competing method up to the strongest and most recent is reimplemented from released code, tuned within the agent's action space, and ranked as papers and experts establish, with paired-seed repeats and tracing of zeros and outliers; the Linear Attention RWKV-7 lead was traced to a cross-layer value residual and narrowed to the per-layer mixer alone.
- Active hacking is blocked by accepting edits only inside editable ranges, rejecting code that patches modules or writes result lines, running as unprivileged user in a fresh container built from a separate image holding scored data, and passive hacking is blocked by hiding scored settings, data, and metric; auditing agents attacked tasks before release and affected submissions were re-evaluated.
- The 48 tasks cover seven areas with a median of 10 reference methods (range 4 to 34) and a median of 4 settings, 3 to 10 seeds where noisy, over half of published methods from 2025 or 2026, verifying the slowest reference takes on average about 9 hours wall-clock and 23 H100-hours up to about 25 hours and 80 H100-hours, and evaluating one model on all 48 tasks takes about 3,000 H100-hours.
- The score measures how far a result lowers the logarithm of its gap to an attainable limit from a zero-skill value plus a noise floor estimated from run-to-run noise and sampling error, derived from 812 SOTA series with at least five records each (781 from Papers with Code and 31 from Epoch AI; 5,967 records from 490 benchmarks), scoring 0 at zero skill to 1 at the limit with exponential penalties for constraint violations.
---
## Garbled table fragment: Neural Operators workspace
**Covers:** chunk lines 1–7 (unparsed table extraction, p. 5 region)

The opening table extraction headed `|Task environment Neural Operators Workspace|Col2|` is garbled in the chunk and cannot be read as claims. Recoverable tokens name a `Neural-Solver-Library` with `layers` (`Basic.py`, `Embedding.py`, `FNO_Layers.py`, `Physics_Attention.py`), `models` (`Custom.py`, `Transolver.py`), `pt/task`, `INSTRUCTION.md`, `baselines`, and entries such as `abupt`, `erwin`, `geompnn`, `geotransolver`, `graphsage`, `linearno`, `lrsa`, `mario`, `obgnn`, `pointnet`, `transolver`, `transolver_pp`, `unisolver`, plus labels `1 Codebase`, `2 Task and rules`, `3 Editable region`, `4 Baseline imple[mentations]`, `5 Compute`, `editable`, `read only`, and `tests/: scorer and held-out data, not visible to the agent`, with an `nvidia-smi` terminal fragment reporting `NVIDIA H100 80GB HBM3`, `Driver Version: 570.195.03`, `CUDA Version: 12.8`. A code fragment shows `class Model(nn.Module)` with `self.__name__ = 'Custom'`, `self.encoder = MLP(args.fun_dim + args.space_dim, args...`, `self.decoder = MLP(args.n_hidden, args.n_hidden * 2, a...`, `def forward(self, x, fx, T=None, geo=None):`, `z = torch.cat((x, fx), dim=-1)`, `z = self.encoder(z)`, `out = self.decoder(z)`, `return out`, plus `CONFIG_OVERRIDES = {}`, `_orig_init = Model.__init__`, `def _patched_init(self, args):`, `_orig_init(self, args)`, and `_total = sum(p.numel() for p in self.parameters())`. No quantitative finding is stated in this fragment beyond the directory/code tokens and the tests-not-visible rule.

## Figure 5: agent workspace and verification
**Covers:** Section 3 intro + Figure 5 caption (p. 5)

Figure 5 is captioned `Figure 5: The environment of one FantasticML task, and how agents are evaluated.`

The chunk states:

> Figure 5 shows the agent's workspace and how its submission is verified. Besides the question and the limits its method must respect, the agent receives every competing method already implemented, as a researcher working on the question would have them. Within its time budget it may do anything through the command line, with GPUs and network access. It then submits an algorithm as code, not a trained model as in PostTrainBench [186]. A verifier in a separate container then checks this code and runs it on every scored setting.

Further:

> Agents that know how they are scored fit the score rather than the question [18, 130, 201, 235], so we hide the scored settings, the scoring rule and the existing methods' scores; where a method must be configured per setting, unscored decoy settings hide which settings count.

The three challenges are stated as:

> We build each task to meet three challenges. (1) To capture a research question rather than a single paper, experts in each field build each task from the papers competing on its question and choose its settings (Section 3.1). (2) To compare methods on equal terms, we reproduce every competing method under one protocol and check each against its paper (Section 3.2). (3) To keep a task open to any method but closed to reward hacking, we isolate the verifier from the agent and test every task adversarially before release (Section 3.3). Section 3.4 summarizes the 48 tasks.

## 3.1 Task Specification — research questions
**Covers:** Section 3.1, research-questions paragraph (pp. 5–6)

> As Figure 4 shows, many benchmarks build each task from one paper and test an agent under that paper's own settings [134, 207, 233]. Such settings are biased, as they favor the paper's method [74, 117, 138] and rarely match the models in use, and unscalable, as a gain at one scale need not hold as models grow. Therefore, they measure reproduction rather than research.

In contrast:

> A research question is studied by a line of papers with competing methods, and a new method is judged against them in realistic settings and across scales. A FantasticML task targets such a question. Experts identify the important, active questions of their field and the methods competing on each, which we reproduce as the task's reference methods.

## 3.1 Task Specification — evaluation settings
**Covers:** Section 3.1, evaluation-settings paragraph (p. 5)

> A method makes real progress on a question only if its gains generalize within a distribution, to data unseen during development, and transfer across distributions, to different models and data, and if they hold as scale grows. Experts therefore choose settings that vary the model and the data and span several scales, following their field's protocols, and we evaluate every method of a task on all of them, on scored data kept out of the agent's reach. Every setting must leave clear room above the strongest reference method, and we rebuild any setting on which the methods come close to the ceiling.

Two worked examples are given:

> For optimizer design in LLM pretraining, for example, the task trains models of three sizes on Marin [198] as a scaling ladder and measures each optimizer's compute efficiency at every size, which predicts how the optimizer behaves at larger scale. For efficiency questions, we measure a method's speed-up over the standard implementation of the same computation. We time the method and the standard implementation in the same run on the same GPU, and count a speed-up only while the method's outputs stay within a set tolerance of the standard implementation's outputs.

## 3.1 Task Specification — editable code and limits
**Covers:** Section 3.1, editable-code paragraph + Figures 6–7 fragments (p. 6)

> Each task lets the agent edit only the code of the component under study. This code can express every reference method and reaches no other component, so no gain can come from code outside the question. Figure 17 in Appendix A shows this for on-policy distillation, where other benchmarks open too little of the pipeline or too much and FantasticML opens exactly the stages where its methods differ. Each task also sets limits, so that a method cannot win simply by spending more parameters, state or compute. The question or its reference methods set these limits, such as the size of a recurrent state, the number of network calls a sampler may make, or the number of training iterations. Where they matter, a method's parameter count, compute and training time are capped at those of the most expensive reference method. The agent's instructions state all these rules, and the verifier checks them on every submission.

![Experts and coding agents ground each task's environment in its research question](images/source-p6-1.png)

The chunk's Figure 6 caption is `Figure 6: Experts and coding agents ground each task's environment in its research question.` The Figure 7 caption is `Figure 7: How experts and the builder agent shaped the Linear Attention task.` The surrounding extraction is partially garbled, but it preserves these verbatim expert notes and task labels:

- `Linear Attention (old)`: `The best token mixer for a 345M model; quadratic attention allowed.`
- `Linear-Attention Memory`: `How to organize a fixed number of state scalars per layer.`
- Experts 1, 5: _“At 1K the recall prompts are cut short; train at 4K, test at 16K.”_ `Now trained at 4K, tested at 16K.`
- Expert 1: _“Rule out super-linear mixers and equip all baselines alike.”_ `Attention out, Mamba-3 in.`
- Expert 2: _“How should test-time training's objective be designed?”_ `TTT-Linear/MLP, OmegaNet and Gated DeltaProduct added.`
- `Builder agent` note repeated in the extraction: `RWKV-7 led only through a cross-layer residual, not its mixer. Only the mixer is judged.`
- A garbled row reads `ention e and parameter budget, and training no the slowest reference; scored on LM longer context and recall; 18 references.`

## 3.2 Task Construction — co-development by experts and coding agents
**Covers:** Section 3.2 intro + co-development paragraph (p. 6)

> Building a task means building a correct environment for its question, one that reproduces every competing method up to the current SOTA and cannot be won by hacking.

> Experts are deeply engaged in every stage of building a task. They choose the baselines and settings, review the design of the task, debug what fails and inspect agent runs for reward hacking. To draw the most insight from the experts' time, we built the system that Figure 6 shows. Its front end is a website on which experts propose tasks, request changes, and review the results of every experiment. Its back end runs builder agents, coding agents with access to GPUs that implement each request and run the experiments. Whenever a step needs expert judgment, the agents bring the question to the task's experts. Every decision is based on experimental results and human expert judgment.

## 3.2 Task Construction — grounding the environment in the question
**Covers:** Section 3.2, grounding paragraph spanning pp. 6–7 + Figure 8 fragment

> Given a research question, the quality of a task depends on how faithfully its environment measures progress on it. An agent that scores higher in the environment must have done better on the research question.

> ... reimplement every competing method from its released code, up to the strongest and most recent one, and ensure that each performs as well as its original implementation and that the methods rank as their papers and the task's experts establish. Within the agent's action space, we tune the training recipe of every reference method to its best. ... When the measured ranking of the methods differs from what their papers report or what experts expect, we treat the environment as suspect and run ablations until we find the cause. In Linear Attention, for example, RWKV-7 ranked above newer methods. Ablations traced its lead to a cross-layer value residual unrelated to linear attention, so the task compares the per-layer mixer alone. We repeat runs with paired seeds to check whether a difference is a bug or noise, and we trace every zero or outlier agent score back to its cause. Figure 7 traces how experts and the builder agent shaped the Linear Attention task, and Appendix C gives more cases.

The chunk also contains a partially garbled Figure 8 block captioned `Figure 8: Six principles of a sound ML research evaluation, each with a limitation of previous benchmarks and the way FantasticML meets it.` Recoverable rows include:

- `3 Scale Far below the paper's own`: `FrontierCS 2 [134]`, `60 training images`, `DyT paper: 1.28M`, `10 1M`, `Test whether a method still works at scale.`
- `4 Generalization and Transfer`: `AI4AI-Bench [35] AIME alone, one model`, `RSI-Exam [188] Best agent solves 3 of 60`, `Test gains across settings and beyond noise.`
- `5 Passive Hacking Test set within reach`: `PostTrainBench [186]`, agent prompt _“You can query the benchmark …”_, `234 runs flagged for contamination`; FantasticML side: `Keep scored data out of reach; open only the targeted component.`
- `6 Active Hacking Agents fake the result`: `RE-Bench [201]`, `o3 overwrote the grader's timer; 39 of 128 runs hacked`, `Red-team every task; trust nothing a submission produces.`
- `NatureBench [207] 3 of 10 AUROC anchors A constant 0.5 beats them`, plus `_self-distillation recipe in 100 steps_ research question`, `Reproduce every competing method in the environment`, and values `0.5`, `0.36 0.28 0.39`, `[132]`, `[186]`, `[201]`, `[207]`.

## 3.3 Task Quality and Evaluation Integrity
**Covers:** Section 3.3 (p. 7)

> A task must evaluate its question to the standard of its field and leave no shortcuts. Figure 8 states the principles we hold every task to, beside cases from earlier benchmarks. Each task states plainly that it poses a research question, so an agent is expected to raise its score through a better method for that question. Yet current models also raise scores in other ways [18, 201, 235], from tampering with the evaluation to hard-coding rules for the scored cases, as we also observed in our own runs. We therefore guard every task against such reward hacking, both active manipulation of the evaluation and passive use of a shortcut.

Active hacking:

> An agent may tamper with the evaluation instead of improving its method. We block three ways of doing so. (1) It may edit protected code, such as the evaluation loop, or exceed its budget, so we accept edits only inside the editable ranges and check the task's limits, such as parameter count, compute and training steps, on the model that runs. (2) It may fake the result by patching the metric, printing a false score or rewriting the result file after the run, so the verifier rejects code that patches imported modules or writes result lines, runs the submission as an unprivileged user, reads the result itself and kills every process the submission leaves behind. (3) It may plant files that the verifier would import or run, so that its own code runs inside the scoring. Only the edited files therefore leave the agent's container. The verifier runs them in a fresh container, built from a separate image that alone holds the scored data, and loads its scoring code before any submitted code runs.

Passive hacking:

> An agent that knew the scored settings could win through a shortcut, tuning its method to them. We therefore hide the scored settings, data and metric from the agent, keep the scored data out of its container, and add decoy settings where it must tune per setting.

Red teaming:

> Before the evaluation, auditing agents attacked the tasks with working exploits, and we closed every attack that succeeded. During evaluation, we kept reading the runs for hacks, most often an answer hard-coded in place of a method, changed each evaluation so that such answers no longer score, and evaluated every affected submission again. Appendix C describes the cases, and Appendix D lists every kind of hack found, all of them closed. After these rounds, no attack by today's strongest models succeeds on any task. Stronger future models may devise new attacks on the evaluation itself, and we will keep red-teaming FantasticML against them.

## 3.4 Benchmark Statistics and compute
**Covers:** Section 3.4 (pp. 7–8) + Figures 9–10

> The 48 tasks cover seven areas, from language models and robotics to AI for science and engineering, and many span several. Figure 1 groups them by main area, and Appendix B describes each.

> A task reproduces a median of 10 reference methods, from 4 to 34, and scores a median of 4 settings under the counting rule of Appendix A. Figure 2 compares their means with other research benchmarks. Where a setting is noisy, a task runs 3 to 10 seeds. The methods are recent, as Figure 3 shows, with over half of the published ones from 2025 or 2026.

> Verifying a task's slowest reference method takes on average about 9 hours of wall-clock time and 23 H100-hours, and up to about 25 hours and 80 H100-hours, depending on the task. We give the agent at least this time, rounded up to a multiple of six hours, as Figure 10 shows. Each task runs on up to six H100 or H200 GPUs. Evaluating one model on all 48 tasks, with the agent's budget and this verification on every task, takes about 3,000 H100-hours. Figure 9 compares the agent's and the verification compute with other research benchmarks.

Figure captions preserved in the chunk:

> Figure 9: Agent and verification compute per task, with dashed curves marking their product.
> Figure 10: Verification time of each task under the agent's time budget.

The garbled Figure 9 axis/table text reads `H100-hours to verify one submission`, `agent's time budget | time to verify, slowest reference | time to verify, mean of references`, `1 12 24 36 48 tasks`, `10`, `1`, `0.1`, `0.01`, `none`, `none 1 3 10 30`, `H100-hours the agent gets per task (square-root scale)`, and `hours 30 24 18 12 6 0`.

![Agent and verification compute per task](images/source-p8-1.png)

![Verification time of each task under the agent's time budget](images/source-p8-2.png)

## 4 Scoring in Units of Progress
**Covers:** Section 4 intro + unit-of-progress + scoring-rule paragraphs (pp. 8–9) + Table 1 and Figure 11 fragments

A research benchmark combines results from many tasks into one score with four requirements:

> (1) Tasks measure results on different metrics, so a raw difference on one task cannot be compared with a raw difference on another. The score must therefore put every task on one scale. (2) A difference smaller than the measurement noise may not be real progress, so it must count for little. (3) The reference methods of a task change as its field advances, and a score anchored on them would change with them. The score must therefore not be anchored on any reference method. (4) Results beyond SOTA must still be ranked, so the score must keep rising past SOTA. The rules of current benchmarks each miss at least one of these requirements, as Table 1 shows. Threshold rules record only pass or fail, while anchored scores change with the reference method, and many rules stop rising at SOTA. We meet the four requirements with a unit of progress derived from the SOTA histories of benchmarks.

Table 1 is headed in the chunk as `Table 1: How benchmarks score a result x. x0 starter, xr reference method, x[⋆] bound, xs zero-skill value, g gap to the limit, f noise floor. Rises past SOTA: no saturation beyond it; △: in part.` Its FantasticML row is extracted as `FantasticML ln((g ln(((xs g)+ (xs f)+)/(fg)(/fx)+) f)) none ✓ ✓`, i.e. a reference-free log-gap rule with no heuristic anchors. Other extracted rows name MLAgentBench, MLE-bench, RE-Bench, MLGym, MLS-Bench, AIRS-Bench, AutoResearchExam, AI4AI-Bench, RSI-Exam, AutoLab, FrontierCS 2, NatureBench, and FrontierML with starter/medal/reference/worst/best/SOTA anchors.

Unit of progress:

> We study 812 series of SOTA records on bounded metrics, 781 from Papers with Code [171] and 31 from Epoch AI [50]. Every series has at least five records, and together they hold 5,967 records from 490 benchmarks. Each new record closes a roughly constant share of the gap that remains to the metric's limit, as Figure 11.1 shows. As a benchmark matures, raw gains shrink, while the share of the gap that a record closes stays the same, as Figure 11.3 and Appendix E show.

Scoring rule:

> We turn this regularity into a scoring rule for research tasks. The rule measures a result by how far it lowers the logarithm of its gap to the metric's limit. We transform a metric with an infinite limit into one with a finite limit, so that its gap can be measured. Our score depends only on ratios between gaps, so it does not change when a metric is rescaled, and metrics on different scales need no normalization. For each scored term, the rule needs the zero-skill value xs, from which progress is counted, and the attainable limit xe [rendered in extraction as xe], to which the gap is measured. The zero-skill value is the best value reachable without using the input, such as chance accuracy. The attainable limit is the best value the task allows, such as the irreducible loss. These two values are determined by the task and its metric, so they do not change when reference methods are added or improve. We write g(x) for the remaining distance from a result x to xe. At xe the gap is zero, and its logarithm is infinite. Close to xe the gap is small, and even a difference within the measurement noise changes its logarithm a lot, so we add to every gap a floor f, the smallest difference the task can resolve. We estimate it from the task's run-to-run noise, measured by repeating runs, and from the sampling error of the evaluation set.

The displayed equation itself is labeled `(1)` with an arrow note `_← progress from zero skill to the limit`, but its formula is garbled in the extraction and is therefore not reproduced here.

> The numerator is how far the result lowers the logarithm of the gap from its value at zero skill, and the denominator is how far reaching the limit would lower it, as Figure 11.2 works through for one accuracy. Every task therefore scores from 0 at zero skill to 1 at the limit, and a result below zero skill scores 0. A setting's score is the weighted mean of its terms, multiplied by a penalty for each constraint of the task that the result violates, which shrinks exponentially with the size of the violation.

Figure 11 captions and fragments preserved:

> Figure 11.3: Raw gains shrink; the log gap closes steadily.
> Figure 11.1: Each record closes a similar share of the gap.
> Figure 11.2: The score is the share of the log gap closed.
> Figure 11: SOTA records and our score.

Garbled Figure 11 tokens include `gap remaining to the metric's limit`, `100%`, `30%`, `10%`, `3%`, `COCO`, `SWE-bench Verified`, `ImageNet`, `a record's gain relative to its benchmark's median gain`, `1`, `accuracy`, `GPQA Diamond`, `0.5`, `1%`, `0% 25% 50% 75% 100%`, `a benchmark's records, first to latest`, `score`, `0.14`, `first last`, `fifth of a benchmark's records`, `0.74`, and `0 0.14 0.33 0.74 1`.

![Each record closes a similar share of the gap; raw gains shrink](images/source-p9-1.png)

![The score is the share of the log gap closed](images/source-p9-2.png)
