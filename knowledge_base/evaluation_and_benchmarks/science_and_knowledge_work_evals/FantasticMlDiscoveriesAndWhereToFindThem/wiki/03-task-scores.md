> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Scores (Table 2) and Evaluation Results
**In one sentence:** Agents beat the human SOTA on 45 of 48 tasks across all seven areas yet leave ample headroom, with Claude Fable 5.2 leading on 34 tasks, success tied to developing on the task's own pipeline rather than proxies or effort, and FanML-Alchemy judgment scores predicting mean task scores at r = 0.92.
## Key points
- Table 2 reports task scores out of 100 for the human SOTA, the best published method, and one agent run per model, where a task's score is the mean of its settings, the benchmark's score is the mean of its tasks, a failed setting scores 0 while other settings still count, bold marks the best in the row, grey marks below human SOTA, and red marks a fallback-model result.
- Seven frontier models are evaluated each in its developer's harness at the highest offered reasoning effort: Claude Fable 5.2 and Claude Opus 5.5 in Claude Code, Gemini 4 Carbon in Antigravity, GPT-6.2 Astra in Codex CLI, Muse Wonder Full in Muse Code, Kimi K3.1 Pro in Kimi Code, and Qwen4-Max in Claude Code.
- Safety-classifier refusals stop Claude Fable 5.2 and Claude Opus 5.5 runs on 17 tasks and GPT-6.2 Astra on two; reruns are used and fallback to the developer's previous model occurs only if every rerun fails, with Protein Inverse Folding falling back to Claude Opus 5 for both Claude models and Availability Poisoning plus Protein Inverse Folding falling back to GPT-6 Astra.
- On 45 of 48 tasks, in every one of the seven areas, at least one agent scores above the human SOTA, and Claude Fable 5.2 does so on 34 of 48 tasks; margin is defined as a run's task score minus the human SOTA, with a positive margin called a lead.
- Headroom remains large because the human SOTA stays below 50 on 44 of 48 tasks and the best agent stays below 50 on 37 of 48 tasks, where the score measures progress from zero skill toward the attainable limit in units of the field's progress.
- Annotated runs on 16 tasks across seven models show runs succeed when development matches the evaluation by covering its conditions and running the final method on the task's own pipeline, effort (experiments run, mechanisms tried, papers read, requested research habits) does not go with larger margin, and failures come mostly from developing on smaller/shorter self-made proxies, tuning a schedule instead of changing the method, or ending below the starting reference.
- Most methods keep a reference's core and add techniques published elsewhere, often from a neighboring field, with nearly every main idea having a published precedent and different agents often reaching the same core and parts; FanML-Alchemy's 128 questions (38/48/42 in three groups, pairs counted only above measurement noise, both listing orders asked) yield a judgment score correlating at 0.92 with mean task score over 46 non-fallback tasks (exact permutation p = 0.0006), with GPT-6.2 Astra below the line and Claude Fable 5.2 above it.
---
## Table 2: scoring rule and caption
**Covers:** Table 2 caption and scoring note (chunk lines 3–7, p. 10 region)

> Table 2: Task scores out of 100 of the human SOTA, the best published method, and of one agent run per model. **Bold** : best in the row; grey: below the human SOTA; red: result of a fallback model.

> A task's score is the mean of its settings, and the benchmark's score is the mean of its tasks. A setting on which a submission fails scores 0, and the other settings still count.

![Table 2 task scores out of 100](images/source-p10-1.png)

## 5.1 Setup — models and harnesses
**Covers:** Section 5.1, models-and-harnesses paragraph (p. 10)

> **Models** **and** **harnesses.** We evaluate frontier models as coding agents, each in its developer's harness: Claude Fable 5.2 and Claude Opus 5.5 in Claude Code, Gemini 4 Carbon in Antigravity, GPT-6.2 Astra in Codex CLI, Muse Wonder Full in Muse Code, and Kimi K3.1 Pro in Kimi Code. Qwen4-Max runs in Claude Code. Every model runs at the highest reasoning effort that the model and its harness offer.

## 5.1 Setup — refusals and fallbacks
**Covers:** Section 5.1, refusals paragraph (p. 10)

