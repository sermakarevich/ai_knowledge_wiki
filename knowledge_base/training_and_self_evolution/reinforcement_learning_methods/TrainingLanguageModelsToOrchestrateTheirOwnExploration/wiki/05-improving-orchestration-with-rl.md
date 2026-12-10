[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Improving the Orchestration of Exploration with RL
**In one sentence:** After midtraining instills orchestration priors, multi-turn outcome-reward RL with an early exploration bonus and a context buffer further improves LOrE orchestrators at both 9B and 27B, including out-of-domain generalization and continued gains beyond 1M generated tokens.
## Key points
- Both orchestrators are initialized from `LOrE`-MidT-9B and `LOrE`-MidT-27B with a frozen copy of the midtrained model as executor, and final-answer reward is propagated across all orchestration turns to optimize direction selection and final-answer generation.
- Table 3 (evaluated at _T_ = 12 maximum turns) shows RL improves over midtraining on nearly all benchmarks: 9B goes 26.7→34.2 on TCSBench, 29.9→40.6 on ArxivMath, 51.7→62.2 on IMO-ProofBench, 62.3→66.7 and 12.4→13.3 on the remaining two benchmarks; 27B goes 52.9→56.7, 56.2→64.6, 83.6→82.5, 71.0→74.0, and 22.8→26.5.
- Standard outcome-based RL gives the same reward to all orchestration decisions in a successful trajectory whether directions contribute useful findings, rule out unproductive approaches, or duplicate previous work, while rewarding only directly contributing directions would overlook exploratory directions that eliminate bad lines of work.
- The exploration bonus uses an LLM judge (GPT-5.6-Luna) scoring _progress_ (likely to advance problem-solving given accumulated findings) and _redundancy_ (substantial overlap with previous or concurrently proposed directions); during the first 100 training steps each progressive nonredundant direction adds 0.05 to the rollout reward, capped at 0.25 per turn, then the bonus is removed.
- The context buffer stores problems paired with accumulated exploration contexts of up to three completed exploration turns, samples a starting depth up to 2 per rollout, retrieves a buffered context at that depth or starts empty for depth 0, and continues exploration from there to train at greater effective depths without regenerating full trajectories.
- Training uses up to _T_ = 8 turns and _K_ = 5 directions per turn, CISPO, eight parallel `LOrE` trajectories per problem, held-out TCSTraining plus Olympiad math from FineProofs and answer-based research-level problems from ArXivMath-Training, GPT-5.6 Luna (`high`) as rubric evaluator, and approximately 200 optimizer steps, yielding `LOrE`-RL-9B and `LOrE`-RL-27B.
- Test-time scaling is measured by forcing final-answer generation at each depth for non-terminated trajectories (_T_ = 0 means no exploration turns, via final-answer instruction _ℐA_) and plotting against mean total generated tokens, with MidT models extended beyond _T_ = 12 where possible for compute-matched comparison; RL models consistently outperform MidT and keep improving beyond one million generated tokens on TCSBench and ArxivMath.
- On TCSBench trajectories, RL relative to MidT further reduces substantive problem-solving within the orchestrator, back-generation of directions, and premature termination on incorrect trajectories, while proposing more directions per turn and exploring for more turns; direction redundancy increases slightly but remains substantially below the base model level despite many more proposed directions.
---
**Covers:** Section 5 introduction through Section 5.1 Main Results, up to the opening of Section 5.2
## Multi-turn RL setup
**Covers:** Section 5, paragraphs 1–2

Having instilled behavioral priors through midtraining, the authors apply multi-turn RL to optimize orchestration for downstream task success. Both 9B and 27B orchestrators start from `LOrE`-MidT, with a frozen copy of the midtrained model as executor. The procedure builds on standard outcome-reward RL, with final-answer reward propagated across all orchestration turns.

## Exploration bonus
**Covers:** Section 5, "Regularizing outcome-reward RL with an exploration bonus"

The chunk states the incentive problem explicitly: identical rewards for all decisions in a successful trajectory do not distinguish useful, ruling-out, or duplicative directions, while only rewarding directly contributing directions misses the value of exploration that eliminates bad work. The fix is described verbatim as:

> "we introduce a small _exploration bonus_ that encourages the generation of useful, nonredundant directions without prescribing which approaches to pursue."

Judge, schedule, and amounts:

- Judge: GPT-5.6-Luna evaluates each proposed direction per orchestration turn on _progress_ and _redundancy_.
- Schedule: active during the first 100 training steps, then removed to continue optimizing outcome reward alone.
- Amount: 0.05 per direction judged progressive and nonredundant, capped at 0.25 per turn.
- Ablation is deferred to Section 5.3.

## Context buffer for partial explorations
**Covers:** Section 5, "Reusing partial explorations via a context buffer"

Training at greater orchestration depths is expensive because each multi-turn rollout generated from scratch repeats earlier exploration steps. The buffer holds problems paired with accumulated exploration contexts, initialized from midtrained-model trajectories and updated as RL proceeds, storing contexts with up to three completed exploration turns. Each rollout uniformly samples a starting depth up to 2, retrieves a buffered context at that depth (empty context for depth 0), and continues from there. The effect of disabling the buffer is examined in Section 5.3 ablation studies.

## Implementation details
**Covers:** Section 5, "Implementation details"

- Orchestration budget during training: up to _T_ = 8 turns, _K_ = 5 directions per turn.
- Algorithm: CISPO with eight parallel `LOrE` trajectories per problem.
- Executor: frozen copy of the midtrained model during training and evaluation.
- Training data: held-out TCSTraining problems (from the midtraining dataset), Olympiad math from FineProofs, and answer-based research-level problems from ArXivMath-Training.
- Evaluator for rubric-based problems: GPT-5.6 Luna (`high`).
- Resulting models: `LOrE`-RL-9B and `LOrE`-RL-27B after approximately 200 optimizer steps.
- Further details are pointed to Appendices A, N, and L for training data, RL setup, and judge choice.

## Main results — Table 3
**Covers:** Section 5.1, Table 3 and surrounding text

Evaluation uses _T_ = 12 maximum turns. Table caption in the source:

> "Table 3: _Benchmark performance of our `LOrE` midtrain and RL models._ `LOrE` multi-turn RL training results in improved performance across both models on nearly all benchmarks. `LOrE` evaluation conducted using _T_ = 12 maximum turns."

| Model | TCSBench | ArxivMath | IMO-ProofBench | FrontierScience Olympiad | HLE-Diamond |
|---|---|---|---|---|---|
| Qwen3.5-9B (CoT) | 11.1 | 20.8 | 25.8 | 54.3 | 4.6 |
| `LOrE`-MidT-9B | 26.7 | 29.9 | 51.7 | 62.3 | 12.4 |
| `LOrE`-RL-9B | 34.2 | 40.6 | 62.2 | 66.7 | 13.3 |
| Qwen3.6-27B (CoT) | 21.3 | 34.7 | 44.8 | 68.3 | 11.5 |
| `LOrE`-MidT-27B | 52.9 | 56.2 | 83.6 | 71.0 | 22.8 |
| `LOrE`-RL-27B | 56.7 | 64.6 | 82.5 | 74.0 | 26.5 |

The text reports: on TCSBench and ArxivMath, RL substantially improves over midtraining alone for both sizes; on IMO-ProofBench, RL further improves the 9B model while the 27B model is already near-saturating after midtraining with no additional RL improvement (83.6 → 82.5). Two out-of-domain benchmarks are FrontierScience Olympiad (Olympiad-level physics, chemistry, and biology) and HLE-Diamond (challenging problems across scientific and technical topics including computer science, natural sciences, and engineering; image-based and knowledge-category questions excluded, leaving 347 reasoning problems). RL improves over midtraining on both, with particularly notable HLE-Diamond gains, suggesting generalization beyond training domains.

## Test-time scaling — Figure 7
**Covers:** Section 5.1, "`LOrE` enables effective test-time scaling" and Figure 7

Method: allow up to _T_ = 12 exploration turns and evaluate intermediate depths by replacing the orchestration instruction with final-answer instruction _ℐA_, prompting an immediate answer from accumulated context. This measures performance versus exploration depth rather than natural termination. Midtrained counterparts are compared at comparable realized token budgets by increasing permitted depth where necessary, though exact matching is not always possible because midtrained models tend to terminate earlier even with extra turns.

Finding: RL models consistently outperform midtrained counterparts and continue improving beyond one million generated tokens on TCSBench and ArxivMath. Compute-matched comparisons against RC, RSA, and parallel sampling are in Appendix H.

Figure caption in the source:

> "Figure 7: _Test-time scaling of the `LOrE`-MidT and `LOrE`-RL models._ We evaluate both RL models at turns _T_ _∈{_ 0 _,_ 2 _, ...,_ 12 _}_ by forcing final-answer generation at each depth for non-terminated trajectories (_T_ = 0 corresponds to no exploration turns). We plot benchmark performance against the mean total number of tokens generated. To compare at matched compute budgets, we extend the exploration depth of the MidT models beyond _T_ = 12 where possible. Multi-turn RL substantially improves test-time scaling over midtraining alone, with performance continuing to increase beyond 1M generated tokens."

![Test-time scaling panel 1](images/source-p13-1.png)
![Test-time scaling panel 2](images/source-p13-2.png)
![Test-time scaling panel 3](images/source-p13-3.png)
![Test-time scaling panel 4](images/source-p13-4.png)
![Test-time scaling panel 5](images/source-p13-5.png)
![Test-time scaling panel 6](images/source-p13-6.png)

## Orchestration behaviors — Figure 8
**Covers:** Section 5.1, "`LOrE` improves orchestration behaviors" and Figure 8

The authors repeat the Section 3.3 behavioral analysis on TCSBench trajectories from `LOrE`-RL-9B, additionally measuring mean directions proposed per turn and turns taken before natural termination. Relative to MidT, RL further reduces substantive problem-solving within the orchestrator, back-generation of directions, and premature termination on incorrect trajectories. Direction redundancy increases slightly but remains substantially below base-model level despite many more proposed directions overall. The orchestrator proposes more directions per turn and continues more turns, making fuller use of its compute budget. The stated interpretation is improved separation of orchestration from problem-solving and better ability to sustain exploration across breadth and depth. Diversity versus downstream performance is deferred to Section 6.1.

Figure caption in the source:

> "Figure 8: _Orchestration behavior of 9B models across training stages._ Evaluation on TCSBench using the `LOrE` harness with _T_ = 12. The left panel reports four orchestration pathologies, while the right panels show the mean number of directions proposed per turn (top) and exploration turns used (bottom). Midtraining and RL progressively improve orchestration behavior, while RL substantially increases exploration breadth and depth."

![Orchestration behavior across training stages](images/source-p14-1.png)

## Comparison setup included in chunk — Table 4 and Section 5.2 opening
**Covers:** Table 4 and Section 5.2 opening sentences present in the chunk

The chunk also contains Table 4 and the start of Section 5.2 ("Is Specialized Midtraining for Orchestration Necessary?"), which frames the next comparison: whether orchestration-specific midtraining and multi-turn RL are necessary or whether standard reasoning RL or existing multi-agent RL methods could achieve similar gains.

Table caption in the source:

> "Table 4: _Benchmark performance of 9B models trained without `LOrE` multi-turn RL._ We report performance under direct CoT (top) and compute-matched `LOrE` inference (bottom). Std. RL denotes standard single-turn CISPO training. While standard RL-trained models benefit from the `LOrE` harness, orchestration-specific multiturn RL yields substantially greater improvements."

| Policy | TCSBench | ArxivMath | IMO-ProofBench |
|---|---|---|---|
| _CoT inference_ ||||
| Base | 11.1 | 20.8 | 25.8 |
| Base + Std. RL | 14.9 | 20.8 | 30.6 |
| MidT + Std. RL | 28.6 | 23.6 | 45.9 |
| DS-SFT + Std. RL | 27.7 | 23.6 | 38.6 |
| _`LOrE` inference_ ||||
| Base | 13.6 | 22.2 | 31.0 |
| Base + Std. RL | 23.7 | 27.8 | 49.1 |
| MidT + Std. RL | 30.2 | 33.7 | 55.8 |
| DS-SFT + Std. RL | 30.8 | 36.9 | 56.8 |
