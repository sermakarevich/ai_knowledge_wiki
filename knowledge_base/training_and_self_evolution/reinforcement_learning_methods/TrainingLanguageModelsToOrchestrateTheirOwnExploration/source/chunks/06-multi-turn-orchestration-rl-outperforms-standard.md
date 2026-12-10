# **Multi-turn orchestration RL outperforms standard reasoning

**Multi-turn orchestration RL outperforms standard reasoning RL.** We compare **`LOrE`** -RL-9B against
three baselines trained with standard CoT RL, initialized from: **(1)** the base Qwen3.5-9B model ( _Base_
_+ Std._ _RL_ ); **(2)** **`LOrE`** -MidT-9B ( _MidT + Std._ _RL_ ); and **(3)** Qwen3.5-9B after distillation from DeepSeek

reasoning trajectories ( _DS-SFT + Std._ _RL_ ). All baselines use CISPO with _𝑁_ = 16 rollouts per problem, 92k
maximum output tokens, and up to 300 gradient steps on the usual RL dataset. For DS-SFT + Std. RL, we
finetune Qwen3.5-9B on DeepSeek CoT solutions to our midtraining problems, sampling demonstrations
to match the total training-token budget of our **`LOrE`** midtraining dataset (about 1.8B tokens). This
provides a data-budget-controlled comparison between orchestration-specific midtraining and standard
reasoning distillation from a strong teacher. We evaluate each baseline under two inference settings: **(1)**
direct CoT reasoning and **(2)** the **`LOrE`** harness, with the baseline model serving as the orchestrator and
**`LOrE`** -MidT-9B model as the executor. To ensure a fair comparison, we increase the maximum exploration
depth for the baseline **`LOrE`** harness runs to approximately match the compute used by **`LOrE`** -RL-9B,
following the protocol used for the MidT models in Figure 7. We report our results in Table 4.

Under direct CoT inference, we find that MidT + Std. RL and DS-SFT + Std. RL substantially outperform
both Base and Base + Std. RL, and also outperform **`LOrE`** -RL-9B on TCSBench and ArxivMath. However,
when evaluated as orchestrators within the **`LOrE`** harness, **`LOrE`** -RL-9B outperforms all baselines, with
particularly large gains on ArxivMath and IMO-ProofBench. Although the standard RL models also
benefit somewhat from using the harness, these gains may arise mostly from their ability to exploit
additional sequential reasoning through accumulated context, as we also observed for DeepSeek-V4-Flash
in Section 3.3. Together, these results suggest that improving a model’s general reasoning capabilities through distillation or standard RL does not translate into better exploration orchestration, thus
highlighting the importance of explicitly training models to orchestrate exploration through **`LOrE`** RL.

**Effective orchestration RL requires suitable behavioral priors.** We investigate whether multi-turn RL
can learn effective orchestration directly from the base model, without our behavioral midtraining stage.
We apply **`LOrE`** RL directly to Qwen3.5-9B, following our standard RL procedure with **`LOrE`** -MidT-9B

as the executor and explicitly prompting the orchestrator to exhibit the desired exploration behaviors.
As shown in Table 5, the resulting model achieves only small improvements over the untrained base
model within the **`LOrE`** harness. We conduct our usual behavioral analysis, which uncovers substantial
pathological orchestration behavior, including substantial premature termination and problem-solving
within the orchestrator. These findings suggest that, without suitable behavioral priors, multi-turn RL
struggles to teach effective orchestration and may instead reinforce prior preferences for solving problems
directly rather than sustaining exploration through delegation.

Next, we evaluate PARL [18], a representative multi-agent RL method that trains an orchestrator to
delegate parallel subtasks to frozen subagents using auxiliary rewards for subagent invocation and task
completion, alongside an outcome reward (see Appendix N.1 for details). We apply PARL training to
Qwen3.5-9B, and find that the resulting model fails to consistently improve over even the untrained
CoT baseline. Further analysis reveals the same behavioral pathologies as in the previous experiment.
We hypothesize that PARL is better suited to tasks that admit relatively natural decompositions, such as

browsing and software engineering (tasks the PARL authors evaluate their method on), where pretrained
models already possess useful priors for delegating subtasks (see our discussion in Section 2). In contrast,
open-ended reasoning requires identifying and exploring uncertain, potentially competing directions,
which are behaviors that do not emerge from rewarding parallel delegation alone.

Finally, we compare against a model trained to utilize Reasoning Cache (RC) [49], a reasoning harness for
scaling sequential test-time compute. RC trains models to iteratively improve their solutions by reasoning

15

Training Language Models to Orchestrate Their Own Exploration

Table 5: _**Benchmark performance of baseline RL methods.**_ All
models start from Qwen3.5-9B. Direct **`LOrE`** applies **`LOrE`** RL
without midtraining. PARL uses spawning-based multi-agent
RL for training and the same harness for inference. Trained
RC uses compaction-based training and inference. All tested
RL baseline methods significantly underperform **`LOrE`** .

Table 6: _**TCSBench**_ _**performance**_ _**under**_ _**orchestrator**_ _**and**_
_**executor model swaps.**_ We evaluate larger models as orchestrators or executors within the **`LOrE`** harness. Δ CoT denotes
improvement over direct CoT inference with the larger model.
The **`LOrE`** -RL-27B orchestrator achieves the highest performance when paired with a larger executor, outperforming
configurations that use the larger model as orchestrator.

**Orchestrator** **Executor** **Score** Δ **CoT**