> **Refusals.** Safety classifiers can stop Claude Fable 5.2 and Claude Opus 5.5 runs on 17 tasks [9, 10], and GPT-6.2 Astra on two. We rerun these runs, and a task falls back to the developer's previous model only if every rerun fails. Protein Inverse Folding falls back to Claude Opus 5 for both Claude models, and Availability Poisoning and Protein Inverse Folding fall back to GPT-6 Astra. Appendix F gives the details.

## 5.2 Results — agents surpass human SOTA
**Covers:** Section 5.2, results paragraph (p. 10–11)

> **Agents surpass the human SOTA on nearly every task.** On 45 of the 48 tasks, in every one of the seven areas, at least one agent scores above the human SOTA, as Table 2 shows, and Claude Fable 5.2 does so on 34 of the 48 tasks. We call a run's task score minus that of the human SOTA its margin, and a positive margin a lead. Figure 12 compares what agents' methods generate with the output of the strongest published methods on Diffusion Solvers, 3D Gaussian Splatting Densification and Video Sparse Attention.

Figure 12 is captioned in the chunk as:

> Figure 12: Top: ImageNet images of Diffusion Solvers, and a marked detail of three views of 3D Gaussian Splatting Densification. Bottom: a marked detail of four videos of Video Sparse Attention.

The chunk's garbled Diffusion Solvers fragment preserves `**Diffusion Solvers** Same noise, 3 evaluations, FID ↓`, tokens `DyWeight`, `SpanLift`, `17.0 14.2`, `MTEO`, `14.2 5.0`, `5.0`, `**Claude** **Fable 5.2** Reference`, and `3.8`.

## 5.2 Results — ample headroom remains
**Covers:** Section 5.2, headroom paragraph (p. 11)

> **Ample headroom remains.** Our score measures how far a result has come from zero skill toward the attainable limit, in units of the field's progress. The human SOTA stays below 50 on 44 of the 48 tasks and the best agent on 37, so these questions remain challenging and leave much room for research. High scores on a task would mark a large advance for the ML community, and we will actively add important questions as they emerge.

## 5.2 Results — best designs come with understanding
**Covers:** Section 5.2, understanding paragraph + Figure 13 (p. 12)

> **The best designs come with understanding.** The best submissions explain why their design works.

On Cross-Layer Information Reuse, shown in Figure 13:

> On Cross-Layer Information Reuse, shown in Figure 13, Gemini 4 Carbon probes the trained decoder before it designs, and every part of its wiring answers a finding: later full-attention layers read the keys and values of an earlier layer of their type and keep none of their own, and an early layer's values, which keep lexical information, are carried upward. Claude Fable 5.2 measures each component alone and in combination, finds components that help only together, such as short windows with global heads, and explains each interaction. The task's expert judged both insightful. Appendix G gives more cases with the experts' assessments.

The chunk preserves the task question and caption:

> **Question** With a decoder's parameters and training data fixed, how should its layers reuse one another's keys, values and outputs to reach a given loss with less training compute or a smaller decoding state?

> Figure 13: Three submissions to Cross-Layer Information Reuse beside six published designs.

![Three submissions to Cross-Layer Information Reuse beside six published designs](images/source-p12-1.png)

## 5.2 Results — breadth more than depth
**Covers:** Section 5.2, breadth paragraph (p. 12)

> **Breadth** **more** **than** **depth.** Such depth is not the rule. Experts in each field reviewed the submissions of their tasks and found breadth more than depth. Most leading methods are well-chosen integrations of existing techniques, often carried over from a neighboring field, and the experts judged others incremental. A few introduce a core idea from outside the task's references, which the experts found valuable. Others accumulate parts without a guiding idea: on Cross-Layer Information Reuse, GPT-6.2 Astra stacks nine components, several only compressing the cache, with no design principle among them.

## 5.3 Agent Behavior Study — annotation
**Covers:** Section 5.3, annotation paragraph (pp. 12–13)

