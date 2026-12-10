# **4. Learning Exploration Priors via Synthetic Midtraining**

### **4. Learning Exploration Priors via Synthetic Midtraining**

Our results from Section 3 suggest that many existing models lack the behavioral priors required to
effectively orchestrate exploration. We therefore conduct _midtraining_ on synthetic data to instill these
behavioral priors before optimizing the orchestrator end-to-end with RL. Unlike training that targets
improving general problem-solving capabilities, the goal of this midtraining phase is to teach general
orchestration behaviors: proposing promising directions, maintaining diversity, avoiding redundant
exploration, and continuing exploration when useful work remains.


**4.1.** **Constructing Synthetic Demonstrations of Effective Orchestration**


Because existing models are themselves poor orchestrators, we cannot simply distill orchestration rollouts
from a bigger or stronger teacher, particularly when their CoTs exhibit the same pathological behaviors
we aim to correct. Therefore, unlike prior midtraining approaches [46] that directly train on long CoT
traces, we never train on the original CoT used to generate exploration directions. Instead, we use only
final outputs from models together with LLM-based judgments to construct demonstrations of desirable
exploration behavior. Our pipeline consists of three stages (Figure 5):


**Step I: Propose and select directions.** Our data generation pipeline proceeds over multiple turns. At
each turn, we propose up to five candidate directions and select at most three for execution. At each
turn, we generate candidate directions conditioned on the problem and accumulated context, using a
mixture of closed-source and open-weight models (Appendix B). We then use GPT-5.6-Luna to identify
directions that overlap with previous or concurrent directions and rank the remaining candidates by
their expected usefulness for further exploration. Importantly, we do not select directions based on their


3This resembles sequential reasoning with context accumulation, similar to RC [49], which may explain why these models
benefit from the **`LOrE`** harness without outperforming existing reasoning harnesses.


9

Training Language Models to Orchestrate Their Own Exploration


eventual correctness, as even unsuccessful investigations may yield useful information for exploration. We
discard the direction proposers’ CoTs, which often exhibit pathological behaviors identified in Section 3.3.


**Step II: Execute directions and accumulate findings.** We select up to three of the highest-ranked, nonredundant directions from Step I and independently execute each using DeepSeek-V4-Flash-0731. The



resulting findings are summarized and added to the accumulated exploration context. We repeat Steps I and II
until a separate judge (DeepSeek again) determines that the
accumulated findings are sufficient to construct a correct
solution, based on their coverage of the problem’s reference
answer. We then use DeepSeek to generate a final answer
conditioned on this context. We collect the DeepSeek execution and final-answer CoTs for midtraining, as unlike for
orchestration reasoning, learning problem-solving behavior
is actually desirable here.



![](../images/source-p10-1.png)



















step is run only after a final answer has been generated in
Step II. For each turn in the trajectory, we provide DeepSeek **Figure** 5: _**Constructing**_ _**synthetic**_ _**midtraining**_
with the accumulated context available at that point, the _**data.**_ We iteratively propose and select directions,

execute selected ones, and accumulate findings be
candidate directions, and judgments indicating which direc
fore generating a final answer. We discard the pro
tions were selected or rejected. We then prompt DeepSeek poser’s CoT and synthesize orchestration reasoning
to synthesize a forward-looking CoT that reasons about the for the selected directions, and use execution recurrent state of exploration, evaluates both selected and re- ports and final-answer targets for midtraining.
jected directions, and culminates in proposing the selected
ones. Crucially, the synthesized CoT explicitly considers and rejects lower-ranked or redundant directions.
This serves to teach the orchestrator to backtrack in the space of exploration directions rather than
pursuing every idea it generates. We also synthesize orchestration reasoning for the final termination
decision. Given the accumulated context at the end of the trajectory, we instruct DeepSeek to reason about
why the available findings are sufficient to construct a final answer and to conclude exploration without
proposing further directions. In all cases, the model sees neither the original CoTs used to generate
the directions nor the outcomes of future rounds. We further filter out synthesized CoTs containing
substantial problem-solving rather than orchestration reasoning (as detected by GPT-5.6-Luna).