DeepSeek-V4-Flash DeepSeek-V4-Flash 61.3 +10.9
**`LOrE`** -RL-27B DeepSeek-V4-Flash **68.2** **+17.8**
DeepSeek-V4-Flash **`LOrE`** -MidT-27B 58.3 +7.9

Inkling-2-Small Inkling-2-Small 69.0 +5.0
**`LOrE`** -RL-27B Inkling-2-Small **74.1** **+10.1**
Inkling-2-Small **`LOrE`** -MidT-27B 67.0 +3.0

**Training / Inference** **TCSBench** **ArxivMath**

**IMO-**
**ProofBench**

Base / CoT 11.1 20.8 25.8
Direct **`LOrE`** RL / **`LOrE`** 13.4 21.9 32.2
PARL / PARL 19.0 12.5 29.4
Trained RC / RC 29.9 22.9 51.1

from compact summaries of previous CoTs, which enables serial exploration without relying on a single
long reasoning trajectory. Unlike **`LOrE`**, however, RC relies on exploration directions to emerge implicitly
within individual CoTs, rather than explicitly learning to coordinate exploration across directions. We
train Qwen3.5-9B using the standard RC training protocol (see Appendix F), allowing for _𝑇_ = 12 RC
turns. While our RC model improves substantially over the base model, it still significantly underperforms
**`LOrE`** -RL-9B across all three benchmarks. This suggests that explicitly allocating test-time compute
to identifying and delegating promising exploration directions is more effective than relying on new
directions to emerge implicitly through repeated CoT reasoning.

![](../images/source-p16-1.png)

**5.3.** **Ablating the Components of** **`LOrE`**

Having established the importance of **`LOrE`** orchestration training, we now investigate which components
of **`LOrE`** contribute to its effectiveness. In particular, we ask how performance depends on the capabilities
of the orchestrator and executor, which roles benefit from targeted training, and how our RL design
choices (the exploration bonus and context buffer) affect downstream performance.

**Trained orchestrators can effectively leverage stronger executors.** We investigate how orchestration
and execution capabilities interact by swapping the orchestrator and executor roles between **`LOrE`** -RL-27B
and two stronger general-purpose models, DeepSeek-V4-Flash-0731 and Inkling-2-Small. As shown
in Table 6, using these larger models as orchestrators, either with themselves or with our midtrained
27B executor, yields worse performance than using them as executors under our trained **`LOrE`** -RL-27B
orchestrator. Conversely, we find that pairing our trained orchestrator with these stronger executors
outperforms configurations in which the larger models orchestrate their own exploration.

16

Training Language Models to Orchestrate Their Own Exploration

Midtraining

Final
answer

Orch.

RL

**IMO-**
**ProofBench**

Orch. Exec.

Final
answer

**Configuration** **TCSBench** **ArxivMath**

0

−5

−10

−15

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|.0|-4.9|-5.8<br><br>-4.9|7.2|
|-8<br>11.1|-9.3<br><br>11.2|7|-|
||-|13.||

|Col1|Col2|Col3|
|---|---|---|
||||
|-6.5|-6.1<br>|-6.8|
|5|11.4<br>-9.6||
|3|-||

TCSBench ArxivMath IMO-ProofBench

**Figure** 9: _**Benchmark performance change for 9B models when**_
_**specific**_ _**training**_ _**roles**_ _**are**_ _**omitted.**_ Midtraining removes the
named role’s demonstrations and uses the base model for that role
at evaluation. RL omits optimization of the named role. Removal
of any training role negatively impacts **`LOrE`** performance.

_Exploration-bonus schedule_
No bonus 31.8 33.3 55.9
Always-on 32.1 34.1 60.3

_Context buffer_
w/o buffer **34.5** 37.5 **62.2**

Table 7: _**Benchmark performance of 9B**_ _**`LOrE`**_ _**-RL models**_
_**under different RL ablations.**_ Removing the exploration
bonus or retaining it throughout training reduces performance. Context reuse enables training at greater depths
while maintaining comparable downstream performance.

Our findings highlight three important points. First, while our work focuses primarily on improving
orchestration, execution quality is also important, as incorrect executor findings may propagate through
the accumulated exploration context and “poison” subsequent orchestration and final answer reasoning.
Crucially, however, execution quality can be improved by substituting a stronger existing model as the
executor, without requiring additional orchestration training. Second, strong general-purpose reasoning
capabilities do not necessarily translate into effective orchestration, as is consistent with the behavioral
limitations identified in Section 3. Third, our trained orchestrator can effectively direct much stronger
executors, which suggests that specialized orchestration training and stronger execution capabilities are
complementary approaches to improving **`LOrE`** performance.

**Removing** **role-specific** **training** **degrades** **performance.** Next, we ablate the roles included in midtraining and RL. For midtraining, we omit the training samples corresponding to one of orchestration,
execution, or final-answer generation, and substitute the base model for that role during evaluation, and
report our results in Figure 9. We find that removing data for any of these roles reduces performance
across all three benchmarks. Omitting executor training has the greatest effect on TCSBench and IMOProofBench, while omitting orchestrator training has the greatest effect on ArxivMath. These results
suggest that midtraining improves multiple complementary capabilities: proposing useful directions,
executing them, and synthesizing their findings into the correct final answer. For RL, we separately ablate
optimization of the direction generation (orchestration) and final-answer generation, while keeping all
other design choices the same. Both ablations reduce performance substantially across all benchmarks.
This suggests that learning to select effective exploration directions and learning to use exploration
findings when writing final answers both contribute substantially to the benefits of multi-turn RL.