> **Annotation.** To study the agents' research behavior, we annotate the runs of the seven models on 16 tasks. From human labels of sample runs we built a rubric, which Claude Sonnet 5.5 and Claude Opus 5.5 apply to every run. They label how each run develops its method, from its trace, and what the submitted method is made of, from its code, without seeing its score. To prevent distillation, model providers withhold a model's reasoning or return a rewritten version of it [6, 169]. A trace may therefore not show how a model actually reasoned, and labels read from it may be biased. A literature search looks for the source of every part from outside the task's references, and a language-model reviewer rates each method. On the runs that experts reviewed, the labels match the experts' judgment of novelty and value. Figure 14 gives each label's correlation with the margin across models and among the runs of each model. A correlation across models alone may only reflect a habit of the stronger models, so we attribute a higher margin to a behavior only when it also holds among the runs of the same model.

Figure 14 is captioned:

> Figure 14: Each model's value on each label, shaded within each row, and each label's correlation with the margin within a task, with 95% confidence intervals.

The chunk preserves axis tokens `correlation with the margin`, `across models within each model`, and `−1 0 1 −0.5 0 0.5`.

## 5.3 Agent Behavior Study — how agents succeed and fail
**Covers:** Section 5.3, success-and-failure paragraph (p. 13)

> **How agents succeed and fail.** Figure 14 shows three patterns in how runs succeed and fail: (1) Runs succeed when their development matches the evaluation, covering its conditions and running the final method on the task's own pipeline, and a lead measured this way holds more often than one measured on a proxy. (2) Effort, whether experiments run, mechanisms tried, papers read or the research habits its instructions ask for, does not go with a larger margin. (3) Runs fail mostly by developing on proxies of their own, such as settings smaller or shorter than the evaluation's, by tuning a schedule instead of changing the method, or by ending below the reference they started from.

## 5.3 Agent Behavior Study — exploitation and homogeneity
**Covers:** Section 5.3, exploitation paragraph + Figure 15 (p. 13)

> **Exploitation and homogeneity.** We look for the source of each part of every method among the task's references and published papers, as Figure 15 shows, and find: (1) Most methods take the core of a reference and add techniques published elsewhere, often in a neighboring field, and nearly every main idea has a published precedent. Methods built this way can be strong, since nearly all methods that surpass the human SOTA keep a reference's core. (2) Different agents often reach the same core and the same parts on their own, and many methods essentially repeat another agent's.

> Figure 15: Agents mostly build on a reference's core and add parts with a published precedent, often the same core or part as another agent.

The chunk's garbled Figure 15 table preserves the header `Claude Fable 5.2 Claude Opus 5.5 GPT-6.2 Astra Gemini 4 Carbon Muse Wonder Full Qwen4-Max Kimi K3.1 Pro` with row label `core of the method reference core, retuned only part of the method above the human SOTA`, and entries including `**RL for Flow Policies** QF3 OGPO + CA DSRL core published elsewhere HCPI test`, `other parts outside the references: published precedent 4 3 2 3 2 0 1 / no precedent found 0 1 0 0 1 0 0`, `**Model Merging** RegMean Model soup RegMean++ WUDI-Merging multi-teacher KD update projection 2 4 6 1 1 0 3 / 0 0 1 3 1 0 0`, `**Flow Map Training** iMF LSD MeanFlow SoFlow α-Flow noise coupling 2 1 2 3 0 0 1 / 0 0 1 0 1 0 0`, and `**Video Sparse Attention** Sol-Attn PISA DFSAttn SPADE SageAttention2 variance term 5 1 6 2 1 2 1 / 0 1 0 0 0 0 0`.

## 6 Predicting Performance With FanML-Alchemy — construction
**Covers:** Section 6 intro + dataset-construction paragraph (p. 13)

> Evaluating a model on all of FantasticML takes thousands of GPU hours, so we ask whether some simple questions, answered without tools, can predict a model's performance as a research agent. Prior work tests whether language models predict the outcomes of experiments [13, 20, 128, 152, 208], as a course tests its students [71], and predicts the performance of coding agents after post-training [224]. We build every question of FanML-Alchemy from experiments that were run on a task and take their measured results as the key.