We apply this synthetic midtraining pipeline to Olympiad-style proofs from FineProofs [2] and TCS

problems from TCSTraining (Appendix A.1). Our dataset contains about 30k orchestration examples, 50k
execution examples and 6.5k final-answer examples. We then midtrain Qwen3.5-9B and Qwen3.6-27B
on this dataset to obtain **`LOrE`** -MidT-9B and **`LOrE`** -MidT-27B. See Appendix M for details about our
midtraining procedure, and Appendix B for details about our synthetic training pipeline.


**4.2.** **Midtraining Improves Exploration Orchestration**


We assess whether midtraining enables more effective test-time scaling than the corresponding base

models. We evaluate each model under the **`LOrE`** harness with up to _𝑇_ = 12 orchestration turns, using
the same model as both the orchestrator and executor. As shown in Table 2, midtraining substantially
increases the gains from the **`LOrE`** harness, particularly for the 27B model. On the proof-based benchmarks
most closely aligned with our midtraining data, TCSBench and **IMO-ProofBench** [24], midtraining
also improves direct CoT performance, potentially reflecting improvements in general proof-writing


10





**Figure** 5: _**Constructing**_ _**synthetic**_ _**midtraining**_
_**data.**_ We iteratively propose and select directions,
execute selected ones, and accumulate findings before generating a final answer. We discard the proposer’s CoT and synthesize orchestration reasoning
for the selected directions, and use execution reports and final-answer targets for midtraining.

Training Language Models to Orchestrate Their Own Exploration



|Col1|Col2|Col3|Col4|Qwe<br>LOr|n3.5<br>E-Mid|-9B<br>T-9B|
|---|---|---|---|---|---|---|
|||||LOr|E-RL|-9B|
||||||||
||||||||
||||||||
||||||||
||||||||
||||||||
||||||||


0 1 2 3 4 5 6 7
Exploration turn



**Model** **Inference** **TCSBench** **ArxivMath** **IMO-ProofBench**



4.5


4.0


3.5


3.0


2.5


2.0


1.5


1.0


0.5


0.0







Table 2: _**Benchmark**_ _**performance**_ _**of**_ _**our**_ _**`LOrE`**_ _**midtrained**_ _**models.**_ Midtraining improves performance of the **`LOrE`** harness relative to standard CoT
reasoning. **`LOrE`** evaluation conducted using _𝑇_ = 12 maximum turns.



**Figure** 6: _**New**_ _**directions**_ _**on**_ _**TCSBench**_ for
**`LOrE`** . Both the **`LOrE`** midtrained and RL models continue to explore more new directions
late into reasoning.



abilities. In contrast, direct CoT performance improves by only a limited amount on ArxivMath, an
answer-based benchmark less closely aligned with our training tasks. Nevertheless, midtraining produces
substantial improvements on ArxivMath when evaluated with the **`LOrE`** harness. These results suggest
that the benefits of midtraining extend beyond improving the model’s raw problem-solving capabilities,
and instead reflect the learning of behaviors that support effective exploration through orchestration.


We repeat the behavioral analysis from Section 3.3 to examine how midtraining changes orchestration

behavior (Figure 8). We find that midtraining substantially reduces back-generation, direction redundancy and early termination. We also examine how the average number of new directions changes with
exploration depth. Unlike for the experiments in Section 3 where we only had access to CoT (and therefore
needed to extract directions from them), we now have access to predefined directions produced by the
orchestrator that we can directly analyze. We therefore use GPT-5.6-Sol to categorize each orchestrator
direction directly, and report the results in Figure 6. Unlike the base model, whose exploration contracts
sharply, the midtrained model continues to introduce new directions even late into exploration, maintaining approximately one new direction per exploration turn per trajectory. This improved orchestration
behavior, coupled with greater exploration tendency, provides plausible explanations for our midtrained
model’s significantly improved benchmark performances.



![](../images/source-p11-1.png)
