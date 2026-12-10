[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Learning Exploration Priors via Synthetic Midtraining
**In one sentence:** Because base models lack orchestration priors, the authors midtrain on synthetic demonstrations that teach proposing diverse directions, avoiding redundancy, and continuing exploration, which substantially improves LOrE-harness scaling.
## Key points
- Midtraining targets orchestration behaviors — proposing promising directions, maintaining diversity, avoiding redundant exploration, and continuing when useful work remains — not general problem-solving capability.
- The pipeline never trains on the original direction-proposer CoTs, which exhibit the pathological behaviors from Section 3.3; it discards them and uses only final outputs plus LLM judgments.
- At each turn the pipeline proposes up to five candidate directions and selects at most three for execution, using GPT-5.6-Luna to remove overlaps and rank by expected usefulness for further exploration, not eventual correctness.
- Selected directions (up to three highest-ranked, non-redundant) are executed independently with DeepSeek-V4-Flash-0731, findings are summarized into accumulated context, and iteration stops when a DeepSeek judge deems coverage of the reference answer sufficient.
- Forward-looking orchestration CoTs are synthesized by DeepSeek from accumulated context plus candidate directions and select/reject judgments, explicitly considering and rejecting lower-ranked or redundant directions to teach backtracking.
- The dataset contains about 30k orchestration examples, 50k execution examples, and 6.5k final-answer examples from FineProofs Olympiad-style proofs and TCSTraining TCS problems, used to midtrain Qwen3.5-9B and Qwen3.6-27B into LOrE-MidT-9B and LOrE-MidT-27B.
- Evaluated under the LOrE harness with up to T = 12 turns (same model as orchestrator and executor), midtraining substantially increases LOrE-harness gains, especially for 27B; direct CoT also improves on proof benchmarks (TCSBench, IMO-ProofBench) but only limitedly on ArxivMath, while LOrE-harness evaluation still gains substantially on ArxivMath.
- Behaviorally, midtraining substantially reduces back-generation, direction redundancy, and early termination, and the midtrained model maintains approximately one new direction per exploration turn late into reasoning while the base model's exploration contracts sharply.
---
## Goal: instill orchestration priors before RL
**Covers:** Section 4 opening

Results from Section 3 suggest many existing models lack the behavioral priors required to effectively orchestrate exploration. The authors therefore conduct *midtraining* on synthetic data before end-to-end RL optimization of the orchestrator. Verbatim goal:

> "Unlike training that targets improving general problem-solving capabilities, the goal of this midtraining phase is to teach general orchestration behaviors: proposing promising directions, maintaining diversity, avoiding redundant exploration, and continuing exploration when useful work remains."

## 4.1 Constructing Synthetic Demonstrations of Effective Orchestration
**Covers:** Section 4.1, Steps I–III (Figure 5)

Because existing models are themselves poor orchestrators, orchestration rollouts cannot simply be distilled from a bigger or stronger teacher, particularly when their CoTs exhibit the same pathological behaviors. Unlike prior midtraining approaches [46] that directly train on long CoT traces, the authors never train on the original CoT used to generate exploration directions, instead using only final outputs plus LLM-based judgments.

### Step I: Propose and select directions
- Proceeds over multiple turns; at each turn, propose up to five candidate directions and select at most three for execution.
- Candidates conditioned on problem and accumulated context, using a mixture of closed-source and open-weight models (Appendix B).
- GPT-5.6-Luna identifies directions overlapping previous or concurrent directions and ranks the rest by expected usefulness for further exploration.
- Directions are not selected by eventual correctness, since even unsuccessful investigations may yield useful information; proposer CoTs are discarded.

### Step II: Execute directions and accumulate findings
- Up to three highest-ranked, non-redundant directions are independently executed with DeepSeek-V4-Flash-0731; findings are summarized into accumulated exploration context.
- Steps I and II repeat until a separate judge (DeepSeek) determines findings suffice to construct a correct solution based on coverage of the reference answer.
- DeepSeek then generates a final answer conditioned on this context; DeepSeek execution and final-answer CoTs are collected for midtraining, since learning problem-solving behavior is desirable here.

![Constructing synthetic midtraining data: iteratively propose and select directions, execute selected ones, and accumulate findings before generating a final answer; proposer CoT discarded and orchestration reasoning synthesized.](images/source-p10-1.png)

Figure 5 caption as given in chunk: "_Constructing synthetic midtraining data._ We iteratively propose and select directions, execute selected ones, and accumulate findings before generating a final answer. We discard the proposer's CoT and synthesize orchestration reasoning for the selected directions, and use execution reports and final-answer targets for midtraining."

### Step III: Synthesize forward-looking orchestration reasoning
- Run only after a final answer has been generated in Step II; for each turn, DeepSeek is given the accumulated context available at that point, the candidate directions, and select/reject judgments.
- DeepSeek synthesizes a forward-looking CoT reasoning about the current state of exploration, evaluating selected and rejected directions, culminating in proposing the selected ones.
- The synthesized CoT explicitly considers and rejects lower-ranked or redundant directions, teaching backtracking in direction space rather than pursuing every generated idea.
- Orchestration reasoning is also synthesized for the final termination decision: reasoning why available findings suffice and concluding exploration without further directions.
- The model sees neither the original CoTs used to generate directions nor future-round outcomes; synthesized CoTs with substantial problem-solving rather than orchestration reasoning are filtered out (detected by GPT-5.6-Luna).

Dataset and models: applied to Olympiad-style proofs from FineProofs [2] and TCS problems from TCSTraining (Appendix A.1); about 30k orchestration, 50k execution, and 6.5k final-answer examples; midtrains Qwen3.5-9B and Qwen3.6-27B to obtain `LOrE`-MidT-9B and `LOrE`-MidT-27B.

## 4.2 Midtraining Improves Exploration Orchestration
**Covers:** Section 4.2 (Table 2, Figures 6 and 8)

Each model is evaluated under the `LOrE` harness with up to T = 12 orchestration turns, same model as orchestrator and executor.

Table 2 ("_Benchmark performance of our `LOrE` midtrained models._ Midtraining improves performance of the `LOrE` harness relative to standard CoT reasoning. `LOrE` evaluation conducted using T = 12 maximum turns.") is garbled in the chunk body — model/benchmark cell values are not recoverable — so no exact scores are reproduced here. The text claims:

- Midtraining substantially increases gains from the `LOrE` harness, particularly for the 27B model.
- On proof-based benchmarks most aligned with midtraining data (TCSBench and IMO-ProofBench [24]), midtraining also improves direct CoT performance, potentially reflecting general proof-writing improvements.
- On ArxivMath (answer-based, less aligned), direct CoT improves only limitedly, yet midtraining produces substantial improvements under the `LOrE` harness — suggesting benefits beyond raw problem-solving, reflecting learned orchestration behaviors.

![New directions on TCSBench for LOrE: both midtrained and RL models continue to explore more new directions late into reasoning.](images/source-p11-1.png)

Figure 6 caption as given: "_New directions on TCSBench_ for `LOrE`. Both the `LOrE` midtrained and RL models continue to explore more new directions late into reasoning."

Behavioral changes (repeating Section 3.3 analysis; Figure 8 referenced but not recoverable in chunk):

- Midtraining substantially reduces back-generation, direction redundancy, and early termination.
- Average new directions vs. depth: unlike Section 3 (directions extracted from CoT), here predefined orchestrator directions are categorized directly with GPT-5.6-Sol. Unlike the base model whose exploration contracts sharply, the midtrained model continues introducing new directions late, maintaining approximately one new direction per exploration turn per trajectory.