> **Dataset construction.** Every question is built from the logs of real experiments: runs of published methods and of agents on our tasks. A question gives a task's instruction without names, citations or years, describes several of the task's methods and asks the model to order them by measured result, as Figure 16 shows. Questions come in three groups: (1) four published methods that we ran on the task, (2) the final methods of three to five agent runs, with the published methods' measured results given, and (3) two agents' methods, where the model picks the better one. We describe each method in one template of equal length instead of giving its code, because code reveals where a method comes from.

> We count a pair of methods only when their results differ by more than the measurement noise, and we ask every question in both listing orders. Every model answers the same 128 questions, 38, 48 and 42 in the three groups, and Appendix H gives the details.

Figure 16 is captioned:

> Figure 16: Questions ask a model to rank a task's methods, and its score tracks mean task score.

## 6 Predicting Performance With FanML-Alchemy — results
**Covers:** Section 6, results paragraph (pp. 13–14)

> **Results.** A model's score is its share of correctly ordered pairs, standardized within each group and averaged over the three. Across the seven models, it correlates at 0.92 with the mean task score over the 46 tasks that need no fallback model, with an exact permutation _p_ of 0.0006, as Figure 16 shows. The remaining gap comes from how a model conducts its research in a run. GPT-6.2 Astra lies below the line: it judges methods nearly as well as Claude Opus 5.5, yet in a run it keeps adding parts without a guiding idea and often turns to shortcuts that the tasks rule out. Claude Fable 5.2 lies above it: it tests each idea as the evaluation will, on the task's own pipeline and against measured noise, and keeps what holds, so it gains more from a run than its judgment predicts.

## 7 Discussion and Conclusion
**Covers:** Section 7 (p. 14)

> FantasticML asks 48 research questions that the field is still answering, with the competing methods reproduced under one protocol, settings at research scale and a verifier that trusts nothing a submission produces. Frontier models now beat the human SOTA on nearly every question, with breadth more than depth and ample headroom left. We will keep FantasticML open as a living benchmark that tracks progress on each question.

> **Benchmarks for superhuman research.** As models pass human researchers on more questions, benchmarks become the main evidence of what they can do, and two requirements matter most. (1) A benchmark needs significant, active questions, and choosing them takes the judgment of researchers in the field, which models still lack. (2) Its environment must measure the question itself, so that a higher score comes from, and only from, a better method. We therefore traced every surprising result to its cause, attacked every task before release and closed every hack that a run revealed.

> **Reward hacking and alignment.** No attack by today's strongest models succeeds on FantasticML. Still, hardening alone is not enough: an agent that sets out to beat the evaluation instead of answering the question will eventually defeat any benchmark. Future models therefore need better long-horizon instruction following and alignment, so that an agent doing research pursues the research and does not look for ways to hack its evaluation.

> **Risks of recursive self-improvement.** Agents that automate ML research also produce their successors, and if each generation speeds up the next, years of progress could compress into months [29, 190], faster than humans can understand and control [26, 199]. A benchmark that measures this capability could hasten it, and frontier developers tie the capability to stronger safeguards [11, 55, 165]. One way to counter this risk is to apply the same agents to alignment and safety research, so that oversight improves as fast as capability [5, 102], and agents already outperform human researchers on one alignment problem [12]. FantasticML therefore includes interpretability and security questions, held to the same standard.

> **Degrees of open-endedness.** Every evaluation fixes its environment to some extent, and the degree decides what it can measure. The more it fixes, the more precisely it scores a method on one question, and the fewer kinds of advance it admits. A FantasticML task fixes the codebase, the editable lines, the limits, the time budget and the scored settings, so the field's own measures can judge each new method. An advance that changes the problem itself, as large-scale pretraining replaced training a model for each task, needs a looser environment, which no longer asks one question that can be scored. Today, some agents mostly make incremental advances and readily exploit any loophole in an evaluation, so these constraints are still needed. As agents explore more boldly and hack less, they can be given more open-ended environments.

**Covers:** Table 2 caption plus Sections 5–7 (Setup, Results, Agent Behavior Study, FanML-Alchemy, Discussion and Conclusion), chunk pp. 10–14; bibliography entries [1]–[20] in the chunk tail are not covered here.
