# **B. LOrE Midtraining Data Pipeline**

### **B. LOrE Midtraining Data Pipeline**


In this section, we provide additional details of our midtraining data pipeline. We also provide abridged
versions of the key prompts used in this pipeline. The full versions of these prompts will be accessible in
our codebase, which we release along with our work.


**Dataset.** We source problems from TCSTraining (see Appendix A) and from FineProofs [2]. Both data
sources consist of proof-based, rubric-graded problems.


5
```
  https://acm-stoc.org/
```

6
```
  https://www.siam.org/conferences-events/siam-conferences/soda27/
```

7
```
  https://ieee-focs.org/

```

30

Training Language Models to Orchestrate Their Own Exploration


**Overview.** Our synthetic data pipeline constructs **`LOrE`** harness trajectories for supervised fine-tuning.
Each trajectory contains orchestration, execution, and final-answer reasoning. The pipeline is designed
to demonstrate effective exploration while reducing the undesirable orchestration behaviors identified
in Section 3.3. In particular, we separate direction generation and selection from the synthesis of
orchestration CoTs, allowing us to construct demonstrations without directly copying the direction
proposer’s reasoning.


The pipeline consists of three stages. Starting from a problem and an empty exploration context, we
alternate between proposing and selecting directions (Stage 1) and executing them and assessing
completion (Stage 2). Once an accepted final answer has been generated, we synthesize orchestration
reasoning for the preceding rounds (Stage 3).


**Stage 1:** **Propose and select directions.**


_1a._ _Candidate generation._ Given the problem and accumulated exploration context, we generate up to
five candidate directions using GPT-5.6-luna ( `xhigh` ), GPT-5.6-Sol ( `medium` ), or DeepSeek-V4-Flash-0731
( `high` ), balancing generation cost, diversity, and quality. We prompt these models to propose directions

likely to advance the current reasoning. We retain the proposed directions but not the CoTs used to
generate them, which may exhibit undesirable orchestration behaviors and are not always accessible for
the GPT models.


_1b._ _Screening and ranking._ We use GPT-5.6-luna ( `xhigh` ) to assess candidates for substantial overlap with
previously explored directions and with one another. It then ranks non-redundant candidates by their
expected utility given the current context. We accept up to three of the highest-ranked non-redundant
directions and reject the remainder, retaining the rejection reasons. Selection does not require that a
direction ultimately succeed: an unsuccessful investigation may still provide useful information. If no
candidate is judged suitable, we terminate collection and discard the problem.


**Stage 2:** **Execute directions and assess completion.**


_2a. Execution and context accumulation._ We independently execute each selected direction using DeepSeekV4-Flash-0731 ( `high` ) and the executor instruction _ℐ𝜇_ . For the execution training target, we retain the

full execution CoT. DeepSeek then summarizes each execution, describing the main reasoning steps and
key findings. These summaries and their corresponding directions are appended to the accumulated
exploration context.


_2b._ _Completion_ _assessment_ _and_ _final-answer_ _generation._ We provide DeepSeek with the accumulated
context and the ground-truth answer, and ask whether the answer has been established and all major
claims have been verified. If the evidence is insufficient, we return to Stage 1 with the updated context.
The implementation distinguishes an ordinary phase (default: eight rounds) from a guided continuation
phase (default: three further rounds). Guided continuation uses reference-answer feedback to focus
subsequent exploration. The collector also permits bounded extensions when termination is deferred, so
eleven rounds is not a universal hard cap. We generate a final answer conditioned on the accumulated
findings and evaluate it against the grading rubric. Retention is controlled by a normalized score threshold
(0.75 by default in the implementation), together with the required termination check.


We additionally assess whether the final-answer CoT uses the accumulated findings or rederives the

solution from scratch; we generally observe substantial reuse of the accumulated context. Execution
reports and final-answer targets from accepted trajectories are retained for training, and the trajectories
proceed to Stage 3 for orchestration CoT synthesis.


31

Training Language Models to Orchestrate Their Own Exploration


**Stage** **3:** **Synthesize** **orchestration** **reasoning.** Once an accepted final answer has been generated,
we synthesize orchestration CoTs for the preceding exploration rounds. For each round, DeepSeek
receives only the context available at that point, the candidate directions, and their selection or rejection
judgments and reasons. It receives neither the original CoT used to propose the directions nor outcomes
from subsequent rounds.


_3a._ _Assessment of accumulated findings._ We first prompt DeepSeek to write a reasoning fragment that
assesses what previous investigations have established, what remains uncertain, and which questions
warrant further work.


_3b._ _Deliberation over candidate directions._ We then prompt DeepSeek to generate successive reasoning
fragments that consider individual candidates, assess their value, and explain why they should be pursued
or set aside. These fragments include both accepted and rejected directions, demonstrating how to select
useful investigations and reject redundant or lower-priority alternatives. For both synthesis steps, we
retain only the explicitly generated text after DeepSeek’s closing `</think>` tag, rather than its underlying
generation CoT. We concatenate the fragments into a connected orchestration trace and append the
selected directions. We filter out synthesized traces containing substantial problem-solving rather than
orchestration reasoning (using GPT-5.6-Luna as the judge), and add the remaining traces to the dataset.
We also synthesize explicit termination examples: given the final exploration context, the orchestrator

explains why further investigation is unnecessary and stops without proposing another direction.



![](../images/source-p32-1.png)

32

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p33-1.png)



![](../images/source-p33-2.png)

![](../images/source-p33-3.png)

33

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p34-1.png)



![](../images/source-p34-2.png)



![](../images/source-p34-3.png)



34

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p35-1.png)



**B.1.** **`LOrE`** **Midtraining Data Analysis**


**Empirical behavior of the collection pipeline.** Figure 15 summarizes the direction-level behavior of
Stage 1 over the 4,481 deduplicated TCSBench Training and FineProof collection trajectories. Stage 1a
generated 88,036 candidate directions across 21,609 exploration rounds, or 4.07 candidates per round
on average. Stage 1b selected 59,417 directions (67.5%), showing that screening removes nearly one
third of proposed work before the more expensive execution stage.


The pipeline usually uses most of its candidate budget: 47.8% of rounds contain five proposed directions,
and Stage 1b selects the maximum of three directions in 80.8% of rounds. The selection rate is highest in
the early rounds and declines later in a trajectory, from 75.5% in round three to roughly 59% in rounds
nine through eleven. This is consistent with the accumulated exploration context making it progressively
harder to identify additional directions that are both non-overlapping and high utility.


**Trajectory depth and training-example length.** Figure 16 characterizes the resulting trajectories and
SFT examples. The number of completed Stage 1–2 rounds is bimodal: the median is three rounds,
54.6% of trajectories stop after three rounds, and 20.5% reach eleven rounds.


Execution examples are the longest retained training rows. Under exact batched Qwen3.5 tokenization,
their median and 90th-percentile lengths are 28.9k and 45.2k tokens, compared with 8.4k/26.1k for
synthesized orchestration examples and 17.8k/40.0k for final-answer examples. In the 69,921-row
assembly snapshot used for these length diagnostics, 70 rows exceed the 65,536-token training limit.
These diagnostics describe the collection and assembly snapshot, rather than the final augmented V5
corpus.


**Stopping** **behavior.** The completion judge terminates 78.2% of trajectories before the budget is exhausted. This varies substantially by data source: 97.6% for FineProof and 65.5% for TCSBench-Training.
Consequently, depth and compute are confounded with source and problem difficulty. For example,
the lower final scores observed among the longest trajectories should be read as evidence that difficult
problems continue for more rounds, not that additional exploration causes a reduction in answer quality.
